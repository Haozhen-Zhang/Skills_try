#!/usr/bin/env python3
"""Read-only release validation. Historical tests execute in a temporary copy."""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
sys.dont_write_bytecode=True
from route import ROOT, TOPICS, result, MODES
SOURCE_SHA='1f7cb99bea9cf83406a6f00e7a2344e8e9b51f708e757d570d13d6b18996f366'
N=0
def check(name, ok):
    global N
    if not ok: raise AssertionError(name)
    N+=1; print('PASS',name)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def files():return {p.relative_to(ROOT).as_posix():p for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and p.name!='MANIFEST.sha256'}
def manifest():
    listed={}
    for line in (ROOT/'MANIFEST.sha256').read_text(encoding='utf-8').splitlines():
        digest,rel=line.split('  ',1)
        if rel in listed or not re.fullmatch(r'[a-f0-9]{64}',digest): raise ValueError('invalid manifest entry')
        listed[rel]=digest
    actual=files();check('manifest exact path set',set(actual)==set(listed));check('manifest all digests',all(sha(actual[k])==v for k,v in listed.items()))
def validate():
    actual=files();check('no symlinks',not any(p.is_symlink() for p in ROOT.rglob('*')))
    check('unique SKILL.md',sum(Path(k).name.lower()=='skill.md' for k in actual)==1)
    s=(ROOT/'SKILL.md').read_text();parts=s.split('---',2);check('frontmatter delimiters',len(parts)==3 and parts[0]=='')
    fields=dict(x.split(': ',1) for x in parts[1].strip().splitlines()); name=fields['name'];desc=fields['description']
    check('skill name / root',name==ROOT.name and bool(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name)) and len(name)<=64)
    check('skill description',0<len(desc)<=1024);check('active release marker','v1.0' in parts[2]);check('frontmatter keys',set(fields)=={'name','description'})
    check('release entrypoints',all(x in actual for x in ['README.md','RELEASE.md','INSTALL.md','AUDIT-v10.md','routing/INDEX.md','routing/topics.json','scripts/route.py','audit/pages.csv','benchmark/v04/known-issues.md']))
    index=(ROOT/'routing/INDEX.md').read_text(); rows={}
    for l in index.splitlines():
        if l.startswith('| '):
            cells=[x.strip() for x in l.strip('|').split('|')]
            if cells[0] in {t['id'] for t in TOPICS}: rows[cells[0]]=cells
    check('24 unique topic IDs',len(TOPICS)==len({t['id'] for t in TOPICS})==24 and set(rows)=={t['id'] for t in TOPICS})
    def split(s):return set() if s=='—' else {x.strip() for x in s.split(',')}
    for t in TOPICS:
        cells=rows[t['id']];keys=['chapters','methods','theorems','derivations','errors','fixes']
        check('index/JSON '+t['id'],cells[1]==t['name'] and all(split(cells[j+2])==set(t[k]) for j,k in enumerate(keys)))
        for mode in MODES:
            p,f=result('',[t['id']],mode)
            if not all(x in actual for x in f):raise AssertionError('missing path')
            if any(x.startswith(('tests/','scripts/')) or x.endswith('legacy-skill-v04.md') for x in f):raise AssertionError('non-runtime content leaked')
    check('96 topic/depth bundles readable',True)
    for q,wanted in [('conditional distribution','bayes'),('exchangeability','polya'),('central limit theorem','clt'),('almost surely','lln'),('Markov chains','markov'),('random variables','distribution'),('stopping times','martingale'),('uncorrelated','variance'),('law of total probability','bayes'),('条件分布','bayes')]:
        p,f=result(q);check('new alias '+q,wanted in p['topics'])
    p,f=result('未知陌生词 xyz');check('unknown fallback',p['fallback'] and 'routing/INDEX.md' in f)
    p,f=result('原书页码',['martingale'],'source');check('source warns PDF not read',any('未打开 PDF' in n for n in p['notes']))
    p,f=result('',['variance','multinomial'],'deep');check('multi-topic dedup',len(f)==len(p['files']) and {'variance','multinomial'}==set(p['topics']))
    check('evaluation isolation rule','正式评估不得读取' in s)
    check('source limitation rule','逐页数学审计' in s and '原生安装尚未完成' in s)
    check('historical audit 410 rows',len((ROOT/'audit/pages.csv').read_text().splitlines())==411)
def regression():
    with tempfile.TemporaryDirectory(prefix='chung-release-') as d:
        root=Path(d)/ROOT.name;shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        for f,count in [('verify.py',13),('audit_verify.py',18),('v03_verify.py',24),('v04_verify.py',38),('v05_verify.py',129)]:
            p=subprocess.run([sys.executable,str(root/'scripts'/f)],cwd=root,capture_output=True,text=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'},timeout=90)
            actual=sum(line.startswith('PASS ') for line in p.stdout.splitlines());print(p.stdout,end='')
            if p.returncode or actual!=count or 'SKIP' in p.stdout:raise RuntimeError(f'{f}: {actual}/{count}; {p.stderr}')
            print('REGRESSION',f,actual,'/',count)
        print('REGRESSION TOTAL 222 / 222')
def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--regression',action='store_true');a.add_argument('--source',type=Path);a.add_argument('--preflight',action='store_true',help='maintainer only: skip manifest before sealing'); args=a.parse_args()
    if not args.preflight:manifest()
    validate()
    if args.source:check('original PDF SHA256',sha(args.source)==SOURCE_SHA)
    print('RELEASE STRUCTURAL CHECKS',N)
    if args.regression:regression()
if __name__=='__main__':main()
