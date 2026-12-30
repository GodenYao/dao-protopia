# A DAO that pays for contributions

[中文原文](SPEC.md) · **English** · Living specification, draft v0.2
Goden Yao, drafted with AI assistance on 2026-07-26

The aim is a practical, open-source framework for running a company as a dynamic, self-organizing network without fixed boundaries. People can join and leave. Compensation combines relatively objective evidence with collective judgment.

## 0.0 First principles — preventing capital from compounding into power

Reverse the priority that capitalism gives to capital accumulation, under which human happiness can become a by-product. Choose one scalar objective and treat everything else, especially well-being, as enforceable rights and constraints. Multiple objectives can obscure decisions. Maximizing aggregate happiness invites gaming and lets majorities sacrifice individuals.

**Maximize the social value produced, subject to every constraint below.** No gain in output can buy an exception.

- **C1. Survival.** Earn a profit and maintain healthy reserves (runway ≥ X). Profit sets a necessary floor. It is insufficient on its own.
- **C2. A floor for well-being.** Forbid structures that systematically undermine members’ welfare. Base pay must cover basic living needs. Everyone can leave freely through dormancy in the permanent invitation graph. Anyone imposing a loss or demotion must identify themselves, give reasons and allow an appeal. Ownership alone cannot extract the fruits of someone else’s labor. Keep reputation and contribution scores separate. Collective welfare can never override these individual rights.
- **C3. Prevent self-perpetuating accumulation.** After C1 reserves, direct surplus to member compensation and social value. Forbid unlimited reinvestment to expand capital indefinitely. The decision of 2026-08-22 permits financing only if all four conditions hold (§3.4.3 and the OGC case). Cap total returns without compounding (indicatively 2–5×), set a finite term with exit upon redemption, grant no votes and price time and risk once. Payment extinguishes the claim. Ownership cannot generate a perpetual income stream with control rights.

Happiness is why we do this. People join, stay or leave on that basis. A sustained decline in the well-being index triggers a governance review for erosion of a constraint. Keep this signal on the dashboard and out of every pay and ranking formula. Otherwise people will perform happiness for the metric.

**Optimize social value, protect the floor and respect exit.** Give happiness room to emerge by removing structures that destroy it.

1. There is no capital score. Pay follows contribution. Holding shares alone gives no claim on profits.
2. Track organizational health. Reward growth only within sustainable limits.
3. Legal precedents include steward ownership (Bosch, Zeiss, Patagonia Purpose Trust and Ecosia), B Corps and the Purpose Foundation. Steward ownership limits speculative share sales and directs profits toward mission.
4. Capital-intensive projects raise the hardest financing question. Consider debt or capped mission capital (§3.4).

**Open decision.** Should C2 track local living costs, a fixed amount or a proportion that varies with profit? This determines how firm the guarantee is.

## 0.1 Why this design might escape the failures of utopian experiments

The design traces the failures of communes, kibbutzim and planned economies to two causes.

1. Separating rewards from contribution makes free riding attractive. When distribution depends entirely on need, effort can collapse or coercion can take over. Absolute contribution scores preserve self-interest and allow higher rewards for greater contributions. The target is rent extracted through ownership.
2. Expecting people to become selfless makes the system fragile. Every rule must work even for sophisticated, self-interested participants.

Elinor Ostrom’s *Governing the Commons* offers a closer precedent. Ostrom, a 2009 Nobel laureate, showed how communities can sustain common resources independently of markets and states. Conditions include clear boundaries (invitations), graduated sanctions (attenuated accountability), self-monitoring (signed reviews), conflict resolution and nested governance. This is an Ostrom-style commons rather than a Marxian utopia.

**Four rules grounded in human behavior**

1. Require incentive compatibility even without altruism.
2. Allow unequal outcomes from contribution. Protect the private property people earn. Block the mechanism by which wealth compounds into power to extract from others.
3. Channel the desire for status toward helping others succeed. Reputation and recognition for discovering talent reward this.
4. Protect exit as a check on authoritarianism (Hirschman’s Exit and Voice). Dormancy preserves the graph while people leave freely. Competition for talent with conventional firms forces the organization to deliver real well-being.

**External risks**

1. Restricted returns weaken access to financing, risking slower growth or acquisition. Steward-owned businesses tend to stay private and expand carefully. Scale is possible but slow. This makes §3.4 the first priority.
2. Fair, meaningful work with capped upside filters out some ambitious people seeking unlimited returns. The model serves a particular constituency.
3. After founders leave, successors may dilute the mission. Constitutional protection could include a Purpose Foundation golden veto share.

## 0. The proposition in one sentence

No plug-and-play open-source operating system exists for a boundaryless AI-native company. The hard part is combining governance, legal structure and delegated AI authority into a coherent organization that resists manipulation. Its central challenge is to establish **who actually contributed what**.

## 1. Core decisions already made

### 1.1 Low-friction membership by invitation

Unrestricted entry and exit combined with contribution pay makes exploitation through duplicate identities practically inevitable. Sponsors stake reputation by vouching for recruits. Proof of Humanity, BrightID and the PGP Web of Trust offer precedents. This design adds dynamic quotas.

### 1.2 Keep three measures strictly separate

| Measure | Form | Determines | Financial role |
|---|---|---|---|
| Reputation or trust | Normalized percentile | Invitation quota, forgiveness eligibility, recognition for spotting talent | None |
| Contribution | Absolute value | Compensation | Main source of variable pay |
| Governance influence | Earned, dwindles with inactivity, cannot be transferred, inherited or bought | Voting on rule changes | None (§8.2 C4) |

Reputation governs entry, contribution governs money and influence governs decisions. None converts into another. A common ranking for pay and invitations creates a zero-sum incentive to push peers down or collude. Absolute contributions let everyone earn more as output grows. Relative standing makes sense for judging talent.

A **connector** may consistently spot talent while producing modest direct output. High invitation privileges and ordinary pay are a healthy combination for this important network role.

### 1.3 Dynamic invitation credit

Recruiting someone above average earns a bonus. Poor outcomes reduce reputation and the number or frequency of invitations. Strong later recruits can restore trust. Penalties alone would deter recruitment.

### 1.4 Earned forgiveness

Sustained good performance and a high reputation unlock one allowance for a mistake. Provisionally the top 30% qualify. Percentiles preserve distinctions even if absolute trust converges across the network, ideally across humanity.

### 1.5 Accountability diminishes up the invitation tree

The direct sponsor bears 100% at depth 1, about 30% passes to depth 2 and almost zero to depth 3. The chain has reason to screen recruits without excessive collective punishment.

### 1.6 Removal requires a process

Sponsors cannot discard recruits or evade responsibility by expelling them. Only automatic system initiation or collective deliberation and approval can lead to removal.

### 1.7 A permanent directed acyclic graph (DAG) with dormant nodes

Leaving changes an active node to dormant. Descendants’ performance still raises or lowers the former member’s reputation. This prevents escape from poor referrals and gives good sponsors a reason to return. No nodes become orphans, so the earlier proposal to reassign them to a grandparent is obsolete. Dormant members cannot vote. The group may still remove their descendants under §1.6.

### 1.8 Founding and return

Founding members start with identical scores, much as an initial startup team comes from an existing network. The root records timing and lineage without privileges. Returning members recover their full state, including pending penalties. Leaving early cannot bypass §1.6.

### 1.9 Three layers of compensation

1. **Base pay** covers ordinary living costs. It also reduces gaming pressure so members can mentor, document work and reject bad requests. The current preference is an equal floor for everyone, with performance differences in the other layers. This remains open.
2. **Objective contribution** varies with automatically recorded deliverables, PRs, commits, sales and completion rates. These can be padded (Goodhart’s law).
3. **Peer assessment** varies with harder-to-measure work such as coordination, design quality and coaching. Mutual inflation is the risk.

Provisional formula: `pay = base pay + objective contribution × w1 + peer assessment × w2`. See §3.3.7 for the candidate starting assumptions from sim5.

### 1.10 Signed reviews with reasons

Reviewers must supply structured feedback and reasoning that can be examined, traced and appealed. These explanations become data for assessing reviewer accuracy. Good reviewers can earn greater weight because reviewing is itself a contribution. One open compromise publishes reasons while partially shielding reviewers’ identities from recipients to reduce retaliation.

## 2. Open decisions

- [ ] Set reserves and the split between member compensation and social value. OGC directs 60% of extra profit above baseline distributions to stakeholders, rising to 80% after a threshold (§3.4.2).
- [ ] Set the DCC risk multiple (§3.4.4). Match capital at 2–5× if possible. It must never fall below capital’s risk premium.
- [ ] Rank DCC ahead of, alongside or behind external capital. Last place discourages early members, first place may discourage investors.
- [ ] Choose an independent market benchmark for DCC and a dispute process. No self-reporting.
- [ ] Decide whether DCC passes to heirs. The preference allows inheritance and permanently forbids trading.
- [ ] Define organizational health and well-being measures.
- [ ] Prefer equal base pay. Reputation-based pay would breach score separation.
- [ ] **Highest priority.** Set the base share and w1:w2 (§3.1). On 2026-09-19 sim5 suggested a 70–85% floor, 15–30% variable pay and a retention gate under behavioral response. The previous default was 75% variable. Model effort response before locating the crossover (§3.3.7).
- [ ] Vary weights by occupation? Engineering and sales might emphasize objective evidence, design, coordination and management peer judgment.
- [ ] Choose full attribution or public reasons with partial identity protection.
- [ ] Set the accountability decay curve.
- [ ] Confirm the provisional top-30% forgiveness threshold.
- [ ] Set reputation recovery and decay rates.
- [ ] Size recruitment bonuses.
- [ ] Distinguish low ability from deliberate fraud in penalties (preferred).
- [ ] Define how review quality changes weight.
- [ ] Set settlement delay N and the clawback window (§3.3, safeguard 3) by time to observed consequences. Technical debt emerges more slowly than sales outcomes. Padding still achieves 2.37× efficiency in simulation, suggesting stronger measures.
- [ ] ~~Absolute variance alarm~~. Monitor persistent narrowing against our own history. The sixfold figure referred to the wrong comparison (§3.3.2).
- [ ] Set the S1 participation threshold. Simulation uses 0.25 × median.
- [ ] Guarantee k reviewers per member (§3.3, safeguard 1). Simulation uses four. Adapt to size and visibility.
- [ ] **C5 compute and model commons** (candidate ninth L0 rule, 2026-09-09). Finalize wording, independence from C3, governance interfaces and external rental boundaries (§8.0).
- [ ] **Link between contribution and pay** (2026-09-19, inspired by the Mayo comparison). Compare 75% variable pay with a high floor and reviews governing retention and duties. With behavior fixed, sim4 found higher leakage under weak coupling because bad actors receive the floor. The retention gate helped. That model cannot capture whether fewer people decide to cheat, the central Mayo argument (§3.3.7).
- [ ] **Retention gate** (sim4). Set the bottom share (10%), consecutive periods (3) and tolerable false removals (simulation 1.3/60). This operationalizes automatic initiation under §1.6.
- [ ] Limit any one coordinated group. Simulations degrade gracefully below 25% and collapse above 40%. Make preventing a group exceeding 25% an explicit invitation-quota objective (§1.3). Exact threshold open.

## 3. Questions for dedicated design sessions

### 3.1 Capabilities in an AI-native enterprise

Pay weights depend on the contributions we need. Research points to tasks and skills as basic units, mixed human–agent teams as operating units, and judgment, orchestration, accountability and relationships as increasingly valuable human work. Map objective and peer weights by occupation.

### 3.2 Paying people and agents differently

Agents need no living wage. Could compensation mean compute budgets or call priority? The provisional split gives humans all three layers and agents only the objective layer. Invitation credit, accountability and delegated authority remain open.

### 3.3 Contribution measurement that resists manipulation — v0.2, simulation-tested 2026-08-22

Invitation credit, rewards, forgiveness and accountability all depend on this foundation. Two simulation results changed v0.1 (§3.3.6).

1. Global random assignments conflicted with the evidence requirement. Quiet high performers received just 0.41 reviews per period, below quorum. Random draws from actual observers with at least k assigned reviewers raised that to 3.50 and ρ from +0.602 to +0.952.
2. At p=0.1 random audits barely changed colluders’ efficiency (1.99 to 1.94). Drop their cost and rely on sponsor accountability (§1.5). Sponsors have reason to check first.

Every safeguard needs a documented failure in the [evidence file](references/en/contribution-metrics-evidence.md), covering Coordinape’s 2021–2025 run, SourceCred’s demise, the RetroPGF 3 retrospective, the TVA correction and the absence of demonstrated BTS deployment.

#### 3.3.0 Prefer rules that work and can evolve

Theoretical optimality invites endless research. Keep rules people can execute by hand, each tied to an observed failure.

| Excluded | Reason |
|---|---|
| Computing Shapley values | Twenty people imply 2.4×10¹⁸ orderings. We cannot rerun a quarter without one person. Even TVA did not actually do this. Retain the criterion only. |
| Bayesian Truth Serum | No production evidence found. Reserve for experiments. |
| Automatic collusion detection from reviews | Close cooperation looks like collusion. Use patterns only to prompt human review. |
| Rotating indicators or random weights | S1 already has zero weight. |
| Random audits | Removed in v0.2 given the small measured effect above. |

#### 3.3.1 Three signals with separate jobs

- **S1 — participation threshold.** Automatically recorded commits, tasks and attendance answer a yes/no question about presence. Expect gaming. Give them no weight in detailed ranking.
- **S2 — demand.** Who asks for this person by name? Who depends on or reuses their output? Who would object to its removal? Others’ behavior supplies the main objective evidence. Fabricating demand requires persuading others to seek you out. At Mayo Clinic any physician can call in a colleague. Salaries remove the financial disincentive to ask. Being called in is itself a contribution.
- **S3 — counterfactual review.** Periodically ask one question. **“If this person had been absent during this period, what specifically would have changed in your work?”** The reviewer bears the burden of evidence. No concrete difference means little demonstrated contribution and a low score. Use no rating scale.

S3 approximates one Shapley sample in a person’s head by asking about marginal impact. A possible SHAP-inspired Monte Carlo extension samples different combinations of people present and absent.

#### 3.3.2 Three safeguards and their evidence

1. **Draw randomly from observers and guarantee a quorum.** Assign at least k reviewers (four in simulation). RetroPGF 3 reported selection bias when people chose familiar favorites and obscure projects missed quorum. Make coverage explicit. Global draws starved quiet contributors. Within observer pools the evidence requirement yielded identical simulation results, so the two controls substitute for each other. Keep written evidence for review quality (§1.10).
2. **Prefer independent verification.** Self-reports can establish participation only. Across three troubled rounds, reported impact became a vanity metric. Weighting S1 increased padding efficiency from 2.37 to 3.25.
3. **Defer settlement and permit clawbacks.** Hold back some contribution credit for N periods and allow retrospective reductions. Padding, technical debt and poor recruitment surface late. The time to settle pay must be at least the time it takes consequences to emerge. This simple rule helped only modestly (2.61 to 2.37). Strengthen it via §2.

Aggregate by median. RetroPGF moved from mean to median between rounds 2 and 3 to resist collusion. Simulation independently reduced colluder efficiency from 2.32 to 1.94. Sponsor accountability replaces ineffective random audits.

**Monitor trends.** The former fourth safeguard misapplied RetroPGF’s sixfold top-to-median comparison. A healthy simulated ratio of 3.43 would always trigger that alarm. With safeguards disabled, dispersion could be even smaller (2.55/2.75). Look for persistent compression against the organization’s own history.

#### 3.3.3 Two overriding rules

- **Below 20 members, introduce none of this machinery.** Interpersonal knowledge suffices. Premature process drives people away (§7).
- Mechanisms amplify existing trust. Coordinape’s farewell acknowledged gaming and blind spots while describing the tool as revelatory in communities with real trust. Mutual trust among founders is a feasibility condition.

#### 3.3.4 Quantified limits

Small cliques can still inflate one another’s rewards. Their pay per unit of real value reaches 1.94× that of honest members. Padding earns little in absolute terms but still achieves 2.37× efficiency. Inadequate deferral and clawbacks are v0.2’s largest unresolved gap.

| One clique’s share | ρ, pay vs real contribution ranks | Colluder efficiency |
|---|---|---|
| 0% | +0.966 | — |
| 7% | +0.967 | 1.57 |
| 17% | +0.955 | 1.94 |
| 27% | +0.862 | 2.37 |
| 40% | +0.665 | 2.98 |
| 53% | +0.480 | 3.40 |

Performance declines gradually below 25% and collapses above 40%. The strongest operational case for invitations goes beyond duplicate identities. Quotas should aim to keep each group below 25%.

Experts are also stakeholders. Design for universal conflicts of interest because recusal cannot solve this. RetroPGF called for further research on bribery and collusion. Sponsors provide the fallback check (§1.5). A high enough base wage reduces the marginal attraction of gaming (§1.9).

#### 3.3.6 Simulation record — 2026-08-22

[sim2](scripts/sim2.py) runs ablations. [sim3](scripts/sim3.py) measures dispersion in actual pay and varies clique size. See [results2](scripts/results2.json) and [results3](scripts/results3.json). From the scripts directory run `python3 sim2.py 40` (standard library, 40 seeds, about 18 seconds).

Over 40 periods the 60 agents comprise 34 honest members, 8 highly capable but little-seen members for detecting visibility bias, 10 colluders giving each other maximum marks and suppressing outsiders, and 8 padders multiplying S1 by four, producing 30% of normal value and revealing debt three periods later.

Spearman’s ρ compares pay ranks with cumulative true contribution ranks. Ranks ignore amounts. Also compare pay per unit of value by type. Means over 40 seeds follow.

| Scenario | ρ | Colluders | Padders | Quiet experts |
|---|---|---|---|---|
| A Full v0.2 | +0.952 | 1.94 | 2.37 | 0.81 |
| B Global random (v0.1) | +0.602 | 2.81 | 2.42 | 0.47 |
| C Self-selection | +0.937 | 1.41 | 1.94 | 0.92 |
| D Observer pool without evidence requirement | +0.952 | 1.94 | 2.37 | 0.81 |
| E Weight self-reported S1 | +0.979 | 1.85 | 3.25 | 0.86 |
| G Defer without clawback | +0.952 | 1.94 | 2.61 | 0.81 |
| H Mean replaces median | +0.918 | 2.32 | 2.53 | 0.81 |
| I Disable random audits | +0.948 | 1.99 | 2.37 | 0.81 |

Observer pools, zero S1 weight, medians and, weakly, clawbacks helped. Audits failed. Requiring evidence added nothing in the pool model.

**Limits.** Averaging reduces noise. We conducted no hypothesis tests and computed no confidence intervals. We built the model and assumed behavioral parameters. These comparisons hold under those assumptions only. In C, highly visible people get many reviews, which may inflate overall ρ while entrenching visibility bias. Quiet experts’ unexpected 0.92 versus 0.81 needs investigation.

- [ ] Add standard deviations and 95% confidence intervals.
- [ ] Tune N and clawbacks to bring padding below 1.5×.
- [ ] Investigate C.
- [ ] Model multiple small groups, exits, dormancy and returns.
- [ ] Compare simulation assumptions with arXiv:2505.16068.

#### 3.3.7 Mayo-style weak coupling — sim4, 2026-09-19

The Mayo case describes physician reviews without financial measures, pay largely tied to seniority and reviews governing retention and duties. Could breaking the contribution–pay link eliminate the incentive to game it?

[sim4](scripts/sim4.py) ([results](scripts/results4.json)) keeps sim2 v0.2 signals and varies the variable share of a fixed payroll and a retention gate removing members in the bottom S3 decile for three consecutive periods. When coupling is weak, efficiency ratios mislead. **Leak** measures total pay going to bad actors (30% of people, about 15% of value). Spread compares honest members’ top and bottom quartiles.

| Variable share | ρ | Leak | Spread | Removed, bad / good |
|---|---|---|---|---|
| 75% (current) | +0.952 | 15.8% | 2.66 | — |
| 25% | +0.955 | 25.2% | 1.42 | — |
| 0% (floor only) | +0.114 | 29.8% | 1.00 | — |
| 75% + gate | +0.960 | 11.1% | 2.65 | 14.8 / 1.3 |
| 12% + gate | +0.960 | 17.8% | 1.21 | 14.8 / 1.3 |
| 0% + gate | +0.726 | 19.1% | 1.03 | 14.8 / 1.3 |

1. Weaker coupling steadily increases leakage. People receive the floor simply by being present. Spread approaches one and the reward for extra work disappears.
2. In 40 periods the gate removes 14.8/18 bad actors and mistakenly removes 1.3/52 good members (figures as reported). Leakage falls from 15.8% to 11.1%. Selection and removal may explain Mayo’s success, with salaries keeping volume incentives out of the way.
3. Strong coupling plus the gate performs best here. The gate supplies an automatic trigger for §1.6.
4. With the gate, three settlement and aggregation settings give nearly identical leakage around 17.8%. Removal matters more than clawbacks and medians.

**Critical limitation.** Hard-coded types never change behavior. This answers which allocation leaks less given a fixed number of cheats. Mayo’s argument concerns how many people choose to cheat. We need a response function of variable gains less removal risk before ruling that approach out. We also lack Mayo’s lifetime employment, high industry incomes and external licensing filter. A pure floor conflicts with C1.

The behavioral rerun follows. Still to do: link mistaken removals to sponsor penalties under §1.5.

##### sim5 — behavioral response, rerun 2026-09-19

[sim5](scripts/sim5.py) ([results](scripts/results5.json)) makes 34 of 60 members opportunists with θ ~ U(0,1). Each period they cheat if `θ × gain > risk + floor`. Gain scales with variable share × cheating multiplier. Risk scales with observed removal rate among cheats × remaining periods. Padding reduces current production to 0.3× and collusion to 0.6×. Output measures actual total production.

| Variable share | ρ | Cheating periods | Excess | Spread | Removed, opportunists / good | Output |
|---|---|---|---|---|---|---|
| 75% without gate | +0.879 | 96.6% | +8.9% | 3.04 | — | 1809 |
| 25% without gate | +0.884 | 90.1% | +16.2% | 1.48 | — | 1860 |
| 0% floor only | 0.000 | 0% | +3.5% | 1.00 | — | 2521 |
| 75% + gate | +0.856 | 95.1% | +10.5% | 3.00 | 14.6 / 0.7 | 1745 |
| 12% + gate | +0.936 | 52.1% | +8.4% | 1.37 | 13.1 / 1.9 | 2041 |
| 0% + gate | +0.652 | 0% | +3.1% | 1.67 | 7.2 / 4.3 | 2389 |

1. This partly supports Mayo. Variable pay fuels costly cheating. With strong coupling roughly 97% of opportunist periods involve cheating. Output falls 28% versus the pure floor (1809 vs 2521). Holding the number of cheats constant distorted sim4.
2. The pure floor also fails. With ρ=0 and spread=1, contribution loses its reward. Without cheating the gate punishes honest low performers (4.3 mistaken removals).
3. **12% plus the gate** gives the highest ρ (+0.936), roughly halves cheating and raises output 13% over the current plan while retaining a 1.37 spread. This challenges sim2 and sim4’s 75% default. Start §1.9 with a large floor and a small variable component.
4. The gate enables weak coupling by shifting rewards toward continued membership and responsibility, much like salaries combined with rigorous peer decisions at Mayo.
5. Doubling risk sensitivity (risk_weight 2.0) only cuts cheating from 78% to 66%. Reducing gains works better than raising detection probability, consistent with dropping audits.

**Limits.** Fixed behavior favors strong coupling in sim4. In sim5 honest effort always equals full capacity regardless of pay, favoring weak coupling. The model omits shirking under flat pay. The cheating multiplier (2.0), risk weight and floor are assumptions. Trust the directional pattern more than the 12% crossover. The model lacks real-world appeals and accountability under §1.5.

**Highest-priority decision (§§1.9, 2).** Test a 70–85% base and 15–30% variable share alongside the bottom-decile three-period gate and one exemption for the top 30% (§1.4). Model honest output as a function of marginal variable reward. Does the best range stay within 10–30%?

Before the §6 stress test, read arXiv:2505.16068 on vulnerabilities in quadratic, mean and median rules and simulations. Run honest participants, cheating groups and blame-shifting sponsors for N periods. Check whether random assignments with deferred clawbacks curb collusion and whether dispersion alerts misfire.

### 3.4 Financing and surplus without self-perpetuating capital — analysis v0.1, 2026-08-22

The [financing evidence](references/en/anti-accretion-financing.md) covers redeemable equity, Organically Grown Company’s 2018 structure and waterfall, and Purpose veto shares. Existing templates suffice. They impose a strategic boundary.

#### 3.4.1 Redeemable equity

A company gradually repurchases investors’ shares through distributions linked to revenue or free cash flow. Typical Innovative Finance Playbook terms include 3–10% of that base, a hard cap of 2–5× principal and a requirement for declared payments backed by retained earnings. Slower growth reduces distributions without the burden of fixed interest. No exit or recurring dilutive funding is required. Purpose Ventures, Indie.vc and Exponential Creativity Ventures use variations. Public term sheets exist.

Annualized, even 2–5× can be expensive. This quasi-debt buys independence over control, mission and exit timing.

#### 3.4.2 Adopt the OGC 2018 waterfall

1. Cover all operating costs and debt obligations.
2. Pay cumulative, capped preferred dividends.
3. Direct remaining profit to members and social value.

Beyond baseline distributions, OGC routes 60% of additional profit to stakeholder groups until investors reach a preset dividend threshold, then 80%. This supplies a benchmark for §2.

**Preferred shares carry no votes.** RSF Social Finance, Purpose Evergreen Capital and Candide Group accepted a long horizon and capped returns with an exit explicitly off the table.

#### 3.4.3 C3 wording adopted on 2026-08-22

The earlier ban on distributing surplus to pure capital holders seemed inconsistent with OGC’s capped dividends. Section 0.0 now distinguishes the two arrangements by four tests.

| Test | Prohibited accumulation | Permitted cost of capital |
|---|---|---|
| Return | Uncapped and compounding | Hard cap, simple return |
| Term | Perpetual | Ends at redemption |
| Control | Follows shares | No voting rights |
| Rationale | Continued extraction through ownership | Price time and risk once, then settle fully |

#### 3.4.4 Early contributors’ risk — Deferred Contribution Claim (DCC), v0.1, 2026-08-22

OGC had to buy out owners. We start without shareholders but lack the upside startups use to offset low early pay and high risk. Without compensation we could lose even those willing to share that risk (§0.1).

##### The insight

The difference between market pay and actual pay is economically an investment. Repay it on the same capped, finite, noncompounding, nonvoting terms as aligned capital. It passes all four C3 tests. Governance follows membership. Early status never earns perpetual interest.

##### How a DCC works

1. Accrue immediately: `DCC += (external market rate − actual pay rate) × duration`. Use an independent benchmark under §3.3 safeguard 2. Members cannot set their own benchmark.
2. Cap the risk premium in the same range as aligned financing (indicatively 2–5×). **Labor’s premium must never be lower than capital’s.** Otherwise capital regains privilege.
3. Give DCC its own waterfall tier, preferably alongside or ahead of capped external claims. Ranking remains open.
4. Cancel on full payment. Forbid transfer and trading, which would recreate a financial asset. Inheritance remains open without allowing circulation.
5. Always pay the full C2 living floor in cash. Accrue only the gap above that floor and below market pay.
6. Departing members retain earned claims after settling outstanding penalties, consistent with restoring state under §1.8.

##### Symmetry in practice

| Entitlement | External capital | Early labor |
|---|---|---|
| Finite, capped, noncompounding return | Yes | Yes |
| Votes attached to the claim | No | No |
| Continuing pay for contributions | No | Yes |
| Governance through membership | No | Yes |

Both bear the same risk-pricing rules. Only contributors also receive ongoing compensation and participate in governance. This gives §0.0 a practical meaning.

##### Limits

A 2–5× ceiling cannot compete for people seeking 1,000× upside. This is the selection effect accepted in §0.1. DCC is a real liability that reduces early distributable surplus and must enter C1 runway calculations. Its treatment as deferred compensation or debt, taxation and cross-border effects remain unresolved.

##### New decisions

- [ ] Set a premium at least equal to aligned capital’s.
- [ ] Rank claims ahead, equally or behind. Priority could deter investors and subordination could deter early contributors.
- [ ] Choose a market benchmark and dispute process.
- [ ] Decide inheritance. Favor inheritance without trading.

#### 3.4.5 Available legal structures and protections

- OGC’s perpetual purpose trust (PPT) held 51% in the 2018 structure.
- The Mayo brothers placed assets and future surplus in trust through the Mayo Properties Association (1919). Physicians held no equity and received no dividends. Surplus returned to care, education and research. The draft cites this early voluntary separation of founders and capital as a way to forestall succession drift. Supporting institutions included fixed salaries without volume incentives, committees, rotating dual departmental leadership and nonfinancial assessments largely separated from pay (§3.3.7). Source: Zhang Linxian, *The Essence of Mayo*, China Machine Press, 2018. The draft finds the institutional facts more reliable than the loose historical narrative.
- The Purpose Veto-Share service protects steward ownership from within the company and addresses succession risk (§0.1).
- Patagonia, Ecosia, Sharetribe, elobau and OGC have embedded stewardship in legal structures. Resources include the SOFIN capital network and free materials and courses on Steward-Ownership Aligned Financing (SOAF).

#### 3.4.6 Two strategic boundaries

1. Revenue precedes redeemable financing. Bootstrap cash flow in phase one (§7). Raise aligned financing in phase two.
2. Costly capital and cash-flow requirements favor capital-light activities with early revenue. Accept that most capital-intensive fields are out of reach. Choose the field accordingly to avoid the financing disadvantage identified in §0.1.

#### 3.4.7 Remaining questions

- [ ] Measure well-being and social value and determine how the dashboard informs allocation and governance without putting happiness into formulas.
- [ ] Set X in runway ≥ X, including DCC liabilities.
- [x] DCC v0.1 adopted for early risk (§3.4.4), with four parameters open.
- [x] C3 revised in §0.0 on 2026-08-22.

### 3.5 Compute sovereignty — analysis v0.1, 2026-09-09

Candidate constitutional rule C5 (§8.0) would prohibit privatization of the compute and model commons. This section asks how to secure usable compute financially and technically as AI shifts scarcity away from labor.

#### 3.5.0 Five dependencies

| Layer | Bottleneck | Scope for control |
|---|---|---|
| Chips | NVIDIA, TSMC, supply controls | Design and inventory, little manufacturing (§3.5.7) |
| Energy | Grid and prices | Partial ownership through solar over time |
| Hosting | Cloud providers and data centers | Own a small cluster |
| Model weights | Closed APIs vs open weights | Choose open weights for maximum leverage |
| Inference software | vLLM, llama.cpp, SGLang | Already shared infrastructure |

Control the upper three layers and retain alternative suppliers for chips and electricity, where complete independence is out of reach.

#### 3.5.1 Own a reserve and rent extra capacity

Like a grain reserve, a minimum holding protects survival. Owning everything would violate §3.4.6. Renting everything would put the commons under someone else’s control.

- **Own essential compute.** Keep reviews, bookkeeping, governance and daily AI collaboration running during supply interruptions. For 20 people using a 70B open model, the draft estimates a few consumer GPU machines or Mac Studio-class systems, on the order of tens of thousands of dollars.
- **Rent growth capacity** for surges, fine-tuning and bulk inference. Always retain multiple suppliers.

Add months of independent compute operation alongside months of cash in C1 runway.

#### 3.5.2 Six approaches

1. Open weights are the cheapest and strongest first defense. A closed API cutoff can stop work. With weights in hand, change machines. Allow closed APIs only in replaceable roles.
2. Put every AI call through a common gateway that can switch providers or self-host.
3. **Compute Land Trust.** Community land trusts retain land while members hold use rights. Register GPUs to the Purpose Foundation or a PPT. Forbid pledging, selling or dividing hardware among members. Reusing the §8.6 veto foundation avoids another entity.
4. **Compute cooperative.** In the 1930s farmers built electrical cooperatives where private utilities declined rural service. The draft notes their networks now cover roughly half the US by area. Ten organizations can pool capital for a cluster beyond any one’s means, extending §1.1 invitations across organizations.
5. Over time locate machines near cheap power, as Bitcoin miners have done. Combine solar generation with owned hosting.
6. Treat decentralized networks (Akash, io.net, Prime Intellect, Petals) as distant fallbacks. Inference is plausible, frontier training impractical and economics unstable.

#### 3.5.3 Conflict with the capital-light strategy

Compute is capital intensive. Amend §3.4.6 with a capped exception. Count only essential compute as capital expenditure in C1 reserves alongside DCC liabilities. Expense all rented growth capacity as operations.

#### 3.5.4 Limits

Supplier prices and supply controls still matter. Designs, inventory and multiple foundries reduce single-party cutoff risk (§3.5.7). Open models may lag closed models by one or two years, an accepted trade-off like §0.1. Equipment fails and GPUs depreciate quickly. Budget replacements or the reserve could vanish in three years.

#### 3.5.5 Why sovereignty matters

When AI drives production, compute, power, data and models become scarce. Concentrated control could prevent a commons from bootstrapping at all. This makes C5’s external rental boundary especially important. The organization is a small prototype in which productive resources are shared, people earn for judgment and responsibility, and capital receives a capped cost.

#### 3.5.6 Open decisions

- [ ] Define the essential floor by headcount, core queries per second or months of endurance.
- [ ] Set months of independent operation alongside C1 cash runway X.
- [ ] Choose the veto foundation or a dedicated trust to hold hardware.
- [ ] Set depreciation and replacement provisions.
- [ ] List approved core open weights, fallback paths and permissible closed API roles.
- [ ] Define how joint cooperatives enforce C5 across organizations.

#### 3.5.7 Reassessing chips — 2026-09-09

Goden asked whether solar power, a small server room and fully automated fabrication could yield independent chips and whether compute needs determine cost. The revised conclusion distinguishes frontier fabrication from designing and stocking adequate chips.

**1. Fabrication costs depend on capital equipment.** Depreciation accounts for over 60% in the draft’s estimates. Modern fabs already operate with very little labor. AI can improve yield, scheduling and defect detection by percentage points without changing the order of magnitude.

| Process | Fab cost | Bottleneck |
|---|---|---|
| Frontier 3/2 nm | $20–30 billion | Over ten ASML EUV tools at $200–400 million each, Zeiss optics, Cymer lasers and thousands of suppliers |
| Mature 28 nm | $5–10 billion | ASML/Nikon immersion DUV |
| Older 180 nm, used 200 mm line | $100–500 million | Used machinery |
| Japan’s Minimal Fab, half-inch wafers, ~1 µm | ~$5 million per line | Desktop equipment |
| Sam Zeloof’s garage, 10 µm, ~1,200 transistors | ~$10,000 | Homemade equipment |

**2. What could a small solar-powered facility make?** A $5 million Minimal Fab at about 1 µm compares to an H100 at 4 nm. The rough density ratio is (1000/4)² ≈ 60,000. With frequency, leakage and efficiency, compute per watt differs by four to five orders of magnitude. HBM (SK hynix, Samsung, Micron) and CoWoS packaging (TSMC) add tighter constraints than logic. The draft estimates that buying and storing 500 used GPUs with the same budget would be three orders of magnitude better.

**3. Three feasible paths**

- **Design.** OpenROAD/Yosys, open process design kits (SkyWater 130 nm, IHP 130 nm, GF 180 nm) and RISC-V can cut independent design costs from tens of millions to tens of thousands. TinyTapeout starts around $150 and a 130 nm multi-project wafer run costs tens of thousands. AI can help layout, routing and verification, as Google’s AlphaChip work on TPUs illustrates. Own the design and outsource fabrication.
- **Inventory.** With GPU lives estimated at 5–8 years and used prices falling, buy outright and hold spares. The draft estimates a three-order-of-magnitude saving over fabrication.
- **Multiple foundries.** The draft lists SkyWater (US), IHP (Germany) and GF (Singapore) for mature open processes outside EUV restrictions. Groq’s first generation at 14 nm and Tenstorrent at 12 nm illustrate mature-node inference. Nonrecurring 28 nm tape-out costs of millions make this a cooperative undertaking (§3.5.2).

**4. When could local fabrication work?** A new architecture independent of EUV and HBM might use in-memory, analog or optical computing, or aggregate thousands of weak chips. These possibilities remain experimental. Chips are the deepest capital barrier in branch A and C5’s hardest layer.

**5. Replacement for §3.5.4’s first point.** EUV, HBM and packaging concentration keep fabrication beyond reach even with AI. Design autonomy through open EDA, PDKs and RISC-V and ownership through inventory and depreciation budgets remain attainable. Secure designs, enough machines and at least three foundries.

- [ ] Choose spares at N+1 or N+30%, for example.
- [ ] Decide whether to pursue a long-term RISC-V 130/180 nm inference design using open tools or rely on inventory alone.

#### 3.5.8 Shared foundation, organizational LoRA and local execution with task-level collaboration — direction approved by Goden, 2026-09-09

Can ordinary CPUs and GPUs contribute to a public AI network through sheer numbers? Use the strongest open foundation, adapt weights for individuals and tasks, and execute assigned subtasks locally. Consumer GPUs will not pretrain frontier models. Parts of a larger distributed job still need coordination.

**1. Bandwidth limits.** The draft compares roughly 900 GB/s over data-center NVLink/InfiniBand with residential uploads of 20–100 Mbps (around 0.01 GB/s), a four-to-five-order gap. Synchronizing gigabytes of gradients per step could take hours at home. Folding@home reached 2.4 exaFLOPS in 2020, surpassing the fastest supercomputer for independent folding jobs requiring no inter-task communication.

DiLoCo (500× less communication), Nous DisTrO (857–10,000×), Prime Intellect’s INTELLECT-1/2 and Psyche show progress. Training remains over an order of magnitude slower with H100-class nodes. Mass consumer training remains unproven. A 24 GB 4090 must split large 70B workloads, adding round trips. The draft estimates 4090 performance per watt at one-third to one-fifth of H100. Residential electricity compounds the cost. It questions sustained utilization in commercial networks (Akash, io.net, Render, Bittensor) and sees stronger prospects in mission-driven volunteer networks.

**2. Three complementary layers**

| Layer | Work | Reason |
|---|---|---|
| Foundation | Strongest open model from frontier labs or public training networks | Leave capital-intensive pretraining to large clusters and share open weights |
| Adaptation | Members fine-tune LoRA/QLoRA for domains or preferences | The draft estimates hours for 70B QLoRA on a single 24 GB card |
| Execution | Each machine runs inference for its own subtask | Keep source data local and exchange outputs |

For internal use electricity is an operating expense. Only adapters of tens of MB and deliverables need move. This protects private data in local execution and avoids scoring raw compute under §3.3.

**3. Goden’s clarification on task-level cooperation**

| | Tensor parallelism | Task collaboration |
|---|---|---|
| Exchange | GB of gradients or activations each step | KB–MB of text, code, files or findings |
| Timing | Synchronous, milliseconds | Asynchronous, minutes to days |
| Home broadband | Inadequate | Ample |
| Analogy | Neurons in a brain | People in an organization |

Decompose the job, run local inference with each node’s LoRA, submit artifacts and assemble them as in MapReduce, microservices or human teams. This avoids the synchronization bottleneck but creates two needs.

1. Poor subtasks hurt downstream work. Verify outputs through acceptance tests, S2 reuse and dependencies, deferred settlement and clawbacks. Humans and AI share a contribution mechanism. Downstream acceptance and reuse supply agents’ objective layer (§3.2).
2. A coordinator must decompose and dispatch tasks, track dependencies and reassign failures. An offline node mirrors §1.7 dormancy. This defines the missing human-role and agent orchestration component in §§4–5.

**4. Three ownership categories.** Open foundation weights belong to the public commons. Jointly trained domain or task LoRAs belong to the organizational commons and are C5’s primary target. Personal LoRAs remain private property earned by contribution (§0.1 rule 2). The distinction parallels score separation.

**5. Roadmap**

1. Pool idle member GPUs now for internal inference using Petals, exo or llama.cpp RPC. This offers a near-zero-cost starting point for §3.5.1 consistent with C5.
2. Distribute naturally parallel data synthesis, evaluation, RL rollouts and embedding jobs now.
3. As a fallback, participate in public training networks like Psyche or Prime Intellect for shared model rights and continued access to open foundations.
4. Exclude frontier pretraining on consumer cards.

**6. Limits.** Every node inherits a foundation model’s possible one-to-two-year lag. Retain the public-training hedge. Assembly quality depends on human judgment in task decomposition (§3.1).

- [ ] Govern ownership, edits, merging and rollback of organizational LoRA versions.
- [ ] Define S2 acceptance rules and whether rejection triggers clawback.
- [ ] Build a coordinator or extend LangGraph/CrewAI with a task market and dependency graph.
- [ ] Specify minimum pool availability and reassignment time after disconnection, consistent with dormancy.

#### 3.5.9 Compute Mutual Credit — v0.1 approved by Goden, 2026-11-13

Why would members contribute idle capacity for the first two roadmap items? Goden’s conditions are that pooling must unlock something individuals cannot do alone and that contributors and users must be the same people. See the [earlier discussion note](references/en/compute-mutual-credit.md).

**1. AI Horde as a cautionary case.** The 2026-11-13 21:30 snapshot recorded about 192 million images overall, 168,000 that day, just 24 image and 38 text workers online and 473 images queued. Donations supported the service. Kudos never expired and could be gifted but not sold. GPU owners often lacked demand and those needing compute lacked GPUs. Standalone jobs offered little pooling benefit. Anonymous free access diluted priority, contributors paid electricity, free alternatives improved and network effects were weak.

**2. Three benefits only the pool can supply.** Tokens merely keep accounts.

1. The strongest draw is an organizational LoRA trained with everyone’s task data and compute beyond one card’s capacity.
2. Parallel subtasks compress a 200-hour batch into a few hours.
3. Different hardware complements other machines and the pool continues when a member shuts down. This provides mutual insurance.

**3. Adopted rules**

| ID | Rule | Rationale |
|---|---|---|
| R1 | Each month contribute at least N standard work units or equivalent cash to the compute trust (§3.5.2). | Members without GPUs can pay. Invitations prevent anonymous free use. |
| R2 | Membership includes organizational LoRA access without a token threshold. | R1 already requires contribution. A second barrier would allocate ownership by contribution and conflict with C5. |
| R3 | Tokens determine queue priority during congestion and guarantee no volume. | Prevent simultaneous redemption runs. |
| R4 | Measure standard work by task type instead of GPU hours. | Compare unlike devices. |
| R5 | Balances decay and cannot transfer. | C3 and C4. |
| R6 | Defer settlement, permit clawbacks and freeze newcomers’ rewards for one week. | §3.3 safeguard 3 and AI Horde. |
| R7 | Cap any individual or group separately at 25% of tokens and 25% of supply. | Prevent queue monopolies and collapse after a single departure. |
| R8 | Redeem only for inference, LoRA and batch jobs feasible on consumer cards. | Excludes pretraining under §3.5.8. |
| R9 | Reimburse electricity at cost as a C1 operating expense outside the mutual pool. | No profit or compute market, consistent with C3 and §3.5.3. |

Membership carries obligations and shared LoRA access. Tokens govern queue order.

**4. Keep two ledgers.** Organizational jobs earn contribution scores under §3.3. Personal jobs earn only mutual credits with no monetary value. Mixing them double pays and restores the commercial power-cost problem.

**5. Limits.** Twenty members might supply twenty cards, giving only tens-fold parallelism. Cloud spot instances can beat raw compute economics. The value is joint LoRA and keeping private data off third-party clouds. Jobs can still move data to other members’ machines. Sensitive dispatch rules remain open.

- [ ] Set N and the cash equivalent, perhaps from third-party spot prices.
- [ ] Define and calibrate work units by task type.
- [ ] Choose decay and congestion priority formulas.
- [ ] Require verifiable evidence for electricity claims (§3.3 safeguard 2).
- [ ] Define local-only and trusted-node data boundaries.

## 4. Reusable open-source components

The original inventory dates to July 2026. Status labels reflect that snapshot.

| Use | Project | License | Status in the draft |
|---|---|---|---|
| Peer allocation | Coordinape | AGPL-3.0 | Slowing, closest to collective assessment |
| Reputation and contribution weighting | Colony | GPL-3.0 | Active, reputation decays as members leave |
| Off-chain voting | Snapshot | MIT | Active, de facto DAO standard |
| Treasury multisig | Safe | GPL/MIT | Active, enterprise grade |
| Sybil resistance | Gitcoin/Human Passport | — | Active, identity scoring |
| DAO framework | Aragon OSx | AGPL-3.0 | Active, modular |
| AI orchestration | LangGraph | MIT | Production grade |
| AI role collaboration | CrewAI | MIT | Roles, goals, tasks |
| AI company simulation | FoundationAgents/MetaGPT | MIT | Models company structure |
| Virtual software company | ChatDev | Apache-2.0 | AI CEO, CTO and programmers |
| Representative committees and budgets | pabutools / abcvoting | MIT / MIT | Active academic MES, PAV and core checks. Cities use MES (§8.10). |

Avoid retired projects SourceCred (2023-02), DAOstack arc (2023-01), the old Gitcoin repository (2024-08) and OpenAI Swarm (use openai-agents-python). Holaspirit and GlassFrog are proprietary. No mature open-source tool unifies a human role graph with AI assignments. This is an opportunity for original work.

Governance documents include Holacracy Constitution v5.0 (CC BY-SA 4.0) and Sociocracy 3.0 (CC, recommended foundation). Legal options include steward ownership (Purpose Foundation / Verantwortungseigentum), B Corps and Wyoming or Marshall Islands DAO LLCs.

## 5. Provisional starting stack

| Layer | Approach |
|---|---|
| Identity | Gitcoin/Human Passport for Sybil resistance |
| Membership | Permanent invitation DAG with active and dormant nodes |
| Contribution | Automated evidence and signed reviews yield absolute scores |
| Reputation | Percentiles govern quotas and top-30% forgiveness |
| Distribution | Base plus contribution pay through Safe, with surplus under §0.0 |
| Governance | Snapshot for amendments, collective decisions on removals |
| Legal structure | Steward ownership / Purpose Foundation plus a Wyoming or Marshall Islands DAO LLC |
| AI coordination | LangGraph or CrewAI, optionally MetaGPT or ChatDev |

A DAO still needs legal standing and operational compliance beyond on-chain governance. The role graph and AI assignment system need custom integration.

## 6. Next steps

- [x] §3.4 financing v0.1 (2026-08-22). Redeemable equity, OGC waterfall, DCC and revised C3. Measuring well-being and social value remains open.
- [x] §3.3 measurement v0.2 simulated on 2026-08-22 with sim2 and sim3. Add confidence intervals, strengthen clawbacks and investigate C.
- [x] §3.5 sovereignty v0.1 (2026-09-09). Five dependencies, owned floor plus rentals, six approaches and the capital-light exception. Of six open settings the essential floor and C5 rental boundary matter most.
- [x] §3.5.9 mutual credit v0.1 (2026-11-13). Mandatory contribution, shared LoRA, priority credits, two 25% limits and C1 electricity costs. Five decisions remain.
- [ ] Derive compensation weights from capabilities (§3.1).
- [ ] Resolve §3.2. **Replaceable agents can do substantial work yet score near zero on S3 because another agent could substitute.** A 2026-09-09 perspective treats this as the limiting case when AI produces everything. People earn for judgment, accountability, review, invitations and connections. Compute must then be shared (§8.0 candidate C5).
- [x] §8 governance v0.1 finalized 2026-08-22 with eight L0 rules, four thresholds, C4 at L1, default sunsets, reputation stakes, random juries and an external guardian. Eight questions remain. Veto-holder accountability is weakest (§8.6).
- [ ] Resolve accounting and legal interfaces before the first real payment. Is base pay salary or distribution? How do DCC, tax and cross-border membership work?
- [ ] Stress-test honest agents, cartels and sponsors who shift blame over N periods. Check collusion and insularity. Sim2–5 partly cover this (§§3.3.6–7). Compare arXiv:2505.16068 and add effort response.
- [ ] Fill evidence gaps with primary sources on Morning Star CLOU, Haier microenterprises, Valve, Bridgewater, 360-degree review failures and Gitcoin COCM.
- [ ] Resolve §2 item by item.

## 7. Self-hosting at launch — open development and iteration

**Make the framework its own first user.** If a contribution-paid organization that improves itself cannot build this framework under its own rules, the design fails its first test. The framework itself is the first product.

- Invite Goden, friends and willing early contributors (§1.1).
- Record who wrote §3.3 or tackled §3.4 as contribution credit to test compensation.
- Run a signed review of who deserves how much recognition (§1.10).
- Raise the reputation of someone who brings in exceptional talent (§1.3).
- Design, critical reasoning and architectural improvements are hardest to measure. Their reliance on peer review immediately tests §3.3.

Avoid asking unfinished v0.1 rules to govern their own developers all at once. Begin with a log and occasional lightweight signed reviews. Introduce tools or on-chain processes as the rules mature.

**Minimum launch setup**

1. Publish the specification on GitHub or Radicle.
2. Record who did what.
3. Run one signed peer-review round in issues or a spreadsheet before adopting Coordinape.
4. Use §§0.0 and 0.1 as the founding charter’s preamble.

## 8. Rules for changing the rules — v0.1 finalized 2026-08-22

The original two-score separation assigned entry to reputation and pay to contribution. It left rule-making authority unassigned. Someone would fill that gap by default. This section explicitly allocates authority and sets thresholds for changes.

### 8.0 L0 — eight constitutional provisions beyond internal amendment

| Provision | Protected outcome | Source |
|---|---|---|
| Objective | Maximize social value subject to all constraints. | §0.0 |
| C1 | Remain profitable with healthy reserves. The threshold X belongs to L3. | §0.0 |
| C2-1 | No member’s pay may fall below basic living needs. | §0.0 |
| C2-2 | No compulsory retention. Everyone can leave under any circumstances. | §0.0 |
| C2-3 | No anonymous penalties or demotions. Require attribution, reasons and appeal. | §0.0 |
| C2-4 | Ownership alone cannot extract the product of others’ work. | §0.0 |
| C2-5 | Collective benefit cannot override these individual rights. | §0.0 |
| C3 | Prohibit perpetual, unlimited returns carrying control. Apply the four tests. | §§0.0, 3.4.3 |

#### Three tests to keep L0 small

1. Does the provision explain why we exist or how we work? Purpose belongs at L0, implementation at L1/L2.
2. Would violating it change the organization’s identity? If so, protect it at L0.
3. **Could a room full of rational beneficiaries vote it away?** If so, it must enter L0.

The last test matters most. In a critical project everyone who stays might benefit by forcing a key member to stay too. That is exactly when C2-2 needs constitutional protection.

#### What deliberately remains outside L0

| Level | Items |
|---|---|
| L1 | Separate scores, permanent DAG, no unilateral removal, C4 influence rules and three-layer pay |
| L2 | §3.3 signals and safeguards, waterfall order and DCC mechanism |
| L3 | k=4, delay N, DCC multiple, reserve X and numerical concentration caps |

C2-1 protects a standard of living. The means of delivering it, including base salary, number of layers and their proportions, remain open to innovation.

Consider anonymous reviews proposed to deter collusion. Fully anonymous sanctions breach C2-3. Section 1.10’s compromise of public reasons with partial shielding from the recipient keeps an identified responsible party and appeal route. That option is debatable at L1.

#### Candidate ninth L0 provision — compute and model commons, proposed 2026-09-09

**C5 (candidate).** Productive resources the organization depends on, including compute, weights, data and AI agents, form an organizational commons protected from privatization. No member, faction or external investor may use ownership to extract distributions or authority.

The 2026-09-09 refinement (§3.5.8) treats open foundations as public commons, task and domain LoRAs and owned compute as organizational commons protected by C5, and personal LoRAs as private property.

If AI can perform all production, scarcity moves to compute, energy, data and models. Returns on capital can become pure rent without even hiring workers. C2-4 and C3 become survival constraints, yet they regulate returns while leaving ownership open. Whoever controls compute could decide everything.

**Apply the three tests**

1. Shared compute is foundational. Cloud selection and bookkeeping belong at L2/L3.
2. Privatization would turn this into a compute owner’s firm hiring people to review work. Its identity would change.
3. In a shortage everyone might rationally grant a member or investor priority in exchange for private capacity. The draft therefore makes a case for L0 protection.

As human production tends toward zero (§3.2), compensation can recognize judgment, responsibility, reviews, invitations and connections. Shared compute, human judgment and capped capital costs define the prototype. Near-zero counterfactual AI contribution then becomes central to the economy.

**Open questions.** Include data? Merge with C3? Govern through Ostrom-style rules or a simple transfer ban? Does interim cloud rental count as dependency on private productive assets? The current view treats rent as a cost, provided the organization controls ownership or exclusive access where it matters.

Keep L0 short. Eight rules are near the limit. The ninth is under consideration. Long constitutions accumulate provisions everyone knows and nobody observes.

### 8.1 Four amendment thresholds

| Level | Subject | Threshold |
|---|---|---|
| L0 | Eight provisions above | Internal votes alone cannot amend them. See external guardian (§8.6). |
| L1, constitutional structure | Score separation, permanent DAG, implementation of exit, no unilateral removal, three pay layers and C4 | Supermajority and two votes separated by N weeks |
| L2, mechanisms | §3.3 safeguards, waterfall order, DCC and disputes | Simple majority with empirical or simulation evidence |
| L3, parameters | Numerical settings | Low threshold to encourage experimentation |

The cooling-off period protects against emotional majorities and crisis-driven power grabs, a familiar route from democracy to authoritarianism.

### 8.2 C4 at L1 — accumulating influence while limiting entrenched power

Section 0.1 rules 2 and 3 allow unequal outcomes and channel status seeking toward public benefit. The draft explicitly rejects one person, one vote because it would suppress that motive.

| | Earned influence | Entrenched power |
|---|---|---|
| Source | Persuasion and repeatedly sound judgment | Guaranteed seats, vetoes or weighted votes |
| Transfer | Personal, disappears on exit | Can be transferred, inherited or bought |
| Decay | Fades during inactivity | Persists and compounds |
| Basis | Others choose to listen | Rules compel compliance |

Someone whose judgment everyone respects poses a different problem from a person guaranteed five votes by a rule they can pass to others.

**Four C4 rules**

1. Earn influence through contribution. Money cannot buy it (also covered in part by C3).
2. Prohibit transfer and inheritance. Influence drops to zero on exit.
3. Reduce it through inactivity, consistent with §1.7 and Colony’s reputation decay.
4. Cap voting weight for any one person or faction at approximately 25%, adjustable at L3.

The numerical starting point comes from review collusion (§3.3.4), where performance degrades gradually below 25% and collapses above 40%. The draft draws an analogy to coordinated voting blocs. A member can be especially influential without deciding alone.

**Implementation difficulty, 2026-09-20.** Applying rule 4 requires identifying factions, yet §3.3.0 finds collaboration and collusion indistinguishable in the data. For selecting k of m committee members, jurors or projects, §8.10 proposes core-stable voting. The design aims for proportionality to enforce the cap without classifying factions.

**Why L1?** Even a contribution-weighted oligarchy faces L0 protections. C2-2 preserves exit, C2-3 bars secret reprisals, C2-5 protects minorities and C3 blocks buying power. Exit is the ultimate check.

### 8.3 New rules expire by default

Every new L2/L3 rule expires unless someone actively renews it. This reverses the burden of proof. Under ordinary repeal processes, costly opposition lets obsolete rules accumulate. To survive here a rule needs someone willing to maintain it. Anything without a user, maintainer or acceptance test is a liability, however disguised. This includes rules. L0 and L1 do not expire.

### 8.4 Open proposal rights, demanding passage and flood control

RetroPGF 3 excluded 967 of 1,594 applications. Its [retrospective](references/en/contribution-metrics-evidence.md) noted that spammers had nothing at stake. Badgeholders faced voting fatigue and more than 15 direct messages each.

1. Anyone may propose. Eligibility barriers entrench insiders.
2. Stake reputation. Money stakes would give the wealthy more voice in breach of C4/C3. Rejection costs a little reputation. Passage returns the stake with a bonus.
3. Batch proposals into scheduled voting windows to prevent fatigue.
4. Keep the status quo without a quorum. Silence conveys no consent.

### 8.5 Dispute resolution through random juries

Clear boundaries (§1.1), graduated sanctions (§1.5) and community monitoring (§1.10) already reflect Ostrom. Conflict resolution completes the missing piece. Escalate only when the preceding stage fails.

1. Direct negotiation between parties.
2. An odd number of randomly drawn members without a stake in the dispute.
3. A vote of all members.

Publish written reasons and archive decisions under the same discipline as §1.10. RetroPGF 3’s jury-like random application screening was one of its successes and resembles the observer pool in §3.3.

### 8.6 Who guards L0?

Imagine a highly profitable deal conditional on giving an investor control. Every member votes yes. Internal checks cannot stop unanimous beneficiaries. Rational agreement itself can cause mission drift. This requires a guardian outside the membership.

Under the Purpose Veto-Share model (§3.4.5), an external foundation holds a restricted veto.

- It may veto only. It cannot propose, receive dividends or operate the organization.
- Its jurisdiction ends at L0. Interference in L1–L3 would create outside rule.
- Each veto requires public reasons.
- **Unresolved.** Who holds the guardian accountable and how can it be replaced?

### 8.7 Governance completes the right of exit

Hirschman pairs exit with voice. When voice fails, people have only departure to express dissatisfaction. Making governance usable reduces the cost of losing members.

### 8.8 Limits

- Unequal influence means unequal practical voice. Accept that under §0.1 rules 2 and 3 while C4 prevents sale, transfer, inheritance and excessive concentration. Competition for influence stays healthy only if the 25% ceiling works.
- A constitutional mistake can trap the organization. Allow correction with external consent while ruling out unilateral internal amendment.
- Below 20 members it may be impossible to draw an impartial jury. Phase in the process as in §3.3.
- Accountability for the veto holder (§8.6) is the weakest link.

### 8.9 Open decisions

- [ ] Set L1 supermajority and cooling-off interval N in weeks.
- [ ] Determine who judges L2 evidence and how to appeal a rejection.
- [ ] Set the default L3 sunset period.
- [ ] Size the proposal stake, refund and bonus.
- [ ] Calibrate voting concentration, provisionally 25% from §3.3.4.
- [ ] Set influence decay alongside reputation recovery and decay in §2.
- [ ] Set jury size, sampling pool and conflict criteria.
- [ ] Define replacement and accountability for the veto holder.
- [ ] Choose MES (established) or harmonic entropy (new, stronger theoretical target) for §8.10. Prefer influence-based budgets under C4 over equal budgets, which approach the one-person-one-vote model rejected in §8.2.

### 8.10 Core-stable selection for committees and budgets — v0.1 added 2026-09-20

The [research note](references/en/core-stable-committee-voting.md) credits Becker, Greger and Peters (arXiv:2609.11912, proof with GPT-6 Astra) with showing that the core in approval-based committee elections is always nonempty. A committee exists for which no coalition can use its proportional seat entitlement to improve every member’s outcome. The question dates to 2017. Epoch sought a counterexample, and the reported result went the other way.

In a field known for impossibility theorems such as Arrow and Gibbard–Satterthwaite, the draft sees a possibility result. Under approvals and a fixed number of seats, proportional fairness and coalition stability can coexist. This matters in an organization with multiple factions and free exit.

**Scope.** Limit this to choosing k of m options, including jury candidate pools (§8.5), rotating committees, social-value projects funded from surplus and batched proposals (§8.4). Continuous, adversarial contribution and pay allocation with delayed consequences stays under §3.3.

**Proposed application**

1. Give each member a periodic budget reflecting governance influence under C4. Allocate it to approved candidates or proposals. Each winner receives at most q=n/k.
2. The design expects a coordinated x% group to receive approximately x% of seats regardless of whether it is a faction, temporary alliance or spontaneous consensus. It proposes this as automatic enforcement of C4 rule 4.
3. Attach a checkable certificate to each losing option showing that supporters’ remaining budgets sum to less than q. Appeals can test that criterion, extending §1.10 and C2-3 to collective decisions.
4. The reported local optimum lies in the core. Greedy single-member swaps fit §3.3.0’s preference for procedures people can execute and improve.

**Limits.** Stability against coalition blocking still permits individual misrepresentation. Skip the machinery below 20 people (§3.3.3). Harmonic entropy is new. The conservative choice is MES, used in municipal participatory budgeting and implemented in pabutools and abcvoting.

The episode also illustrates S3 (§3.2). The authors reportedly doubted they would have found the result without Astra, yet a single prompt was insufficient. Humans set the stronger core+ target, rejected directions, rewrote the argument and verified it in Lean. This is judgment, orchestration and accountability (§3.1). Humans and AI jointly identified the right question.

---

**Maintenance.** Update the relevant section after each decision. Keep adopted rules, open parameters and research questions distinct. Git history records revisions.
