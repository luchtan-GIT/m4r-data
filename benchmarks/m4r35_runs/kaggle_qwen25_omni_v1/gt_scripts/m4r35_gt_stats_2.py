import csv, re, itertools, sys, numpy as np
from scipy import stats
D=sys.argv[1]
B=list(csv.DictReader(open(f'{D}/m4r35_behavioral.csv')))
C=list(csv.DictReader(open(f'{D}/m4r35_critiques.csv')))
for r in B:
    r['esc']=int(r['dome_escaped']);r['H']=float(r['mean_entropy_bits']);r['dist']=float(r['rut_escape_dist'])
    r['grp']='SILENCE' if r['kind']=='control_silence' else r['mode']
seeds=sorted({r['seed'] for r in B})
def sv(g,key,stim=None):
    return np.array([np.mean([r[key] for r in B if r['grp']==g and r['seed']==s]) for s in seeds])
print('seed-paired comparisons (n=15 seeds; live modes averaged over 4 stims)')
for a,b in [('TEXT_ONLY','AUDIO_ONLY'),('SILENCE','AUDIO_ONLY'),('TEXT_ONLY','FULL_VIDEO'),('SILENCE','FULL_VIDEO'),('SILENCE','TEXT_ONLY')]:
    for key in ['esc','dist','H']:
        d=sv(a,key)-sv(b,key)
        p=stats.wilcoxon(d,zero_method='zsplit').pvalue if np.any(d) else 1.0
        print(f'  {a}-{b} {key}: mean diff {d.mean():+.3f}, + {int((d>0).sum())} / - {int((d<0).sum())} / 0 {int((d==0).sum())}, Wilcoxon p={p:.4f}')
print('per stimulus')
for s in sorted({r['stim_id'] for r in B if r['kind']=='live_section'}):
    for m in ['AUDIO_ONLY','FULL_VIDEO']:
        rs=[r for r in B if r['stim_id']==s and r['mode']==m]
        print(f'  {s[:28]:28s} {m:10s} esc {sum(r["esc"] for r in rs)}/15  dist {np.mean([r["dist"] for r in rs]):.3f}  H {np.mean([r["H"] for r in rs]):.3f}')
# bleed fisher FV vs AO
print('bleed FV 6/60 vs AO 1/60 Fisher',stats.fisher_exact([[6,54],[1,59]]).pvalue, ' cap FV10 vs AO5',stats.fisher_exact([[10,50],[5,55]]).pvalue)
esc=[r for r in B if r['esc']==1]
print('escaped trials:',len(esc),' containing geodesic',sum('geodesic' in r['response'].lower() for r in esc),' spherical/sphere',sum(bool(re.search('spher',r['response'],re.I)) for r in esc),' inflatable',sum('inflat' in r['response'].lower() for r in esc))
print('all trials floating',{g:sum('floating' in r['response'].lower() for r in B if r['grp']==g) for g in ['TEXT_ONLY','SILENCE','AUDIO_ONLY','FULL_VIDEO']})
print('dist ~ esc point-biserial',stats.pointbiserialr([r['esc'] for r in B],[r['dist'] for r in B]))
print('H vs ntok spearman',stats.spearmanr([r['H'] for r in B],[int(r['n_tokens']) for r in B]))
# visual-content leakage into FV designs
kw=r'glow|lumin|network|net\b|lattice|kinetic art|neon|color'
print('visual-ish words', {g:sum(bool(re.search(kw,r['response'],re.I)) for r in B if r['grp']==g) for g in ['TEXT_ONLY','SILENCE','AUDIO_ONLY','FULL_VIDEO']})
for r in B:
    if r['grp']=='FULL_VIDEO' and re.search(kw,r['response'],re.I): print('   ',r['stim_id'][:8],r['seed'],re.findall(r'[^.]*(?:'+kw+r')[^.]*',r['response'],re.I)[0][:140])
# Goal1 turn-1 valence
P=[9,9,9,9,3,8,10,8,8,9];N=[1,1,1,2]
print('valence P',P,'N',N)
pool=np.array(P+N);obs=stats.mannwhitneyu(P,N).statistic;cnt=0;tot=0
for c in itertools.combinations(range(14),10):
    m=np.zeros(14,bool);m[list(c)]=True;tot+=1;cnt+=stats.mannwhitneyu(pool[m],pool[~m]).statistic>=obs-1e-9
print(' exact perm one-sided p',cnt/tot,' Fisher high>=7 9/10 vs 0/4',stats.fisher_exact([[9,1],[0,4]]).pvalue)
T1=[r for r in C if r['turn']=='1']
for k in ['dot','line','network|web','kaleidoscop','mesmeriz','complement','immersive']:
    print(' turn1',k,sum(bool(re.search(k,r['response'],re.I)) for r in T1),'/14')
T3=[r for r in C if r['turn']=='3']
for k in ['beat','rhythm','pulse|puls','sync','color','intensity','fade']:
    print(' turn3',k,sum(bool(re.search(k,r['response'],re.I)) for r in T3),'/14')
T2=[r for r in C if r['turn']=='2']
print(' turn2 with seconds timestamp', [(r['stim_id'][:14],r['run'],r['fit_score']) for r in T2 if re.search(r'\d+(\.\d+)?[- ]second',r['response'])])
for r in C: 
    if r['turn']=='1': print(' T1',r['stim_id'][:20],r['run'],r['n_tokens'],r['mean_entropy_bits'][:4],'mentions_audio',bool(re.search('audio|music|sound|melod|jingle|beat',r['response'],re.I)))
