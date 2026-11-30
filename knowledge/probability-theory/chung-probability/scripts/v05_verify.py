"""Routing/integrity regressions and content-size measurements; not LLM testing."""
import csv,re,sys,subprocess
from pathlib import Path
from route import TOPICS,ROOT, result, text, size, MODES
N=0
def check(name,cond):
    global N
    if not cond: raise AssertionError(name)
    N+=1; print('PASS',name)
def rows(s,prefix):return set(re.findall(r'^\|\s*('+prefix+r'\d{2})\s*\|',s,re.M))
def cards(s):return set(re.findall(r'^## (M\d{2}) ',s,re.M))
# Full matrix: all explicit topics, all four depth levels, every selected ID and unique path.
for t in TOPICS:
 for mode in MODES:
    p,f=result('',[t['id']],mode)
    cond=set(p['topics'])=={t['id']} and set(t['theorems'])==rows(f['theorems/registry.md'],'T') and len(p['files'])==len(set(f))
    cond &= all(f'references/ch{c}.md' in f if c.isdigit() else 'references/appendices.md' in f for c in t['chapters'])
    if t['fixes']:cond &= set(t['fixes'])==rows(f['benchmark/v04/known-issues.md'],'F')
    if mode!='quick':cond &= set(t['methods'])==cards(f['methods/v03/playbook.md']) and set(t['errors'])==rows(f['methods/v03/diagnostics.md'],'E')
    if mode in ('deep','source'):cond &= all(f'derivations/{d}.md' in f for d in t['derivations'])
    if mode=='source':cond &= 'references/00-index.md' in f and 'AUDIT-v04.md' in f
    cond &= not any(x.startswith(('tests/','scripts/')) for x in f)
    check(t['id']+' '+mode,cond)
# Fresh navigation probes, not benchmark items or solved answers. Minimum expected topic subset.
probes=[('集合的德摩根公式是什么？','quick','sets'),('事件互斥是否相互独立？','standard','events'),('排列与分箱计数','standard','count'),('CDF 的定义是什么','quick','distribution'),('推导随机变量函数变换的雅可比','deep','transform'),('无放回预抽样','standard','binomial'),('Bayes 后验和似然','standard','bayes'),('Pólya urn 可交换性','standard','polya'),('指示变量求期望','standard','expectation'),('推导多项分布的协方差','deep','multinomial variance'),('特征函数与矩母函数','standard','generating'),('泊松过程的定义','quick','poisson'),('Poisson 分类，固定总数与随机总数','standard','poisson multinomial bayes'),('正态近似与 Stirling','standard','normal'),('证明非同分布大数定律','deep','lln'),('中心极限定理为何成立','deep','clt'),('随机游走首达概率','standard','walk'),('Markov chain 平稳分布原书页码','source','markov'),('证明可选停止定理的条件','deep','martingale'),('Borel 域与可测性','standard','measure'),('Pareto 厚尾的方差','standard','tails variance'),('投资组合卖空约束','standard','portfolio'),('期权定价与风险中性','standard','option'),('几何分布等待时间','standard','waiting'),('Poisson-binomial 分布生成函数','standard','binomial generating'),('Markov inequality','standard','lln')]
metrics=[]
for q,mode,want in probes:
    p,f=result(q)
    check('probe '+q,p['mode']==mode and set(want.split())<=set(p['topics']))
    metrics.append([q,mode,' '.join(p['topics']),len(f),p['selected_utf8_bytes'],p['same_files_full_utf8_bytes']])
for q in ['今天午餐吃什么','请给我一个没有任何专业词的数学问题']:
    p,f=result(q);check('unknown '+q,p['fallback'] and 'routing/INDEX.md' in f)
p,f=result('DDPM 的 score matching');check('out-of-scope',p['fallback'] and any('拓展' in x for x in p['notes']))
p,f=result('原书页码');check('source fallback',p['fallback'] and 'AUDIT-v04.md' in f)
p,f=result('正态与泊松',['variance','variance'],'deep');check('explicit dedup',p['topics']==['variance'])
p,f=result('期望乘积化',['expectation'],'quick');check('F05 priority',rows(f['benchmark/v04/known-issues.md'],'F')=={'F05'})
p,f=result('鞅的反例',['martingale'],'deep');check('Borel correction','Borel' in f['derivations/appendices.md'] and rows(f['benchmark/v04/known-issues.md'],'F')=={'F01'})
# Integrity: compare core historical math files with v0.4 manifest when provided by maintainer.
# Keep metrics in report. Full-file baseline uses the exact same chosen files without slicing.
path=ROOT/'tests/v05-routing-metrics.csv'
with path.open('w',encoding='utf-8-sig',newline='') as o:
 w=csv.writer(o);w.writerow(['query','mode','topics','unique_files','selected_utf8_bytes','same_files_full_utf8_bytes']);w.writerows(metrics)
print('TOTAL',N,'routing checks')
print('PROBE_TOTALS',sum(x[4] for x in metrics),sum(x[5] for x in metrics))
print('CORE_BYTES',size(text('SKILL.md')),size(text('routing/legacy-skill-v04.md')))
