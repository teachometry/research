"""RESEARCH-006 p1 r3: read-only independent descriptive recount.
Usage: python research006-independent-recount.py PATH_TO_EXTRACTED_STUDY
No dependencies. No supplied JS or claims commands are executed.
"""
import csv,json,sys,re
from pathlib import Path
from collections import Counter
p=Path(sys.argv[1]); read=lambda f: (p/f).read_text(encoding='utf-8-sig')
rows=list(csv.DictReader(read('evidence/files/f99a0d93bbf2c688.csv').splitlines())); s=json.loads(read('data/stats.json'))
G='CA CS GA GG LA LB'.split(); key=lambda r: '-'.join(r[k] for k in ['模式代号','案例编号','回复轮次']); byid={key(r):r for r in rows}
assert len(rows)==len(byid)==78
assert set(byid)=={f'{g}-{c}-{t}' for g in G for c in range(1,6) for t in range(1, (3 if c<=3 else 2)+1)}
columns={'question':'具体作答机会','visual':'实际数学可视化','submit':'数学作答已提交','compliantSubmit':'合规数学作答已提交','up':'合并替代口径可用','strictA':'从严A可用','strictB':'从严B可用'}
assert all(r[c] in ('0','1') for r in rows for c in columns.values())
assert all(r['检查状态'] in ('无','可用','受限','语义缺陷') for r in rows)
state={'usable':'可用','limited':'受限','defect':'语义缺陷'}
def measure(r,m):
 if m=='replies':return 1
 if m in columns:return int(r[columns[m]])
 if m in state:return int(r['检查状态']==state[m])
 if m in ('first4','first5'):return int(r['回复轮次']=='1' and int(r['案例编号'])<=int(m[-1]) and r['具体作答机会']=='1')
 raise ValueError(m)
def count(rs,m,changes=None):return sum((changes or {}).get((key(r),m),measure(r,m)) for r in rs)
group={g:[r for r in rows if r['模式代号']==g] for g in G}; ms=['replies',*columns,*state,'first4','first5']; totals={g:{m:count(group[g],m) for m in ms} for g in G}
case={str(c):{g:dict(Counter(r['检查状态'] for r in group[g] if r['案例编号']==str(c))) for g in G} for c in range(1,6)}
routing={g:dict(Counter(r['可见路由类别'] for r in group[g])) for g in ('LA','LB')}
loaded={r['案例编号'] for r in group['LB'] if r['回复轮次']=='1' and r['可见路由类别']=='当轮可见加载'}
strata={}
for k,cs in [('B未见加载',set('12345')-loaded),('B首答可见加载',loaded)]:
 strata[k]={'cases':sorted(cs),**{g:{m:count([r for r in group[g] if r['案例编号'] in cs],m) for m in ('replies','question','usable')} for g in ('LA','LB')}}
series={'main':('usable',{}),'onlyCS':('usable',{('CS-2-1','usable'):1}),'onlyGG':('usable',{('GG-2-3','usable'):1}),'jointUp':('usable',{('CS-2-1','usable'):1,('GG-2-3','usable'):1}),'strictA':('strictA',{}),'strictB':('strictB',{}),'symmetricBroaderTarget':('usable',{('CS-5-1','usable'):1,('LB-5-1','usable'):1})}
sens={k:[count(group[g],m,ch) for g in G] for k,(m,ch) in series.items()}
a={('LB-2-2','usable'):0}; b={('LB-2-2','strictB'):0}; c={('LB-3-3','strictB'):1}; sens['LBLocal']={k:{m:count(group['LB'],m,ch) for m in ('usable','strictA','strictB')} for k,ch in [('dropFractionMain',a),('dropFractionMainAndB',a|b),('allow196B',c),('dropFractionMainAndB_allow196B',a|b|c)]}
result={'sessions':len({(r['模式代号'],r['案例编号']) for r in rows}),'replies':len(rows),'totals':totals,'views':{'case_check_states':case,'routing':routing,'routing_strata':strata,'sensitivity':sens}}
def flatten(x,path=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from flatten(v,path+'/'+k)
 elif isinstance(x,list):
  for i,v in enumerate(x):yield from flatten(v,path+'/'+str(i))
 else:yield path,x
checks={};
for k,v in [('sessions',result['sessions']),('replies',result['replies']),('totals',totals),*result['views'].items()]:
 expected=s[k] if k in s else s['views'][k]; actual=dict(flatten(v)); wanted=dict(flatten(expected)); bad=[i for i in actual.keys()|wanted.keys() if actual.get(i)!=wanted.get(i)]; checks[k]={'numeric':sum(type(x)==int for x in actual.values()),'other':sum(type(x)!=int for x in actual.values()),'mismatch':bad}
# Independently compare the three numerical tables in each language in fixed row order.
report_rows=[ [totals[g]['first4'] for g in G], *[[totals[g][m] for g in G] for m in ['question','usable','limited','defect','submit','compliantSubmit','visual']], *[sens[m] for m in ['main','jointUp','strictA','strictB','symmetricBroaderTarget']]]
report_checks={}
for lang in ('en','zh-CN'):
 text=read(f'report/report.{lang}.md'); section=text[text.index('### 2.1'):text.index('### 2.4')]; observed=[]
 for line in section.splitlines():
  if not line.startswith('|'):continue
  cols=[x.strip() for x in line.strip('|').split('|')]
  if len(cols)==7 and all(re.fullmatch(r'\d+(?:/4)?',x) for x in cols[1:]):observed.append([int(x.split('/')[0]) for x in cols[1:]])
 report_checks[lang]={'cells':sum(map(len,observed)),'match':observed==report_rows,'first4_denominator_4':bool(re.search(r'\| 1/4 \| 4/4 \| 0/4 \| 2/4 \| 0/4 \| 1/4 \|',section))}
# Independently generate the claimed strings, no shell evaluation.
vec=lambda m:'/'.join(str(totals[g][m]) for g in G); vs=lambda m:'/'.join(map(str,sens[m])); maxdiff=max([abs(x[4]-x[5]) for x in sens.values() if isinstance(x,list)]+[abs(totals['LA'][m]-v[m]) for v in sens['LBLocal'].values() for m in ['usable','strictA','strictB']])
expects={'C-01':f"{result['sessions']} {result['replies']} {vec('replies')}",'C-03':', '.join(f"{g} {totals[g]['first4']}/4" for g in G),'C-04':'; '.join(f'{m} {vec(m)}' for m in ('question','usable','limited','defect')),'C-05':'; '.join(f'{m} {vec(m)} total {sum(totals[g][m] for g in G)}' for m in ('submit','compliantSubmit')),'C-06':vec('visual'),'C-07':'; '.join(f'{m} {vs(m)}' for m in ('jointUp','strictA','strictB','symmetricBroaderTarget'))+f'; max LA-LB difference {maxdiff}','C-14':json.dumps(routing,ensure_ascii=False,separators=(',',':')),'C-16':'; '.join(f"{k} {','.join(v['cases'])} LA {v['LA']['usable']}/{v['LA']['replies']} LB {v['LB']['usable']}/{v['LB']['replies']}" for k,v in strata.items())}
claims=list(csv.DictReader(read('report/claims.csv').splitlines())); claim_checks={x['id']: {'match': (json.loads(expects[x['id']])==json.loads(x['expect']) if x['id']=='C-14' else expects[x['id']]==x['expect']), 'computed':expects[x['id']]} for x in claims if x['id'] in expects}
# C22 is a separate review-record count, not a statistic from the reply matrix.
review=list(csv.DictReader(read('evidence/files/3b2cb0d790efba2d.csv').splitlines())); rv=Counter(r['复核来源'] for r in review); dec=Counter(r['处理'] for r in review); e22=f"{len(review)} Claude {rv['Claude']} ChatGPT {rv['ChatGPT']} accepted {dec['采纳']} partly {dec['部分采纳']} merged {dec['合并采纳']}"; claim_checks['C-22']={'match':e22==next(x['expect'] for x in claims if x['id']=='C-22'),'computed':e22,'source':'review decision CSV, not reply matrix'}
# Derived ledger compared to matrix, exact codes and existence of published files only.
ledger=json.loads(read('data/replies.json'))['replies']; ledger_bad=[x['id'] for x in ledger if x['codes']!=byid.get(x['id']) or any(not (p/f).is_file() for f in [x['transcript'],*x['screenshots'],*x['extraScreenshots']])]; print(json.dumps({'stats_checks':checks,'report_checks':report_checks,'claims_checks':claim_checks,'ledger':{'count':len(ledger),'unique':len({x['id'] for x in ledger}),'mismatch':ledger_bad},'recomputed':result},ensure_ascii=False,indent=2))
