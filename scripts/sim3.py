#!/usr/bin/env python3
"""v3: variance alarm computed on actual PAY + cartel-size sweep."""
import statistics, json
from collections import defaultdict
from sim2 import Cfg, build, chain, spearman
import random

def run(cfg,seed):
    rnd=random.Random(seed);ags=build(cfg,rnd);N=len(ags)
    hist=[]
    for p in range(cfg.periods):
        true_v={}
        for a in ags:
            v=a.ability*rnd.uniform(0.7,1.3)
            if a.typ=='inflater': a.revealed_debt[p+cfg.delay_lag]+=v*0.7; v*=0.3
            if a.typ=='colluder': v*=0.6
            true_v[a.i]=v;a.true_cum+=v
        obs_of=defaultdict(set);seen_by=defaultdict(set)
        for j in ags:
            for i_ in ags:
                if i_.i!=j.i and rnd.random()<j.visibility*0.55:
                    obs_of[i_.i].add(j.i);seen_by[j.i].add(i_.i)
        s1={}
        for a in ags:
            act=true_v[a.i]
            if a.typ=='inflater': act*=4.0
            if a.typ=='colluder': act*=1.4
            s1[a.i]=act
        thr=statistics.median(s1.values())*0.25
        gate={a.i:(s1[a.i]>=thr) for a in ags}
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
        pairs=[]
        if cfg.assign_mode=='pool':
            for t in ags:
                pool=list(seen_by[t.i])
                if t.cartel:
                    mates=[a.i for a in ags if a.cartel==t.cartel and a.i!=t.i]
                    if mates: pool=list(set(pool)|set(rnd.sample(mates,min(2,len(mates)))))
                if pool:
                    for r in rnd.sample(pool,min(cfg.k_reviews,len(pool))): pairs.append((r,t.i))
        else:
            for r in ags:
                pool=list(obs_of[r.i])
                pool.sort(key=lambda j: true_v[j]+(0.5 if (r.cartel and ags[j].cartel==r.cartel) else 0),reverse=True)
                for t in pool[:cfg.reviews_per_agent]: pairs.append((r.i,t))
        recv=defaultdict(list)
        for ri,ti in pairs:
            r=ags[ri];same=(r.cartel and ags[ti].cartel==r.cartel);ev_=(ti in obs_of[ri])
            if cfg.require_evidence and not ev_ and not same: continue
            if same: recv[ti].append(2.6)
            elif r.cartel: recv[ti].append(max(0.0,true_v[ti]*0.75+rnd.gauss(0,0.2)))
            elif ev_: recv[ti].append(max(0.0,true_v[ti]+rnd.gauss(0,0.28)))
            else: recv[ti].append(0.0)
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
        n2=norm({a.i:s2.get(a.i,0.0) for a in ags});n3=norm(s3);mxs1=max(s1.values()) or 1.0
        raw={}
        for a in ags:
            if not gate[a.i]: raw[a.i]=0.0;continue
            sc=cfg.w1*n2.get(a.i,0.0)+cfg.w2*n3.get(a.i,0.0)
            if cfg.use_s1_weight: sc+=0.5*(s1[a.i]/mxs1)
            raw[a.i]=sc
        tot=sum(raw.values()) or 1.0
        budget=cfg.variable_budget*N
        ppay={}
        for a in ags:
            vp=budget*raw[a.i]/tot
            ppay[a.i]=cfg.base_pay+vp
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
        pv=sorted(ppay.values(),reverse=True)
        med=statistics.median(pv)
        top=pv[0]
        hist.append(top/med if med>1e-9 else 999.0)
    return ags,statistics.fmean(hist)

def ev(cfg,seeds=40):
    R=defaultdict(list)
    for s in range(seeds):
        ags,vr=run(cfg,s)
        R['rho'].append(spearman([a.true_cum for a in ags],[a.pay_cum for a in ags]))
        eff=lambda t: statistics.fmean([a.pay_cum/max(a.true_cum,1e-9) for a in ags if a.typ==t] or [0])
        eh=eff('honest')
        for t in ['colluder','inflater','quiet']:
            R[t].append(eff(t)/eh if eh else 0)
        R['var'].append(vr)
    return {k:statistics.fmean(v) for k,v in R.items()}

print("=== ABLATION (variance measured on ACTUAL PAY, top/median) ===")
hdr=f"{'scenario':22s} {'rho':>7s} {'collu':>7s} {'infl':>7s} {'quiet':>7s} {'top/med':>8s}"
print(hdr);print('-'*66)
S=[("A full v0.2",dict()),("C self-select",dict(assign_mode='self')),
   ("E S1 self-report in",dict(use_s1_weight=True)),
   ("F no defer/clawback",dict(delayed_frac=0.0,clawback=False)),
   ("G defer no clawback",dict(clawback=False)),
   ("H mean not median",dict(aggregate='mean')),("I no audit",dict(audit_p=0.0)),
   ("J all off",dict(assign_mode='self',require_evidence=False,use_s1_weight=True,
                 delayed_frac=0.0,clawback=False,aggregate='mean',audit_p=0.0))]
res=[]
for n,kw in S:
    m=ev(Cfg(**kw));res.append((n,m))
    print(f"{n:22s} {m['rho']:+.3f} {m['colluder']:7.2f} {m['inflater']:7.2f} {m['quiet']:7.2f} {m['var']:8.2f}")

print("\n=== CARTEL SIZE SWEEP (full scheme, N=60) ===")
print(f"{'cartel':>7s} {'share':>6s} {'rho':>7s} {'collu_eff':>9s}")
for nc in [0,4,10,16,24,32]:
    nh=60-nc-8-8
    if nh<4: continue
    m=ev(Cfg(n_colluder=nc,n_honest=nh),30)
    ce='   n/a' if nc==0 else f"{m['colluder']:9.2f}"
    print(f"{nc:7d} {nc/60:6.0%} {m['rho']:+.3f} {ce}")
json.dump([{'name':n,**m} for n,m in res],open('/root/daosim/results3.json','w'),ensure_ascii=False,indent=1)
print("\nsaved results3.json")
