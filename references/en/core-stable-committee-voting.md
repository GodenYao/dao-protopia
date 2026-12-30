[中文原文](../core-stable-committee-voting.md) · [English specification](../../SPEC.en.md)

# Core-stable approval-based committee elections and DAO voting

Added 2026-09-20. Source: Becker, Greger and Peters (2026), *Existence of the Core in Approval-Based Committee Elections*, [arXiv:2609.11912](https://arxiv.org/abs/2609.11912). The source note credits GPT-6 Astra with a proof in a long interactive session, records Epoch AI FrontierMath Open Problems’ human+AI classification and reports a Lean formalization for the Hare quota. Aziz, Brill, Conitzer, Elkind, Freeman and Walsh posed the problem in 2017. Lackner and Skowron’s 2023 survey ranked it as the leading open question.

## 1. Problem and reported result

- With n voters and m candidates, elect k members. Voter i approves a subset Aᵢ and has utility `u_i(W) = |A_i ∩ W|`.
- A committee W belongs to the **core** if no coalition blocks it. Coalition S with alternative T blocks W exactly when `|S| ≥ q·|T|` at Hare quota q=n/k, so S proportionally merits that many seats, and **every member** approves more candidates in T than in W.
- Epoch asked for a counterexample with an empty core. The paper reports the opposite result, that the core is always nonempty.
- The proof combines a voting rule with payments. Each voter has budget 1, pays pᵢ꜀ to approved winners and retains rᵢ. Each winner receives at most q.
- **Harmonic entropy** rewards spreading the budget evenly across many approved winners. Uniform distribution over d coordinates gives harmonic number H(d−1). Concentration on one gives zero.
- Every local optimum under single swaps satisfies core+. Local search takes at most `4k(k+1)H_k` steps with one linear program per step, giving polynomial time.
- **Theorem 3.3.** W satisfies core+ exactly when a payment system exists with `p_iw ≤ r_i` and the remaining budgets of each losing candidate’s supporters sum to less than q. Each unsuccessful proposal can receive a verifiable explanation of its quota shortfall.

## 2. Proposed applications

| Specification | Starting point | Proposed application |
|---|---|---|
| §§8.5, 8.4 juries, rotating committees, public-benefit projects and batch votes | Random draws or simple majority | For discrete k-of-m choices, use harmonic entropy or MES and seek proportional representation through ballots. |
| §8.2 C4 rule 4, ≤25% per faction | Identifying factions conflicts with §3.3.0’s inability to distinguish collusion from cooperation. | The proposal expects approximately x% of seats for a coordinated x% group without labeling factions, temporary alliances or natural agreement. It aims to make the cap self-enforcing. |
| §8.4 proposal stakes | Stake reputation and recover it upon passage. | Allocate periodic influence budgets to proposals. Remaining supporter budget below q supplies an appeal criterion under §1.10 and C2-3. |
| §3.3.0 practical, adaptable rules | Design philosophy | Local optimality supports a greedy swap procedure people can follow. |
| §3.3.4 gradual degradation below 25% | Review layer | Pair randomized observer pools and a concentration threshold with proportional voting. |

## 3. Limits

Only approvals, additive utility and fixed k are covered. Continuous pay and contribution allocation face adversarial behavior and delayed consequences. Section 3.3 remains unchanged.

Core stability prevents coalition blocking. Individuals may still gain by misreporting. Below 20 members, skip this machinery (§3.3.3).

Harmonic entropy is new and properties beyond core+ remain under study. The conservative alternative, the Method of Equal Shares (MES), has municipal participatory budgeting experience and open implementations. It gives only a logarithmic approximation to the core, which the draft considers sufficient.

## 4. Human and agent roles (§3.2)

This is a real S3 counterfactual. Peters reportedly thought the team unlikely to find the result without Astra. A single prompt also proved insufficient. People set the stronger core+ target, rejected unproductive directions, rewrote the proof for correctness and readability and checked it in Lean. This illustrates §3.1’s judgment, orchestration and responsibility. Astra challenged the counterexample framing. Identifying the right question was a joint achievement.

## 5. Tools

- **pabutools** — Python participatory budgeting rules including MES, PAV and Phragmén.
- **abcvoting** — Python approval-based committee rules including core checks.
- **ABCVotingLean** — Lean formalization including existence of the Hare core.
