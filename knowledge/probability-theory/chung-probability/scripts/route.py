#!/usr/bin/env python3
"""Deterministic offline navigation, not semantic inference or mathematical validation."""
import argparse, json, re, unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
TOPICS=json.loads((ROOT/'routing/topics.json').read_text(encoding='utf-8'))
BY_ID={t['id']:t for t in TOPICS}
MODES=('quick','standard','deep','source')
def norm(s):
    return unicodedata.normalize('NFKC',s).casefold()
def hit(text,alias):
    alias=norm(alias)
    # English aliases match whole words; list inflections explicitly.
    if re.fullmatch(r'[a-z][a-z\s\-–]*',alias):
        return bool(re.search(r'(?<![a-z])'+re.escape(alias)+r'(?![a-z])',text)) or (alias.endswith('ab') and alias in text)
    return alias in text

def choose(query, explicit=(), mode='auto'):
    if mode not in (*MODES,'auto'): raise ValueError('invalid mode')
    q=norm(query)
    if any(t not in BY_ID for t in explicit): raise ValueError('unknown topic')
    matched={t['id']:[a for a in t['aliases'] if hit(q,a)] for t in TOPICS}
    # Known cross-topic dependencies and specific phrases; preserve all matches.
    if any(x in q for x in ('poisson-binomial','泊松二项','泊松-二项')):
        matched['binomial'].append('Poisson-binomial'); matched['generating'].append('Poisson-binomial')
    if ('poisson' in q or '泊松' in q) and any(x in q for x in ('分类','随机总数','给定总数','thinning','splitting')):
        matched['multinomial'].append('Poisson classification'); matched['bayes'].append('Poisson classification')
    if any(x in q for x in ('连续成功','连续两次成功','连续三次成功','run of successes')):
        matched['walk'].append('success run')
    if any(x in q for x in ('马尔可夫不等式','markov不等式','markov inequality')):
        matched['lln'].append('Markov inequality')
    chosen=list(dict.fromkeys(explicit)) if explicit else [t['id'] for t in TOPICS if matched[t['id']]]
    if mode=='auto':
        if any(x in q for x in ('原书','原文','页码','教材第','citation','textbook page','§')): mode='source'
        elif any(x in q for x in ('证明','推导','反例','严谨','建模','为何','为什么','derive','prove','proof','counterexample','modeling','极限')): mode='deep'
        elif any(x in q for x in ('定义','什么意思','是什么','definition','what is')): mode='quick'
        else: mode='standard'
    notes=['按目标与生成机制复核主题；关键词匹配不等于数学方法正确。必要时追加 --topic 或提升 --mode。']
    if explicit: notes.append('显式主题覆盖自动选择；需人工确认未遗漏其他主题。')
    if len(chosen)>4: notes.append('匹配主题较多，建议先按问题的子目标人工缩小范围；不自动丢弃主题。')
    if not chosen: notes.append('无法可靠定位：阅读全局索引，人工选择主题；不返回猜测数学答案。')
    if any(x in q for x in ('diffusion','ddpm','score matching','mcmc','扩散模型','生成模型','深度学习')): notes.append('现代模型属于教材外拓展；当前路由只提供概率基础。')
    if mode=='source': notes.append('必须另行核对原始 PDF 对应页影像；脚本未打开 PDF。')
    return {'mode':mode,'topics':chosen,'matches':{i:matched[i] for i in chosen},'notes':notes,'fallback':not chosen}

def text(rel): return (ROOT/rel).read_text(encoding='utf-8')
def sections(s):
    chunks=re.split(r'(?m)(?=^## )',s)
    return chunks[0],chunks[1:]
def pick_sections(s,pred):
    intro,parts=sections(s)
    selected=[p for p in parts if pred(p.splitlines()[0])]
    if not selected: raise ValueError('requested section not found')
    return intro+''.join(selected)
def table_rows(s, ids):
    # Retain opening context, header, selected rows and non-table footnotes.
    kept=[]
    for line in s.splitlines():
        match=re.match(r'^\|\s*([TEF][0-9]{2})\s*\|',line)
        if match is None or match.group(1) in ids: kept.append(line)
    return '\n'.join(kept)+'\n'

def make_bundle(plan):
    files={}; full={}
    def add(rel, selector=None):
        s=text(rel); full[rel]=s
        files[rel]=selector(s) if selector else s
    if plan['fallback']:
        add('routing/INDEX.md'); add('references/00-index.md'); add('methods/v03/router.md')
        if plan['mode']=='source':
            for f in ('AUDIT.md','AUDIT-v03.md','AUDIT-v04.md'): add(f)
        return files,full
    chosen=[BY_ID[x] for x in plan['topics']]
    def union(k): return sorted({a for t in chosen for a in t[k]})
    chapters=union('chapters'); app=[x[1:] for x in chapters if x.startswith('A')]
    for c in chapters:
        if c.isdigit(): add(f'references/ch{c}.md')
    if app: add('references/appendices.md',lambda s:pick_sections(s,lambda h:any(h.startswith('## 附录'+n+' ') for n in app) or 'v0.2 更正' in h))
    add('theorems/registry.md',lambda s:table_rows(s,union('theorems')))
    if union('fixes'): add('benchmark/v04/known-issues.md',lambda s:table_rows(s,union('fixes')))
    if plan['mode']!='quick':
        methods=union('methods'); errors=union('errors')
        add('methods/v03/playbook.md',lambda s:pick_sections(s,lambda h:any(h.startswith('## '+m+' ') for m in methods)))
        add('methods/v03/diagnostics.md',lambda s:table_rows(s,errors))
    if plan['mode'] in ('deep','source'):
        for d in union('derivations'): add(f'derivations/{d}.md')
        add('methods/dependencies.md')
    if plan['mode']=='source':
        for f in ('references/00-index.md','AUDIT.md','AUDIT-v03.md','AUDIT-v04.md','methods/v03/source-notes.md'): add(f)
    return files,full

def size(s): return len(s.encode('utf-8'))
def result(query, topics=(), mode='auto'):
    plan=choose(query,topics,mode); files,full=make_bundle(plan)
    plan['files']=[{'path':f,'selected_utf8_bytes':size(s),'full_utf8_bytes':size(full[f])} for f,s in files.items()]
    plan['selected_utf8_bytes']=sum(size(s) for s in files.values())
    plan['same_files_full_utf8_bytes']=sum(size(s) for s in full.values())
    return plan,files

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--query',default=''); p.add_argument('--topic',action='append',choices=BY_ID,default=[]); p.add_argument('--mode',choices=('auto',*MODES),default='auto'); p.add_argument('--bundle',action='store_true'); p.add_argument('--list-topics',action='store_true')
    a=p.parse_args()
    if a.list_topics:
        for t in TOPICS: print(t['id'],t['name'])
        return
    if not a.query and not a.topic: p.error('provide --query or --topic')
    plan,files=result(a.query,a.topic,a.mode)
    if a.bundle:
        print('# v1.0 资料包（只包含选择的段落，不代表原书已核验）\n')
        print('主题：'+', '.join(plan['topics'])+'；深度：'+plan['mode']+'\n')
        print('\n'.join('- '+n for n in plan['notes']))
        for f,s in files.items(): print('\n---\n来源文件：`'+f+'`\n\n'+s)
    else: print(json.dumps(plan,ensure_ascii=False,indent=2))
if __name__=='__main__': main()
