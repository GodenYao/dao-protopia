[中文原文](../compute-mutual-credit.md) · [English specification](../../SPEC.en.md)

# Compute Mutual Credit

**Historical discussion draft for §3.5.9.** This note records a proposal before approval. For the rules adopted on 2026-11-13, read §3.5.9 in the [specification](../../SPEC.en.md).

Goden proposed that members contribute idle GPUs for system tokens redeemable for priority when they need compute. These credits convey queue priority and have no monetary or compensation value. At this stage the specification contained only a pointer pending a decision.

## Precedents in order of relevance

| Precedent | Mechanism | Lesson |
|---|---|---|
| AI Horde kudos | Generate images or text for queue priority. Kudos never expire, cannot be sold and can be gifted. New workers face about a week of probation. Anonymous keys also work. | Closest prototype, but sustained scaling has proved hard. |
| Private tracker ratios | Restrict downloads below an upload-to-download threshold. | Contribution requirements can persist in a closed community when resources are scarce and free alternatives unavailable. |
| Time banks | An hour earns an hour, with no cash redemption. | Noncash priority can work when suppliers and users overlap. |
| BOINC / Folding@home | Honor points only. | Without redemption, points measure prestige and retention depends on mission. |

## Why AI Horde struggles to scale

1. GPU owners often have enough compute, while those needing compute lack cards. Mutual credit needs the same people on both sides.
2. Standalone jobs give contributors no access to workloads beyond one card.
3. Free anonymous access reduces the cost of contributing nothing and dilutes priority.

Other factors include electricity and wear borne by contributors, improving free alternatives, weak network effects and dependence on donations and grants. Offer something people cannot get alone, such as multiple GPUs, larger models or bulk processing. Limit noncontributor use meaningfully and begin within a small, closed community.

## Provisional settings at the time

- Measure standard work by task type. Heterogeneous GPUs make hours incomparable and easy to inflate.
- Redeem for priority without guaranteed volume. Restrict uses to inference, LoRA and batch work (§3.5.8).
- Make balances nontransferable and reduce them by roughly 5% monthly to discourage hoarding and financialization (C3/C4).
- Defer settlement, allow clawbacks and verify outputs instead of compute (§3.3 safeguard 3).
- Cap each person or group at 25% of the pool (§3.3.4 and C4 rule 4).
- Pilot an exo/Petals inference pool with a bookkeeping service among at most 20 people (§3.3.3).

## Questions at the time

How can the DAO recruit more suppliers? Should credits be a fourth measure or a form of S2 demand? Preserve score separation and prohibit conversion into pay.
