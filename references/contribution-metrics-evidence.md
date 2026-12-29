# §3.3 现实证据档案 —— 贡献度量抗操纵的实证基础

> 调研日期 2026-08-22。所有条目均一手源验证。**查不到的写「未找到」,不写「没有」。**
> 用途:§3.3 方案的每条护栏都必须指回本文件的一条实证,否则不许进规格。

---

## 一、Shapley 值:真实应用存在,但从未用于「给人分钱」

| 场景 | 真实情况 | 出处 |
|---|---|---|
| **TVA 水利成本分摊** | ⚠️ **经典案例被夸大了。** TVA 当年实际用的是「非分离成本均摊(E)」与「替代成本回避(A)」两种工程方法;论文是把这两种**事后**拿来与 Shapley、nucleolus 对比。**TVA 自己没用过 Shapley。** | Straffin & Heaney, "Game theory and the Tennessee Valley Authority", *Int. J. Game Theory* (1981), doi 10.1007/BF01770069 |
| **市场研究关键驱动分析** | ✅ 真在商业使用:Shapley value regression | Pokryshevskaya & Antipov (2012), *J. Retailing and Consumer Services*;Antipov & Pokryshevskaya (2014), *IJMR* 56(3):283-296;Vriens, Vidden & Bosch (2021) |
| **机器学习解释性 SHAP** | ✅ 生产级行业标准,天天在跑 | Lundberg & Lee (2017) |
| **广告 multi-touch 归因** | ⚠️ **未证实。** 查 GA4 官方 attribution 帮助文档(support.google.com/analytics/answer/10596866)**全文无 "Shapley" 字样**。业界普遍认为其 data-driven attribution 是 Shapley 系,但**官方未如此表述** | Google Analytics Help,2026-08-22 抓取 |

**关键共性:所有成功落地场景的分摊对象都是「不会读规则的东西」** —— 水坝、模型特征、广告位。
一旦对象是**会读规则并优化自己的人**,博弈论的「公平解」就变成了「攻击面说明书」。

**结论:Shapley 只能当判据(什么叫公平),不能当算法(每期算谁拿多少)。**

---

## 二、组织内同伴分配:两个明确的死亡案例

### 2.1 Coordinape —— 已 sunset(2021–2025)

Yearn Finance 起源的同伴互给 GIVE 机制,DAO 圈最广泛采用的贡献分配工具。
**官网现在是一块纪念碑**(coordinape.com,2026-08-22 抓取):

> We made DAOs thrive from **2021–2025**. The app is now sunset. **This page is its monument.**

峰值规模(官方自述):**500+ DAO/组织**跑过 GIVE circle、**50M+ GIVE** 流转、Base 上 **64K+ 链上 attestation**。
采用方包括 Gitcoin、Bankless、Olympus、Index Coop、Synthetix。

**★ 最重要的一句结案陈词(官方原文):**
> The model didn't work perfectly everywhere. **Like any system, it could be gamed and had blind spots.** But for communities that had built **real trust**, it was revelatory.

→ **注意这是条件句。机制的成立前提是「已经存在真实信任」。**
→ **机制放大信任,但不生产信任。** 这是对任何贡献计酬设计的硬约束,不是励志话。

时间线(官方):2020 Yearn 内部起念 → 2021 公开发布并快速铺开 → 2022 CSV vouching/CoLinks → 2023 CoLinks 社交图 → 2024 $CO 代币 + Social Oracle + 治理移交 CoDAO → **2025 App 关闭、合约清算**。

### 2.2 SourceCred —— 死了

GitHub `sourcecred/sourcecred`:最后 push **2023-02-14**,499 stars,未归档但无人接手(2026-08-22 查 GitHub API)。

### 2.3 GitHub 活跃度对照
| repo | 最后 push | stars |
|---|---|---|
| sourcecred/sourcecred | 2023-02-14 | 499 |
| coordinape/coordinape | 2026-01-09 | 87 |

---

## 三、★ Optimism RetroPGF 3 —— 最接近本设计思路的大规模实验

**为什么最相关:RetroPGF 就是「回溯性追认已发生的贡献」,概念上等价于反事实贡献度量。**
一手源:Optimism 官方复盘 *RetroPGF 3: Learnings & Reflections*(optimism.io/blog/retropgf-3-learnings-reflections),
基于 **300+ 条众筹反馈**(badgeholder 问卷 + Gov Forum + Discord/Telegram)。**这是官方自己的诚实复盘,不是外部批评。**

### 3.1 规模(官方数字)
- 申请期 2023-09-19 → 10-23,共 **1,594 份申请**
- 1,035 份被举报审查 → **967 份被剔除**(主要因 Airdrop #3 后空投农民涌入)
- 投票期 2023-11-06 → 12-07,**145 名 badgeholder**,643 名合格申请人
- **501 个受助方**(RetroPGF 2 为 195,合格申请人数环比 +330%)

### 3.2 四个实测失效模式(逐条对应本设计的护栏)

**① 自选评谁 → 选择偏差(官方原文)**
> Badgeholders could self-select which applications to vote on. This resulted in **selection bias**, in which some badgeholders selected applications which they were **already familiar with, and thought positively of**, while not voting on applications which they were not familiar with or thought negatively of. The self-selection method does not guarantee that each application is receiving a review from a minimum number of badgeholders, **making it less likely for an unknown applicant to meet quorum.**

→ **知名度偏差是官方承认的实测结果,不是猜测。**
→ **护栏 1(随机指派评议对象、不许自选)的实证依据。**

**② 配额门槛 → 退化成人气赛(官方用词 popularity contest)**
> Applicants were in fear of not meeting the quorum and reached out to badgeholders en masse... each badgeholder received **more than 15 DMs** from applicants. This created a dynamic which was perceived **more like a popularity contest, than an exercise in objectively evaluating the past contributions**.

**③ 自报影响力 → 虚荣指标**
> Due to **self-reported impact metrics**, applications saw a **lack of verifiable impact claims and the use of vanity metrics**. Metrics were not standardized, which made comparisons among projects hard.

引用数据源多为 Etherscan / GitHub / Dune / Twitter / Google Docs 链接。
→ **护栏 2(第三方可核 > 自报)的实证依据。三轮翻车都指向同一个词:self-reported。**

**④ ★ 专家 = 利益相关方(结构性、无解,只能管理)**
> A dilemma which became apparent... is that **badgeholders who are experts within a particular field usually also work in this field and are associated with one or multiple applications.** If we expect the number of badgeholders to increase... we should expect more badgeholders to work on projects that are part of RetroPGF. To ensure an unbiased process, **more research into collusion and bribery resistance is crucial.**

同时记录了实际滥用:允许 badgeholder 把自己项目放进自己的 List(建议披露利益冲突),
> A handful of cases could be observed where this **ruleset was abused to promote one's own application.**

→ **一个花了数千万 OP、做到第三轮的项目,公开承认抗合谋/抗贿选没解决。**
→ 设计含义:**不要指望「回避利益冲突」,要设计成即使人人相关也不塌。**

### 3.3 ★★ 结果层面两个反直觉数字(最容易被忽略的教训)

**① 低方差 = 失败信号,不是公平信号**
> **Low variance**: The results of RetroPGF 3 **do not reflect outsized impact well**. The difference in rewards between a top 1% recipient vs a median recipient was **about 6X** (300K vs 45K).

→ 若最终分配区分度很小,说明机制**没在测量贡献,在测量出席**。
→ **护栏 4(方差告警)的实证依据。**

**② 钱没流向真正产生价值的人**
> the top 20% of projects in terms of **sequencer fee revenue** contributions received **only 5%** of rewards.

另:最大受助方 Protocol Guild 拿 660K OP 分给 100+ 全职贡献者(≈6K/人),
而 112 名**个人**申请者合计拿 1.7M(≈15K/人) → **小团队与个人相对大团队获得了超额奖励**。

### 3.4 一条可直接抄的实战情报
从 RetroPGF 2 的 **mean** 换到 RetroPGF 3 的 **median**,明确动机是**抗合谋**——
> "median... a. preventing collusion (**need much more voters to impact results**)
> b. allowing badgeholders to vote based on area of expertise (projects not penalized for being on fewer ballots)" — badgeholder Michael Vandermeiden

→ **中位数比均值抗操纵**,且不惩罚「只出现在少数选票上」的项目。低成本、纯规则。

### 3.5 学术侧配套
arXiv **2505.16068**, "Evaluating Voting Design Vulnerabilities for Retroactive Funding",
Jay Yu et al., 提交 2025-05-21, cs.GT。对 Optimism 的 quadratic / mean / median 三种投票方案
做**形式化漏洞证明 + 仿真验证**,并给出实践建议。→ 做 §6 的 Python 模拟时应先读它。

---

## 四、Bayesian Truth Serum(BTS):未找到生产部署证据

**理论侧扎实:** Prelec (2004) *Science* 原论文;Prelec, Seung & McCoy, "A solution to the single-question
crowd wisdom problem", *Nature* **541**:532-535 (2017-01-26),252 引用 —— surprisingly popular 算法;
Witkowski & Parkes, "A Robust Bayesian Truth Serum for Small Populations"(AAAI)。

**落地侧:多引擎检索后,命中结果全部是学术论文、MIT NEL 项目页与方法学文献。
未找到任何企业/DAO 在生产环境用 BTS 做贡献分配或报酬决定的可靠证据。**

→ **规格含义:BTS 从「六机制之一」降级为「待验证实验模块」,不可作为支柱。**
→ 诚实边界:这是「未找到」而非「不存在」。若日后发现落地案例,回来更新本节。

---

## 五、五条教训(§3.3 方案的直接来源)

1. **Shapley 只能当判据,不能当算法** —— 连 TVA 都没真用;一旦贡献值是算出来的,人就去优化算式。
2. **可验证性 > 精巧度** —— RetroPGF 三轮翻车全部指向 self-reported。宁要粗糙但第三方可核,不要精细但自报。
3. **随机指派评议对象,不许自选** —— 官方实测选择偏差,一行规则即可挡。
4. **专家必然是利益相关方,结构性冲突无解、只能管理** —— 不要设计成依赖「回避利益冲突」。
5. **低方差是失败信号,不是公平信号** —— 区分度过小 = 在测量出席而非贡献。

**总判断:现实证据支持「反事实/回溯性追认」这个方向,但警告所有
①把它算法化 ②依赖自报数据 ③允许自选评议对象 的实现。**
**而 Coordinape 的碑文是最重的一条:机制只在已有真实信任的地方有效。**

---

## 附:仍待补的调研缺口(本轮未完成,subagent 超时)
- [ ] 传统企业:Morning Star CLOU 同伴协商定薪、Haier 人单合一小微、Valve 同伴排名、Bridgewater Dot Collector —— **均未取得一手源**
- [ ] 360 评估/stack ranking 的实证失败模式(Adobe/GE/Microsoft 取消原因、leniency bias 研究)
- [ ] Gitcoin QF 抗合谋实践(pairwise-bonding / COCM)
- [ ] 学术界 CRediT taxonomy(论文作者贡献声明)是否降低了署名争议
- [ ] Data Shapley 商业化:Vana / Ocean Protocol / Numerai 是否真按 Shapley 给数据方分钱
