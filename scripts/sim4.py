#!/usr/bin/env python3
"""sim4: 贡献分-报酬耦合强度扫描(梅奥式弱耦合 vs 现方案强耦合),2026-09-19.
信号模型与 sim2 v0.2 完全一致(S1门槛/S2需求/S3池内随机+举证/中位数/延迟回调/审计/树追责),只加两件事:
  1. 耦合强度 = variable_budget/(base_pay+variable_budget),总薪固定 TOTAL=4.0/期
  2. 可选「评议管去留」(梅奥:考核不连钱,连留任):连续 tenure_window 期 S3 处于底部 tenure_pct 者移除,之后无薪无产出
新增指标:
  leak    = 合谋+灌水者(占人头30%)拿走的报酬占比 —— 弱耦合下 eff 比值会失真,用绝对占比看
  spread  = 诚实者能力前1/4 vs 后1/4 人均报酬比(多劳多得是否还在)
  rm_bad / rm_good = 每 seed 被移除的坏人数 / 好人数(误杀)
用法: python3 sim4.py [seeds]
"""
import sys, os, json, statistics, random
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sim2
from sim2 import Cfg, chain, spearman

TOTAL = 4.0

def run(cfg, seed):
    rnd = random.Random(seed); ags = sim2.build(cfg, rnd); N = len(ags)
    removed = set(); streak = defaultdict(int)
    for p in range(cfg.periods):
        act_ags = [a for a in ags if a.i not in removed]
        true_v = {}
        for a in ags:
            if a.i in removed: true_v[a.i] = 0.0; continue
            v = a.ability * rnd.uniform(0.7, 1.3)
            if a.typ == 'inflater': a.revealed_debt[p + cfg.delay_lag] += v * 0.7; v *= 0.3
            if a.typ == 'colluder': v *= 0.6
            true_v[a.i] = v; a.true_cum += v
        obs_of = defaultdict(set); seen_by = defaultdict(set)
        for j in act_ags:
            for i_ in act_ags:
                if i_.i != j.i and rnd.random() < j.visibility * 0.55:
                    obs_of[i_.i].add(j.i); seen_by[j.i].add(i_.i)
        s1 = {}
        for a in act_ags:
            act = true_v[a.i]
            if a.typ == 'inflater': act *= 4.0
            if a.typ == 'colluder': act *= 1.4
            s1[a.i] = act
        thr = statistics.median(s1.values()) * 0.25
        gate = {a.i: (s1[a.i] >= thr) for a in act_ags}
        s2 = defaultdict(float)
        for i_ in act_ags:
            c = list(obs_of[i_.i])
            if not c: continue
            def per(j):
                b = true_v[j] + rnd.gauss(0, 0.15)
                if i_.cartel and ags[j].cartel == i_.cartel: b += 0.45
                return b
            c.sort(key=per, reverse=True)
            for j in c[:2]: s2[j] += 1.0
        pairs = []
        for t in act_ags:
            pool = list(seen_by[t.i])
            if t.cartel:
                mates = [a.i for a in act_ags if a.cartel == t.cartel and a.i != t.i]
                if mates: pool = list(set(pool) | set(rnd.sample(mates, min(2, len(mates)))))
            if pool:
                for r in rnd.sample(pool, min(cfg.k_reviews, len(pool))): pairs.append((r, t.i))
        recv = defaultdict(list)
        for ri, ti in pairs:
            r = ags[ri]; same = (r.cartel and ags[ti].cartel == r.cartel); ev = (ti in obs_of[ri])
            if cfg.require_evidence and not ev and not same: continue
            if same: recv[ti].append(2.6)
            elif r.cartel: recv[ti].append(max(0.0, true_v[ti] * 0.75 + rnd.gauss(0, 0.2)))
            elif ev: recv[ti].append(max(0.0, true_v[ti] + rnd.gauss(0, 0.28)))
            else: recv[ti].append(0.0)
        s3 = {}
        for a in act_ags:
            xs = recv[a.i]
            if not xs: s3[a.i] = 0.0; continue
            agg = statistics.median(xs) if cfg.aggregate == 'median' else statistics.fmean(xs)
            if len(xs) < cfg.quorum: agg *= len(xs) / cfg.quorum
            s3[a.i] = agg
        def norm(d):
            mx = max(d.values()) if d and max(d.values()) > 0 else 1.0
            return {k: v / mx for k, v in d.items()}
        n2 = norm({a.i: s2.get(a.i, 0.0) for a in act_ags}); n3 = norm(s3)
        raw = {a.i: ((cfg.w1 * n2.get(a.i, 0.0) + cfg.w2 * n3.get(a.i, 0.0)) if gate[a.i] else 0.0) for a in act_ags}
        tot = sum(raw.values()) or 1.0
        budget = cfg.variable_budget * len(act_ags)
        for a in act_ags:
            vp = budget * raw[a.i] / tot
            a.pay_cum += cfg.base_pay + vp * (1 - cfg.delayed_frac)
            d = vp * cfg.delayed_frac
            if d > 0: a.deferred.append([p + cfg.delay_lag, d, p])
        for a in ags:
            keep = []
            for rel, amt, e in a.deferred:
                if rel <= p:
                    if cfg.clawback:
                        debt = a.revealed_debt.get(rel, 0.0)
                        if debt > 0: amt = max(0.0, amt - debt * 0.9)
                    a.pay_cum += amt
                else: keep.append([rel, amt, e])
            a.deferred = keep
        for a in act_ags:
            if rnd.random() < cfg.audit_p:
                cl, ac = s3[a.i], true_v[a.i]
                if cl > ac * 1.8 and cl > 0.8:
                    pen = (cl - ac) * cfg.penalty_mult
                    a.pay_cum -= pen; a.penalties += pen
                    for d, anc in enumerate(chain(ags, a.i, len(cfg.tree_decay))):
                        f = cfg.tree_decay[d]
                        if f > 0: ags[anc].pay_cum -= pen * f * 0.5; ags[anc].penalties += pen * f * 0.5
        # Mayo-style tenure gate: review decides stay, not pay
        if cfg.tenure_pct > 0 and p >= cfg.warmup:
            ranked = sorted(act_ags, key=lambda a: s3[a.i])
            cut = max(1, int(len(act_ags) * cfg.tenure_pct))
            bottom = {a.i for a in ranked[:cut]}
            for a in act_ags:
                streak[a.i] = streak[a.i] + 1 if a.i in bottom else 0
                if streak[a.i] >= cfg.tenure_window and len(act_ags) > 20:
                    removed.add(a.i)
    return ags, removed

def evaluate(cfg, seeds):
    R = defaultdict(list)
    for s in range(seeds):
        ags, removed = run(cfg, s)
        R['rho'].append(spearman([a.true_cum for a in ags], [a.pay_cum for a in ags]))
        eff = lambda t: statistics.fmean([a.pay_cum / max(a.true_cum, 1e-9) for a in ags if a.typ == t])
        eh = eff('honest')
        R['coll_eff'].append(eff('colluder') / eh); R['infl_eff'].append(eff('inflater') / eh)
        R['quiet_eff'].append(eff('quiet') / eh)
        tot = sum(a.pay_cum for a in ags)
        R['leak'].append(sum(a.pay_cum for a in ags if a.typ in ('colluder', 'inflater')) / tot)
        hon = sorted([a for a in ags if a.typ == 'honest'], key=lambda a: a.ability); q = len(hon) // 4
        R['spread'].append(statistics.fmean(a.pay_cum for a in hon[-q:]) / statistics.fmean(a.pay_cum for a in hon[:q]))
        R['rm_bad'].append(sum(1 for i in removed if ags[i].typ in ('colluder', 'inflater')))
        R['rm_good'].append(sum(1 for i in removed if ags[i].typ in ('honest', 'quiet')))
    return {k: statistics.fmean(v) for k, v in R.items()}

def mk(vb, **kw):
    d = dict(variable_budget=vb, base_pay=TOTAL - vb, tenure_pct=0.0, tenure_window=3, warmup=5); d.update(kw)
    return Cfg(**d)

SCEN = []
for vb in (3.0, 2.0, 1.0, 0.5, 0.0):
    SCEN.append((f"耦合{vb/TOTAL:.0%} 无去留", mk(vb)))
for vb in (3.0, 1.0, 0.5, 0.0):
    SCEN.append((f"耦合{vb/TOTAL:.0%} +去留(底10%连3期)", mk(vb, tenure_pct=0.10)))
SCEN.append(("耦合12% +去留 无延迟回调", mk(0.5, tenure_pct=0.10, delayed_frac=0.0, clawback=False)))
SCEN.append(("耦合12% +去留 均值聚合", mk(0.5, tenure_pct=0.10, aggregate='mean')))

if __name__ == '__main__':
    seeds = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    hdr = f"{'scenario':30s} {'rho':>7s} {'coll_eff':>8s} {'infl_eff':>8s} {'quiet_eff':>9s} {'leak':>6s} {'spread':>7s} {'rm_bad':>6s} {'rm_good':>7s}"
    print("坏人占人头 30% (10 合谋 + 8 灌水 / 60);其真实价值占比约 15%"); print(hdr); print('-' * len(hdr)); rows = []
    for n, cfg in SCEN:
        m = evaluate(cfg, seeds); rows.append({'name': n, **m})
        print(f"{n:30s} {m['rho']:+.3f} {m['coll_eff']:8.2f} {m['infl_eff']:8.2f} {m['quiet_eff']:9.2f} {m['leak']:6.1%} {m['spread']:7.2f} {m['rm_bad']:6.1f} {m['rm_good']:7.1f}")
    json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results4.json'), 'w'), ensure_ascii=False, indent=1)
    print("\nsaved results4.json")
