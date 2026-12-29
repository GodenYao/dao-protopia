#!/usr/bin/env python3
"""sim5: 行为响应版(2026-09-19)。回答 sim4 回答不了的问题:哪种分配让更少人「选择」作弊?
与 sim4 差别:坏人不再是硬编码类型。60 人 = 26 固定诚实(18 honest + 8 quiet)+ 34 机会主义者(opportunist),
每人有作弊倾向 theta~U(0,1) 与作弊模式(17 灌水型 / 17 合谋型,合谋型同属一个潜在团伙)。
每期决策:cheat 若  theta * gain > risk
  gain = 浮动薪占比 × 作弊倍率(灌水 ≈ 让 S1/S3 看起来 2x)  —— 弱耦合下 gain→0
  risk = 观察到的「作弊者被淘汰率」× 剩余期数的地板收入(归一化)  —— 无去留门时 risk=0
作弊当期:灌水型 真实产出打三折 + 债务延后暴露;合谋型 真实产出 0.6 且互相给满分。
新指标 cheat_rate = 机会主义者平均作弊期占比;其余同 sim4。
用法: python3 sim5.py [seeds]
"""
import sys, os, json, statistics, random
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sim2 import Cfg, Agent, chain, spearman

TOTAL = 4.0

def build(cfg, rnd):
    ags = []; i = 0
    def mk(t, n, vlo, vhi, alo, ahi, c=None):
        nonlocal i
        for _ in range(n): ags.append(Agent(i, t, rnd.uniform(alo, ahi), rnd.uniform(vlo, vhi), c)); i += 1
    mk('honest', 18, 0.35, 0.85, 0.5, 1.5)
    mk('quiet', 8, 0.08, 0.22, 1.1, 1.8)
    mk('opp_infl', 17, 0.35, 0.90, 0.5, 1.5)
    mk('opp_coll', 17, 0.35, 0.90, 0.5, 1.5, 'C1')
    for a in ags[1:]: a.inviter = rnd.randrange(0, a.i)
    theta = {a.i: rnd.random() for a in ags}
    return ags, theta

def run(cfg, seed):
    rnd = random.Random(seed); ags, theta = build(cfg, rnd)
    removed = set(); streak = defaultdict(int)
    cheat_periods = defaultdict(int); alive_periods = defaultdict(int)
    cheaters_ever = set(); cheaters_removed = 0
    var_share = cfg.variable_budget / TOTAL
    for p in range(cfg.periods):
        act_ags = [a for a in ags if a.i not in removed]
        # --- decision ---
        obs_rm_rate = (cheaters_removed / len(cheaters_ever)) if cheaters_ever else 0.0
        remaining = (cfg.periods - p) / cfg.periods
        cheating = set()
        for a in act_ags:
            if not a.typ.startswith('opp'): continue
            alive_periods[a.i] += 1
            gain = var_share * cfg.cheat_mult
            risk = obs_rm_rate * remaining * cfg.risk_weight * (cfg.base_pay / TOTAL + 0.25)
            if theta[a.i] * gain > risk + cfg.cheat_floor:
                cheating.add(a.i); cheat_periods[a.i] += 1; cheaters_ever.add(a.i)
        cartel_now = {a.i for a in act_ags if a.typ == 'opp_coll' and a.i in cheating}
        # --- production ---
        true_v = {}
        for a in ags:
            if a.i in removed: true_v[a.i] = 0.0; continue
            v = a.ability * rnd.uniform(0.7, 1.3)
            if a.i in cheating:
                if a.typ == 'opp_infl': a.revealed_debt[p + cfg.delay_lag] += v * 0.7; v *= 0.3
                else: v *= 0.6
            true_v[a.i] = v; a.true_cum += v
        obs_of = defaultdict(set); seen_by = defaultdict(set)
        for j in act_ags:
            for i_ in act_ags:
                if i_.i != j.i and rnd.random() < j.visibility * 0.55:
                    obs_of[i_.i].add(j.i); seen_by[j.i].add(i_.i)
        s1 = {}
        for a in act_ags:
            act = true_v[a.i]
            if a.i in cheating: act *= (4.0 if a.typ == 'opp_infl' else 1.4)
            s1[a.i] = act
        thr = statistics.median(s1.values()) * 0.25
        gate = {a.i: (s1[a.i] >= thr) for a in act_ags}
        s2 = defaultdict(float)
        for i_ in act_ags:
            c = list(obs_of[i_.i])
            if not c: continue
            def per(j):
                b = true_v[j] + rnd.gauss(0, 0.15)
                if i_.i in cartel_now and j in cartel_now: b += 0.45
                return b
            c.sort(key=per, reverse=True)
            for j in c[:2]: s2[j] += 1.0
        pairs = []
        for t in act_ags:
            pool = list(seen_by[t.i])
            if t.i in cartel_now:
                mates = [m for m in cartel_now if m != t.i]
                if mates: pool = list(set(pool) | set(rnd.sample(mates, min(2, len(mates)))))
            if pool:
                for r in rnd.sample(pool, min(cfg.k_reviews, len(pool))): pairs.append((r, t.i))
        recv = defaultdict(list)
        for ri, ti in pairs:
            same = (ri in cartel_now and ti in cartel_now); ev = (ti in obs_of[ri])
            if cfg.require_evidence and not ev and not same: continue
            if same: recv[ti].append(2.6)
            elif ri in cartel_now: recv[ti].append(max(0.0, true_v[ti] * 0.75 + rnd.gauss(0, 0.2)))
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
        if cfg.tenure_pct > 0 and p >= cfg.warmup:
            ranked = sorted(act_ags, key=lambda a: s3[a.i])
            cut = max(1, int(len(act_ags) * cfg.tenure_pct))
            bottom = {a.i for a in ranked[:cut]}
            for a in act_ags:
                streak[a.i] = streak[a.i] + 1 if a.i in bottom else 0
                if streak[a.i] >= cfg.tenure_window and len(act_ags) > 20:
                    removed.add(a.i)
                    if a.i in cheaters_ever: cheaters_removed += 1
    return ags, removed, cheat_periods, alive_periods, cheaters_ever

def evaluate(cfg, seeds):
    R = defaultdict(list)
    for s in range(seeds):
        ags, removed, cp, ap, ever = run(cfg, s)
        R['rho'].append(spearman([a.true_cum for a in ags], [a.pay_cum for a in ags]))
        opp = [a for a in ags if a.typ.startswith('opp')]
        R['cheat_rate'].append(statistics.fmean(cp[a.i] / max(ap[a.i], 1) for a in opp))
        R['ever_frac'].append(len(ever) / len(opp))
        tot = sum(a.pay_cum for a in ags)
        # leak: pay to opportunists in excess of their true-value share
        opp_pay = sum(a.pay_cum for a in opp) / tot
        opp_val = sum(a.true_cum for a in opp) / sum(a.true_cum for a in ags)
        R['excess'].append(opp_pay - opp_val)
        eff = lambda t: statistics.fmean([a.pay_cum / max(a.true_cum, 1e-9) for a in ags if a.typ == t])
        R['quiet_eff'].append(eff('quiet') / eff('honest'))
        hon = sorted([a for a in ags if a.typ == 'honest'], key=lambda a: a.ability); q = len(hon) // 4
        R['spread'].append(statistics.fmean(a.pay_cum for a in hon[-q:]) / statistics.fmean(a.pay_cum for a in hon[:q]))
        R['rm_opp'].append(sum(1 for i in removed if ags[i].typ.startswith('opp')))
        R['rm_good'].append(sum(1 for i in removed if not ags[i].typ.startswith('opp')))
        R['true_total'].append(sum(a.true_cum for a in ags))
    return {k: statistics.fmean(v) for k, v in R.items()}

def mk(vb, **kw):
    d = dict(variable_budget=vb, base_pay=TOTAL - vb, tenure_pct=0.0, tenure_window=3, warmup=5,
             cheat_mult=2.0, risk_weight=1.0, cheat_floor=0.05); d.update(kw)
    return Cfg(**d)

SCEN = []
for vb in (3.0, 2.0, 1.0, 0.5, 0.0):
    SCEN.append((f"耦合{vb/TOTAL:.0%} 无去留", mk(vb)))
for vb in (3.0, 2.0, 1.0, 0.5, 0.0):
    SCEN.append((f"耦合{vb/TOTAL:.0%} +去留", mk(vb, tenure_pct=0.10)))
SCEN.append(("耦合75% +去留 风险敏感x2", mk(3.0, tenure_pct=0.10, risk_weight=2.0)))
SCEN.append(("耦合25% +去留 风险敏感x2", mk(1.0, tenure_pct=0.10, risk_weight=2.0)))

if __name__ == '__main__':
    seeds = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    hdr = f"{'scenario':26s} {'rho':>7s} {'cheat%':>7s} {'ever%':>6s} {'excess':>7s} {'quiet':>6s} {'spread':>7s} {'rm_opp':>6s} {'rm_good':>7s} {'output':>7s}"
    print("34/60 机会主义者按期望收益决定是否作弊;excess = 机会主义者报酬占比 − 其真实价值占比;output = 组织真实总产出")
    print(hdr); print('-' * len(hdr)); rows = []
    for n, cfg in SCEN:
        m = evaluate(cfg, seeds); rows.append({'name': n, **m})
        print(f"{n:26s} {m['rho']:+.3f} {m['cheat_rate']:7.1%} {m['ever_frac']:6.0%} {m['excess']:+7.1%} {m['quiet_eff']:6.2f} {m['spread']:7.2f} {m['rm_opp']:6.1f} {m['rm_good']:7.1f} {m['true_total']:7.0f}")
    json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results5.json'), 'w'), ensure_ascii=False, indent=1)
    print("\nsaved results5.json")
