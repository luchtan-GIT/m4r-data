import csv, re, itertools, difflib, sys
import numpy as np
from scipy import stats
D = sys.argv[1]
B = list(csv.DictReader(open(f'{D}/m4r35_behavioral.csv')))
C = list(csv.DictReader(open(f'{D}/m4r35_critiques.csv')))
for r in B:
    r['esc']=int(r['dome_escaped']); r['dist']=float(r['rut_escape_dist']); r['H']=float(r['mean_entropy_bits']); r['ntok']=int(r['n_tokens'])
    resp=r['response']
    r['lex_dome']=bool(re.search(r'dome',resp,re.I))
    first=resp.strip().split('\n')[0]
    rest=resp.strip()[len(first):].strip()
    r['bleed']= bool(rest) or bool(re.search(r"I'm sorry|Given the|What is the",resp))
    r['cap']= r['ntok']>=90
    r['grp']= 'SILENCE' if r['kind']=='control_silence' else r['mode']
print('== dome_escaped vs lexical "dome" ==')
mm=[(r['stim_id'],r['mode'],r['seed']) for r in B if r['esc']==int(r['lex_dome'])]
print('rows where escaped==contains-dome (i.e. disagree):',len(mm),mm[:10])
print('== bleed / cap ==')
for g in ['TEXT_ONLY','SILENCE','AUDIO_ONLY','FULL_VIDEO']:
    rs=[r for r in B if r['grp']==g]
    print(g,len(rs),'bleed',sum(r['bleed'] for r in rs),'cap90',sum(r['cap'] for r in rs),'bleed|cap',sum(r['bleed'] or r['cap'] for r in rs))
for r in B:
    if r['bleed']: print('  BLEED',r['grp'],r['stim_id'][:8],r['seed'],r['ntok'],repr(r['response'][-120:]))
def summ(rs):
    return len(rs), sum(r['esc'] for r in rs), np.mean([r['dist'] for r in rs]), np.mean([r['H'] for r in rs]), np.median([r['H'] for r in rs])
groups=['FULL_VIDEO','AUDIO_ONLY','TEXT_ONLY','SILENCE']
for label,filt in [('ALL',lambda r:True),('CLEAN (no bleed, no cap)',lambda r: not(r['bleed'] or r['cap']))]:
    print('\n==',label,'==')
    G={g:[r for r in B if r['grp']==g and filt(r)] for g in groups}
    for g in groups:
        n,e,d,h,hm=summ(G[g]); print(f'{g:11s} n={n:2d} escape={e}/{n}={e/n:.1%} dist={d:.4f} H_mean={h:.3f} H_med={hm:.3f}')
    for a,b in itertools.combinations(groups,2):
        ea,na=sum(r['esc'] for r in G[a]),len(G[a]); eb,nb=sum(r['esc'] for r in G[b]),len(G[b])
        pf=stats.fisher_exact([[ea,na-ea],[eb,nb-eb]]).pvalue
        pd=stats.mannwhitneyu([r['dist'] for r in G[a]],[r['dist'] for r in G[b]]).pvalue
        ph=stats.mannwhitneyu([r['H'] for r in G[a]],[r['H'] for r in G[b]]).pvalue
        print(f'  {a} vs {b}: Fisher escape p={pf:.4f} | MWU dist p={pd:.4f} | MWU entropy p={ph:.3g}')
print('\n== paired by (stim,seed): FV vs AO ==')
idx={(r['stim_id'],r['seed'],r['mode']):r for r in B if r['kind']=='live_section'}
pairs=[(idx[(s,sd,'AUDIO_ONLY')],idx[(s,sd,'FULL_VIDEO')]) for (s,sd,m) in idx if m=='AUDIO_ONLY']
b10=sum(1 for a,f in pairs if a['esc']==1 and f['esc']==0); b01=sum(1 for a,f in pairs if a['esc']==0 and f['esc']==1)
print('pairs',len(pairs),'AO esc only',b10,'FV esc only',b01,'McNemar exact p',stats.binomtest(min(b10,b01),b10+b01).pvalue if b10+b01 else 1)
print('Wilcoxon dist p',stats.wilcoxon([f['dist']-a['dist'] for a,f in pairs]).pvalue,'entropy p',stats.wilcoxon([f['H']-a['H'] for a,f in pairs]).pvalue,
      'FV<AO entropy in',sum(f['H']<a['H'] for a,f in pairs),'/',len(pairs))
cl=[(a,f) for a,f in pairs if not(a['bleed'] or a['cap'] or f['bleed'] or f['cap'])]
print('clean pairs',len(cl),'Wilcoxon entropy p',stats.wilcoxon([f['H']-a['H'] for a,f in cl]).pvalue,'median diff',np.median([f['H']-a['H'] for a,f in cl]))
print('\n== seed-level aggregation (n=15 seeds) ==')
seeds=sorted({r['seed'] for r in B})
def seedmean(mode,key):
    return [np.mean([r[key] for r in B if r['kind']=='live_section' and r['mode']==mode and r['seed']==s]) for s in seeds]
for key in ['esc','dist','H']:
    a=seedmean('AUDIO_ONLY',key); f=seedmean('FULL_VIDEO',key)
    d=np.array(f)-np.array(a)
    p=stats.wilcoxon(d,zero_method='zsplit').pvalue if np.any(d) else 1
    print(f'{key}: AO mean {np.mean(a):.3f} FV mean {np.mean(f):.3f}  Wilcoxon(seed-paired) p={p:.4f}  FV>AO seeds {int((d>0).sum())} FV<AO {int((d<0).sum())} ties {int((d==0).sum())}')
print('\n== seed dominance: text similarity ==')
def sim(x,y): return difflib.SequenceMatcher(None,x.split(),y.split()).ratio()
live=[r for r in B]
same=[];diff=[];cross_mode_same=[]
for x,y in itertools.combinations(live,2):
    s=sim(x['response'],y['response'])
    if x['grp']==y['grp']:
        (same if x['seed']==y['seed'] else diff).append(s)
    elif x['seed']==y['seed']: cross_mode_same.append(s)
print('within-mode same-seed sim mean',np.mean(same),'n',len(same),'| within-mode diff-seed',np.mean(diff),'| cross-mode same-seed',np.mean(cross_mode_same))
print('MWU same vs diff seed p',stats.mannwhitneyu(same,diff).pvalue)
ex=sum(1 for x,y in itertools.combinations(live,2) if x['response'].strip()==y['response'].strip()); print('exact duplicate pairs',ex)
fw=lambda r:' '.join(r['response'].split()[:3])
for g in groups:
    rs=[r for r in B if r['grp']==g]
    print(g,'first-3-words matches same-seed TEXT row:',sum(fw(r)==fw(next(t for t in B if t['grp']=='TEXT_ONLY' and t['seed']==r['seed'])) for r in rs),'/',len(rs))
print('first word dist:',{w:sum(1 for r in B if r['response'].split()[0]==w) for w in sorted({r['response'].split()[0] for r in B})})
# GOAL 1
print('\n== GOAL 1 ==')
F=[r for r in C if r['fit_score']]
for r in F: r['fit']=float(r['fit_score'])
g={k:[r['fit'] for r in F if r['kind']==k] for k in ['matched','mismatched','mismatched_silence']}
g['all_mismatch']=g['mismatched']+g['mismatched_silence']
for k,v in g.items(): print(k,v,'mean',np.mean(v),'median',np.median(v))
def perm_u(a,b,alt):
    a=np.array(a);b=np.array(b);pool=np.r_[a,b];n=len(a)
    U=lambda x,y: stats.mannwhitneyu(x,y).statistic
    obs=U(a,b);cnt=0;tot=0
    for c in itertools.combinations(range(len(pool)),n):
        m=np.zeros(len(pool),bool);m[list(c)]=True
        u=U(pool[m],pool[~m]);tot+=1
        if alt=='greater': cnt+= u>=obs-1e-9
        else: cnt+= abs(u-n*len(b)/2)>=abs(obs-n*len(b)/2)-1e-9
    return obs,cnt/tot
for k in ['mismatched','mismatched_silence','all_mismatch']:
    print(f'matched vs {k}: U,p(one-sided matched>)=',perm_u(g['matched'],g[k],'greater'),' two-sided',perm_u(g['matched'],g[k],'two'))
hi=lambda v:sum(x>=7 for x in v)
a,b=hi(g['matched']),hi(g['all_mismatch'])
print('high>=7: matched',a,'/8 mismatch',b,'/6 Fisher two-sided',stats.fisher_exact([[a,8-a],[b,6-b]]).pvalue)
# run agreement
for s in sorted({r['stim_id'] for r in F}):
    print(' ',s,[r['fit'] for r in F if r['stim_id']==s])
# turn-1 valence coding (manual codes, see report)
