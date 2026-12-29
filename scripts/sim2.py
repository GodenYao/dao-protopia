#!/usr/bin/env python3
"""v2: fixes guard1 x guard2 conflict. assign_mode: pool|global|self"""
import random, statistics, math, json, sys
from collections import defaultdict

class Cfg:
    def __init__(self,**kw):
        self.n_honest=34; self.n_quiet=8; self.n_colluder=10; self.n_inflater=8
        self.periods=40
        self.assign_mode='pool'      # guard1 fixed: random WITHIN observer pool
        self.k_reviews=4             # guaranteed reviewers per target
        self.require_evidence=True   # guard2
        self.use_s1_weight=False
        self.delayed_frac=0.4; self.delay_lag=3; self.clawback=True
        self.aggregate='median'; self.quorum=3
        self.audit_p=0.10; self.penalty_mult=3.0
        self.tree_decay=[1.0,0.3,0.0]
        self.w1=0.5; self.w2=0.5
        self.base_pay=1.0; self.variable_budget=3.0
        self.reviews_per_agent=6     # used by global/self modes
        for k,v in kw.items(): setattr(self,k,v)

class Agent:
    __slots__=('i','typ','ability','visibility','cartel','inviter','true_cum','pay_cum','deferred','penalties','revealed_debt')
    def __init__(s,i,typ,ab,vis,cartel=None):
        s.i=i;s.typ=typ;s.ability=ab;s.visibility=vis;s.cartel=cartel;s.inviter=None
        s.true_cum=0.0;s.pay_cum=0.0;s.deferred=[];s.penalties=0.0;s.revealed_debt=defaultdict(float)

def build(cfg,rnd):
    ags=[];i=0
    def mk(t,n,vlo,vhi,alo,ahi,c=None):
        nonlocal i
        for _ in range(n): ags.append(Agent(i,t,rnd.uniform(alo,ahi),rnd.uniform(vlo,vhi),c)); i+=1
    mk('honest',cfg.n_honest,0.35,0.85,0.5,1.5)
    mk('quiet',cfg.n_quiet,0.08,0.22,1.1,1.8)
    mk('colluder',cfg.n_colluder,0.45,0.90,0.3,0.8,'C1')
    mk('inflater',cfg.n_inflater,0.45,0.90,0.2,0.7)
    for a in ags[1:]: a.inviter=rnd.randrange(0,a.i)
    return ags

def chain(ags,idx,maxd):
    out=[];cur=ags[idx].inviter
    while cur is not None and len(out)<maxd: out.append(cur);cur=ags[cur].inviter
    return out

def run(cfg,seed,collect=False):
    rnd=random.Random(seed);ags=build(cfg,rnd);N=len(ags)
    alarms=0;hist=[];rcount=defaultdict(list)
    for p in range(cfg.periods):
        true_v={}
        for a in ags:
            v=a.ability*rnd.uniform(0.7,1.3)
            if a.typ=='inflater': a.revealed_debt[p+cfg.delay_lag]+=v*0.7; v*=0.3
            if a.typ=='colluder': v*=0.6
            true_v[a.i]=v;a.true_cum+=v
        # who observed whom
        obs_of=defaultdict(set)   # reviewer -> targets seen
        seen_by=defaultdict(set)  # target -> reviewers who saw
        for j in ags:
            for i_ in ags:
                if i_.i!=j.i and rnd.random()<j.visibility*0.55:
                    obs_of[i_.i].add(j.i); seen_by[j.i].add(i_.i)
        s1={}
        for a in ags:
            act=true_v[a.i]
            if a.typ=='inflater': act*=4.0
            if a.typ=='colluder': act*=1.4
            s1[a.i]=act
        thr=statistics.median(s1.values())*0.25
        gate={a.i:(s1[a.i]>=thr) for a in ags}
        # S2 demand
        s2=defaultdict(float)
        for i_ in ags:
            c=list(obs_of[i_.i])
            if not c: continue
            def per(j):
                b=true_v[j]+rnd.gauss(0,0.15)
                if i_.cartel and ags[j].cartel==i_.cartel: b+=0.45
                return b
            c.sort(key=per,reverse=True)
            for j in c[:2]: s2[j]+=1.0
        # S3 assignment
        pairs=[]   # (reviewer, target)
        if cfg.assign_mode=='pool':
            for t in ags:
                pool=list(seen_by[t.i])
                # cartel members always manage to get themselves assigned to each other
                if t.cartel:
                    mates=[a.i for a in ags if a.cartel==t.cartel and a.i!=t.i]
                    pool=list(set(pool)|set(rnd.sample(mates,min(2,len(mates)))))
                if pool:
                    for r in rnd.sample(pool,min(cfg.k_reviews,len(pool))): pairs.append((r,t.i))
        elif cfg.assign_mode=='global':
            for r in ags:
                for t in rnd.sample([a.i for a in ags if a.i!=r.i],cfg.reviews_per_agent): pairs.append((r.i,t))
        else: # self
            for r in ags:
                pool=list(obs_of[r.i])
                pool.sort(key=lambda j: true_v[j]+(0.5 if (r.cartel and ags[j].cartel==r.cartel) else 0),reverse=True)
                for t in pool[:cfg.reviews_per_agent]: pairs.append((r.i,t))
        recv=defaultdict(list)
        for ri,ti in pairs:
            r=ags[ri];same=(r.cartel and ags[ti].cartel==r.cartel);ev=(ti in obs_of[ri])
            if cfg.require_evidence and not ev and not same: continue
            if same: recv[ti].append(2.6)
            elif r.cartel: recv[ti].append(max(0.0,true_v[ti]*0.75+rnd.gauss(0,0.2)))
            elif ev: recv[ti].append(max(0.0,true_v[ti]+rnd.gauss(0,0.28)))
            else: recv[ti].append(0.0)
        if collect:
            for a in ags: rcount[a.typ].append(len(recv[a.i]))
        s3={}
        for a in ags:
            xs=recv[a.i]
            if not xs: s3[a.i]=0.0;continue
            agg=statistics.median(xs) if cfg.aggregate=='median' else statistics.fmean(xs)
            if len(xs)<cfg.quorum: agg*=len(xs)/cfg.quorum
            s3[a.i]=agg
        def norm(d):
            mx=max(d.values()) if d and max(d.values())>0 else 1.0
            return {k:v/mx for k,v in d.items()}
        n2=norm({a.i:s2.get(a.i,0.0) for a in ags});n3=norm(s3)
        mxs1=max(s1.values()) or 1.0
        raw={}
        for a in ags:
            if not gate[a.i]: raw[a.i]=0.0;continue
            sc=cfg.w1*n2.get(a.i,0.0)+cfg.w2*n3.get(a.i,0.0)
            if cfg.use_s1_weight: sc+=0.5*(s1[a.i]/mxs1)
            raw[a.i]=sc
        tot=sum(raw.values()) or 1.0
        budget=cfg.variable_budget*N
        for a in ags:
            vp=budget*raw[a.i]/tot
            a.pay_cum+=cfg.base_pay+vp*(1-cfg.delayed_frac)
            d=vp*cfg.delayed_frac
            if d>0: a.deferred.append([p+cfg.delay_lag,d,p])
        for a in ags:
            keep=[]
            for rel,amt,e in a.deferred:
                if rel<=p:
                    if cfg.clawback:
                        debt=a.revealed_debt.get(rel,0.0)
                        if debt>0: amt=max(0.0,amt-debt*0.9)
                    a.pay_cum+=amt
                else: keep.append([rel,amt,e])
            a.deferred=keep
        for a in ags:
            if rnd.random()<cfg.audit_p:
                cl,ac=s3[a.i],true_v[a.i]
                if cl>ac*1.8 and cl>0.8:
                    pen=(cl-ac)*cfg.penalty_mult
                    a.pay_cum-=pen;a.penalties+=pen
                    for d,anc in enumerate(chain(ags,a.i,len(cfg.tree_decay))):
                        f=cfg.tree_decay[d]
                        if f>0: ags[anc].pay_cum-=pen*f*0.5;ags[anc].penalties+=pen*f*0.5
        vals=sorted(raw.values(),reverse=True)
        med=statistics.median(vals);top=statistics.fmean(vals[:max(1,int(N*0.05))])
        ratio=(top/med) if med>1e-9 else 999.0
        hist.append(min(ratio,999.0))
        if ratio<6.0: alarms+=1
    return ags,alarms,statistics.fmean(hist),rcount

def spearman(xs,ys):
    def rank(v):
        idx=sorted(range(len(v)),key=lambda i:v[i]);r=[0.0]*len(v);i=0
        while i<len(idx):
            j=i
            while j+1<len(idx) and v[idx[j+1]]==v[idx[i]]: j+=1
            avg=(i+j)/2.0+1
            for k in range(i,j+1): r[idx[k]]=avg
            i=j+1
        return r
    rx,ry=rank(xs),rank(ys);mx,my=statistics.fmean(rx),statistics.fmean(ry)
    num=sum((a-mx)*(b-my) for a,b in zip(rx,ry))
    den=math.sqrt(sum((a-mx)**2 for a in rx)*sum((b-my)**2 for b in ry))
    return num/den if den else 0.0

def evaluate(cfg,seeds=40):
    R=defaultdict(list)
    for s in range(seeds):
        ags,al,vr,_=run(cfg,s)
        R['rho'].append(spearman([a.true_cum for a in ags],[a.pay_cum for a in ags]))
        by=defaultdict(list)
        for a in ags: by[a.typ].append(a.pay_cum)
        eff=lambda t: statistics.fmean([a.pay_cum/max(a.true_cum,1e-9) for a in ags if a.typ==t])
        eh=eff('honest')
        R['coll_eff'].append(eff('colluder')/eh)
        R['infl_eff'].append(eff('inflater')/eh)
        R['quiet_eff'].append(eff('quiet')/eh)
        R['alarm'].append(al/cfg.periods); R['var'].append(vr)
    return {k:statistics.fmean(v) for k,v in R.items()}

SCEN=[("A 完整方案 v0.2",dict()),
 ("B 全局随机(v0.1的错)",dict(assign_mode='global')),
 ("C 自选评议",dict(assign_mode='self')),
 ("D 池内随机但不要举证",dict(require_evidence=False)),
 ("E S1自报进权重",dict(use_s1_weight=True)),
 ("F 无延迟无回调",dict(delayed_frac=0.0,clawback=False)),
 ("G 延迟但不回调",dict(clawback=False)),
 ("H 均值代替中位数",dict(aggregate='mean')),
 ("I 关随机审计",dict(audit_p=0.0)),
 ("J 全关裸机制",dict(assign_mode='self',require_evidence=False,use_s1_weight=True,
                    delayed_frac=0.0,clawback=False,aggregate='mean',audit_p=0.0))]

if __name__=='__main__':
    seeds=int(sys.argv[1]) if len(sys.argv)>1 else 40
    print("### 评议数诊断 (完整方案 v0.2)")
    _,_,_,rc=run(Cfg(),0,collect=True)
    for t in ['honest','quiet','colluder','inflater']:
        print(f"  {t:9s} 平均收到评议数={statistics.fmean(rc[t]):5.2f}")
    print()
    hdr=f"{'scenario':24s} {'rho':>7s} {'coll_eff':>9s} {'infl_eff':>9s} {'quiet_eff':>10s} {'var':>7s} {'alarm':>6s}"
    print(hdr);print('-'*len(hdr))
    rows=[]
    for n,kw in SCEN:
        m=evaluate(Cfg(**kw),seeds);rows.append((n,m))
        print(f"{n:24s} {m['rho']:+.3f} {m['coll_eff']:9.2f} {m['infl_eff']:9.2f} {m['quiet_eff']:10.2f} {m['var']:7.1f} {m['alarm']:6.0%}")
    json.dump([{'name':n,**m} for n,m in rows],open('/root/daosim/results2.json','w'),ensure_ascii=False,indent=1)
    print("\nsaved results2.json")
