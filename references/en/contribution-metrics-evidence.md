[中文原文](../contribution-metrics-evidence.md) · [English specification](../../SPEC.en.md)

# Evidence for manipulation-resistant contribution measurement (§3.3)

Research dated 2026-08-22. The original review checked primary sources and records unsuccessful searches as “not found,” leaving open the possibility of evidence elsewhere. Every safeguard in §3.3 must trace to a documented observation here.

## 1. Shapley values in practice

The review found real applications but no demonstrated use for dividing pay among people.

| Application | Finding | Source |
|---|---|---|
| Tennessee Valley Authority water project costs | The familiar story overstates adoption. TVA engineers used equal allocation of nonseparable costs (E) and alternative costs avoided (A). Researchers later compared them with Shapley values and the nucleolus. TVA itself did not use Shapley. | Straffin & Heaney, *Game theory and the Tennessee Valley Authority*, International Journal of Game Theory (1981), [DOI](https://doi.org/10.1007/BF01770069) |
| Market research on key drivers | Commercial use of Shapley value regression | Pokryshevskaya & Antipov (2012), Journal of Retailing and Consumer Services. Antipov & Pokryshevskaya (2014), IJMR 56(3), 283–296. Vriens, Vidden & Bosch (2021). |
| ML explanations | SHAP is a production standard in daily use. | Lundberg & Lee (2017) |
| Multi-touch advertising attribution | Unconfirmed. The GA4 attribution help page never mentions Shapley. Industry observers often associate data-driven attribution with this family, without official confirmation there. | [Google Analytics Help](https://support.google.com/analytics/answer/10596866), retrieved 2026-08-22 |

Dams, model features and advertising slots cannot read the rules. People can read and optimize them. A game-theoretic solution to fairness can give participants a manual for exploiting the formula. Keep Shapley as a fairness criterion and avoid using it to compute each person’s periodic payout.

## 2. Two peer-allocation projects that ceased operating

### 2.1 Coordinape, 2021–2025

Originating at Yearn Finance, Coordinape let peers allocate GIVE to each other and became a widely used DAO allocation tool. The [official site](https://coordinape.com/), retrieved 2026-08-22, reads as a memorial.

> We made DAOs thrive from 2021–2025. The app is now sunset. This page is its monument.

The project reported over 500 DAOs and organizations running GIVE circles, over 50 million GIVE circulated and over 64,000 on-chain attestations on Base. Users included Gitcoin, Bankless, Olympus, Index Coop and Synthetix.

> The model didn't work perfectly everywhere. Like any system, it could be gamed and had blind spots. But for communities that had built real trust, it was revelatory.

The condition is decisive. Mechanisms amplify trust that participants have already built. A contribution-pay design must start with that trust.

The official timeline starts with an internal Yearn idea in 2020 and public launch and rapid adoption in 2021. CSV vouching and CoLinks followed in 2022, the CoLinks social graph in 2023, and the $CO token, Social Oracle and governance transfer to CoDAO in 2024. The app closed and contracts wound down in 2025.

### 2.2 SourceCred

The GitHub API check on 2026-08-22 found sourcecred/sourcecred unarchived but without a successor maintaining it. The last push was 2023-02-14 and the project had 499 stars.

### 2.3 GitHub activity snapshot

| Repository | Last push | Stars |
|---|---|---|
| sourcecred/sourcecred | 2023-02-14 | 499 |
| coordinape/coordinape | 2026-01-09 | 87 |

## 3. Optimism RetroPGF 3

The closest large-scale experiment recognizes contributions retrospectively, conceptually close to counterfactual assessment. Optimism’s own [RetroPGF 3: Learnings & Reflections](https://www.optimism.io/blog/retropgf-3-learnings-reflections) drew on over 300 pieces of feedback from badgeholder surveys, the governance forum, Discord and Telegram.

### 3.1 Scale reported by the project

- Applications ran from 2023-09-19 to 2023-10-23 and drew 1,594 submissions.
- Of 1,035 flagged for review, 967 were excluded, primarily after an influx of airdrop farmers following Airdrop #3.
- Voting ran from 2023-11-06 to 2023-12-07 with 145 badgeholders and 643 eligible applicants.
- There were 501 recipients compared with 195 in round 2. Eligible applications rose 330% round over round.

### 3.2 Four observed failure modes

**1. Letting reviewers choose introduces selection bias.**

> Badgeholders could self-select which applications to vote on. This resulted in selection bias, in which some badgeholders selected applications which they were already familiar with, and thought positively of, while not voting on applications which they were not familiar with or thought negatively of. The self-selection method does not guarantee that each application is receiving a review from a minimum number of badgeholders, making it less likely for an unknown applicant to meet quorum.

The project observed familiarity bias directly. This supports safeguard 1, random assignment without self-selection.

**2. Quorum pressure creates a popularity contest.**

> Applicants were in fear of not meeting the quorum and reached out to badgeholders en masse... each badgeholder received more than 15 DMs from applicants. This created a dynamic which was perceived more like a popularity contest, than an exercise in objectively evaluating the past contributions.

**3. Self-reported impact encourages vanity metrics.**

> Due to self-reported impact metrics, applications saw a lack of verifiable impact claims and the use of vanity metrics. Metrics were not standardized, which made comparisons among projects hard.

Most cited data came through links to Etherscan, GitHub, Dune, Twitter and Google Docs. Self-reporting recurred across three rounds. Safeguard 2 prioritizes third-party verification.

**4. Experts are stakeholders.** This conflict is structural and requires management.

> A dilemma which became apparent... is that badgeholders who are experts within a particular field usually also work in this field and are associated with one or multiple applications. If we expect the number of badgeholders to increase... we should expect more badgeholders to work on projects that are part of RetroPGF. To ensure an unbiased process, more research into collusion and bribery resistance is crucial.

Badgeholders could include their projects on their own lists with disclosure encouraged. The retrospective records concrete abuse.

> A handful of cases could be observed where this ruleset was abused to promote one's own application.

Even after three rounds and tens of millions of OP, the project acknowledged unresolved collusion and bribery risks. Design for a situation where everyone has a stake and recusal cannot carry the process.

### 3.3 Two counterintuitive outcomes

**1. Low dispersion can signal failure.**

> Low variance: The results of RetroPGF 3 do not reflect outsized impact well. The difference in rewards between a top 1% recipient vs a median recipient was about 6X (300K vs 45K).

Compressed rewards may measure mere presence while obscuring impact. This inspired the original fourth safeguard on dispersion. See §3.3.2 for its later revision to trend monitoring.

**2. Rewards missed some major sources of value.**

> the top 20% of projects in terms of sequencer fee revenue contributions received only 5% of rewards.

The largest recipient, Protocol Guild, divided 660K OP among over 100 full-time contributors, about 6K each. Meanwhile 112 individual applicants received 1.7M in total, about 15K each. Individuals and small teams received disproportionately high awards relative to large teams.

### 3.4 A rule worth adopting

Round 3 replaced round 2’s mean with the median to resist collusion. Badgeholder Michael Vandermeiden explained the rationale.

> median... a. preventing collusion (need much more voters to impact results) b. allowing badgeholders to vote based on area of expertise (projects not penalized for being on fewer ballots)

The median provides a low-cost defense and avoids penalizing projects appearing on few ballots.

### 3.5 Related research

Jay Yu et al., *Evaluating Voting Design Vulnerabilities for Retroactive Funding*, [arXiv:2505.16068](https://arxiv.org/abs/2505.16068), submitted 2025-05-21, cs.GT. The paper combines formal vulnerability proofs and simulations of Optimism’s quadratic, mean and median systems with practical recommendations. Read it before the §6 Python simulations.

## 4. Bayesian Truth Serum (BTS)

Theoretical references include Prelec’s 2004 *Science* paper, Prelec, Seung & McCoy’s *A solution to the single-question crowd wisdom problem*, *Nature* 541, 532–535 (2017-01-26, 252 citations at the time), on the surprisingly popular algorithm, and Witkowski & Parkes’ *A Robust Bayesian Truth Serum for Small Populations* (AAAI).

Searches across multiple engines returned papers, MIT NEL project pages and methodology literature. The review found no reliable evidence of a company or DAO deploying BTS in production for contribution allocation or compensation. Demote it from one of six central mechanisms to an experiment pending validation. Update this section if deployment evidence emerges.

## 5. Five lessons for §3.3

1. Use Shapley as a criterion. Even TVA did not implement it, and people optimize explicit formulas.
2. Prefer rough, independently verifiable measures over elaborate self-reports. RetroPGF repeatedly encountered this problem.
3. Assign reviews randomly. One rule addresses observed self-selection bias.
4. Expect experts to have interests. Manage conflicts without depending on recusal.
5. Treat narrow dispersion as a possible warning that the system measures attendance and misses contribution.

The evidence supports retrospective and counterfactual recognition while warning against reducing it to an algorithm, relying on self-reports or letting reviewers choose subjects. Coordinape’s closing lesson carries the most weight. Begin with real trust.

## Appendix. Research gaps

The original research round timed out before completing these checks.

- [ ] Obtain primary sources on Morning Star CLOU peer-negotiated pay, Haier’s Rendanheyi microenterprises, Valve peer rankings and Bridgewater Dot Collector.
- [ ] Study 360-degree review and stack-ranking failures, including why Adobe, GE and Microsoft discontinued practices and research on leniency bias.
- [ ] Examine Gitcoin quadratic funding defenses against collusion, including pairwise bonding and COCM.
- [ ] Determine whether CRediT author contribution statements reduced authorship disputes.
- [ ] Determine whether Vana, Ocean Protocol or Numerai actually pay data providers using Data Shapley.
