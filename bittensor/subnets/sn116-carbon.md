# Carbon SN116 中文解读：给物理 AI 做“证据层”

> **案例信息**：Bittensor 子网机制解读（SN116 Carbon）｜研究日期：`2026-10-13`｜参考入口：[carbonphysics.ai](https://carbonphysics.ai/)。
> **研究边界**：本文仅作子网业务场景、验证逻辑与激励机制研究，不涉及代币交易指导、投资推荐或投资收益测算。

<div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 10px; padding: 16px 20px; margin: 16px 0 24px; color: #334155; font-size: 0.92em; line-height: 1.7;">
  <div><strong>报告类型</strong>：子网解读 · <strong>版本</strong>：0.3（精修稿） · <strong>资料截止</strong>：2026-10-13</div>
  <div><strong>研究对象</strong>：Carbon（Bittensor Subnet 116） · <strong>官网</strong>：<a href="https://carbonphysics.ai/">carbonphysics.ai ↗</a></div>
</div>

<div style="border-left: 4px solid #564dff; background: #eeedff; border-radius: 0 10px 10px 0; padding: 16px 20px; margin: 20px 0 28px; color: #2e01a5; line-height: 1.7;">
  <div style="font-weight: 800; margin-bottom: 8px;">核心概要（Executive Summary）</div>
  <ul style="margin: 0; padding-left: 20px;">
    <li><strong>定位</strong>：Carbon（Bittensor 子网 116）要做物理 AI 的发现与证据基础设施，回答快速物理模型离开训练工况之后，在哪里还信得过 [4]。</li>
    <li><strong>机制</strong>：出题、交配方、核验和结算分开。矿工交可复现的训练配方，不交模型权重；验证者独立重做后，先查硬性的物理契约，再与当前最好的方案比较，报酬只给经核实的进步 [1][2][16]。</li>
    <li><strong>进展</strong>：仍在开发与测试网阶段。八道首发题目已划定，其中四项有准备记录，五项审查均未获批（0/5）。电池题跑通了重做链路，真实矿工提交还没有被接受过 [5][8][10]。</li>
    <li><strong>上线门槛</strong>：10 月 12 日开发更新写明，在做出客户愿意付钱的结果之前，不向矿工付报酬，日期未定 [16]。</li>
  </ul>
</div>

## 摘要（Abstract）

快速物理模型用低算力成本的近似代替耗时的数值仿真，但离开训练工况后可能给出违反物理的结果。工程师缺的是一份独立证据：它在哪里可靠，又会在哪里失效。本文依据 Carbon 官网、公开 GitHub 仓库和官方 X 帖子，说明 Carbon 怎样把这份证据做成可以竞争、可以独立核对的产出。做法是把出题、交配方、核验和结算拆开：矿工交可复现的配方，验证者用自己的数据和算力重做，先过物理门，再与当前最好的方案比较。已有实测是：电池考试设计研究的 2,604 个参考作业全部成功，冻结规则挡住了退步和背题式方案；EV1 研究里，获批对照规则在验证场景上的 Kendall $\tau$ 为 0.165，报告称为弱的正相关，并注明只是提示、尚未确立；记录中唯一一次真实矿工提交因未满足硬性条件被拒；八道首发题目的审查都是 0/5。官方把上线定义为能交付客户愿意付钱的结果。本文不讨论价格，也不构成任何代币的购买、质押或持有建议。

**关键词（Keywords）**：物理 AI；证据层；Bittensor；SN116；神经算子

---

## 1. 引言

### 1.1 问题提出

工程仿真要跑很久。快速物理模型（fast physics model）用低算力成本的近似代替它，同样的时间里可以多比几版设计，例如比较电池怎么充电、评估一种散热设计、改一台电机 [4]。

算得快不等于能用。模型一离开训练时见过的工况，可能给出看起来不差、实际上违反物理的结果。工程师真正需要知道的是：在要紧的条件和物理极限附近，它预测的量对不对，它会在哪里失效 [4]。Carbon 押注的就是这一步。

本文回答三个问题：Carbon 做什么，它怎么运作，它现在走到了哪一步。

### 1.2 背景

读本文只需要知道 Bittensor 子网里的三种角色。子网拥有者规定任务和评分规则；矿工提交成果；验证者检查成果并打分，打分结果决定报酬怎么分。在 Carbon 里，拥有者规定物理任务，矿工提交的是可以照着重做的建模配方，验证者照配方重做模型再打分。协议规范写明，链上达成一致，不等于那个物理结果是对的 [1][4][6]。

### 1.3 资料与方法

一手材料是 Carbon 官网的矿工页、验证者页和中文页 [1][2][3]，公开 GitHub 仓库里的说明、协议、研究报告和决策记录 [4]–[15]，以及官方 X 帖子 [16]。仓库中的 `.agent/decisions/` 目录是公开的决策记录，不是内部文件。二手材料是 TAO Daily [17]、SubnetRadar [18][19] 和 bittensor.ai 的子网页面 [20]，只在一手材料没有覆盖时使用，并单独标明。

资料截止 10 月 13 日，文中日期如无说明均为 2026 年。仓库的 README 和项目状态页最后审阅于 9 月 28 日；此后的变化只记录在各份决策和 10 月 12 日的开发更新里。正文用材料名称指代来源，主要材料按时间排列如表 1。

#### 表 1：主要材料时间线

| 日期 | 材料 | 要点 |
| --- | --- | --- |
| 9 月 24 日 | 电池考试设计研究 [11] | 2,604 个参考作业全部成功，冻结的评分规则挡住了退步和背题式方案 |
| 9 月 25 日 | EV1 研究 [12] | 验证场景上 Kendall $\tau = 0.165$，分数与工程决策只是弱相关 |
| 9 月 28 日 | 仓库状态页最后审阅 [4][5] | 开发与测试网阶段，没有具备生产资格的题目，也没有生产环境的报酬 |
| 10 月 3 日 | 八题计划 [9] | 列出八个首发题目 |
| 10 月 4 日 | 八题决策 [8] | 把八个题目定为首发组合，不等于批准上线 |
| 10 月 4 日 | 子网注册 [20] | SN116 在区块 9,210,632 注册（与八题决策同日，属巧合） |
| 10 月 7 日 | SubnetRadar 报道（二手）[18] | 称挖矿约在 4–6 周后开放 |
| 10 月 10 日 | 首发策略决策 [13] | 首发题目是公司内部演练；知识产权方向；收入回购方向 |
| 10 月 12 日 | 排行榜决策 [14] | 每日冠军赛改为与领先者两两比较；否决一项算例预算 |
| 10 月 12 日 | 10 月 12 日开发更新 [16] | 客户愿意付钱之前不付矿工报酬；每个题目带物理契约；测试网跑通付款流程 |

## 2. Carbon 是什么

### 2.1 定位

Carbon 对自己的定位是 “Discovery and evidence infrastructure for Physics AI.”，即给物理 AI 做发现和取证 [4]。人和 AI 智能体都可以来提建模方法；验证者对照一套参考物理，把候选模型重做出来再测；提交模型的人不参与官方打分 [4]。

章程把对象说得更窄：Carbon 是一个带激励的实验系统，用来发现、独立测试、总结并认证构建快速物理模型的方法 [7]。宾语是方法，不是模型文件。矿工交的是模型怎么造，验证者按这个方法自己造一遍再测（见第 3.2 节）。章程接着写明，公司的生意是围绕这些模型的发现、证据和认证 [7]。

Carbon 交付的是可靠性证据，模型只是承载证据的东西。

**场景拆解：以“动力电池快充研发”为例看懂 Carbon 的定位**

下面是一个假设，用来把定位语里的“发现”和“取证”说具体。宁德时代不是 Carbon 的客户，电芯快充也还没有对客户交付。这里的耗时来自开发阶段的电池研究，做法见第 3 节。

假设你是宁德时代的电池研发工程师，要设计一套充电策略：大约 10 分钟充到 80%，同时控制析锂，避免短路或过快衰减。

- **传统办法（慢仿真）**：用开源电化学仿真库 PyBaMM 逐个方案去算 [5][11]。在电池考试设计研究里，一个 30 圈循环算例的求解时间中位数约 71 秒 [11]。方案一多，时间和算力成本就上去了 [4]。
- **AI 办法（快速物理模型）**：用神经算子（如 FNO）充当替身，由充电条件直接预测电压、温度、析锂裕度和剩余容量，从而少跑那些参考求解 [4][22]。

这时有两个问题，对应 Carbon 说的发现（Discovery）和取证（Evidence）[4]：

1. **怎么把替身造出来（发现）。** 电芯反应非线性很强，用什么网络、怎么训练才又快又准，题目本身没有给出现成答案。Carbon 把任务放到 Bittensor 上，让矿工和 AI 智能体探索，并提交造出模型的完整配方，用来搜索更好的建模方法 [1][4][7]。搜索是这套设计的目标，不是已经找出了最优配方。
2. **能不能拿去用（取证）。** 不能只看平均误差。模型离开训练时见过的工况后，可能在极限快充处给出说不通的预测。10 月 12 日开发更新的例子是：有些分数很高的模型，预测的温度明显不合理 [16]。因此 Carbon 要求验证者按配方独立重做，先过一票否决的物理门，再用矿工看不到的考卷标出它在哪些工况下站得住、过了哪条线会失效 [1][2][4]。计划中的证据审计，就是把这个范围交给工程团队；这项服务还没有上线，见第 2.5 节。

### 2.2 快速物理模型

传统仿真慢，是因为每换一组设计参数，都要重新把物理方程数值解一遍。电池题用的参考求解器是 PyBaMM，一个 30 圈循环算例的求解时间中位数约 71 秒 [11]。冷板题的后续试跑用的是流体软件 OpenFOAM [10]。

**快速物理模型（fast physics model）是这种仿真的快速近似，也就是工程上说的代理模型** [4]。它不逐次重解方程，而是从参考求解器已经算好的数据里，学习“设计条件到物理结果”的映射 [4][11]。慢的仿真仍是标准答案；快的模型在设计筛选阶段替它多比方案，同样的时间里可以看更多设计 [4]。电池研究里，这个映射对上的是 PyBaMM 的输出，不是真实电芯，见第 5.1 节 [11]。

要让这个替身能用，README 要求每个题目先写清四件事：输入是什么，输出哪些物理量，在什么工况范围内使用，最终要帮工程师做哪个决定 [4]。以电芯快充为例，输入是不同的充电条件，输出是电压、温度、析锂裕度（plating margin，即负极离析锂还有多少余量）和剩余容量 [4]。

快速物理模型是统称，不绑定某一种算法。章程把神经算子（neural operator，用来学习这种映射的一类模型）列为它的一个子类。首个实现只搜索神经算子的训练配方 [7]，具体结构见第 3.2 节。

### 2.3 证据层

README 把证据写成三件事：哪些行为有数据支撑，模型在哪里会失效，以及推广到更多场合之前还缺什么证据 [4]。独立评估要做的，就是把这三件事标出来。

这三件事和排行榜名次不是一回事。名次至多是提名，见第 3.5 节。

### 2.4 为什么用 Bittensor

Bittensor 提供让研究者参与、并给他们激励的网络；物理任务、评分规则和“什么算进步”的证据标准，仍由 Carbon 规定 [4]。

押注的是：独立研究者和 AI 智能体能找到的有用方法，比 Carbon 只靠一支内部团队要多 [4]。README 同时承认，这只是待检验的假设，要和其他可信做法比成本、速度和质量 [4]。章程的分工是：“Carbon can widen what participants are allowed to discover without changing who controls the grade.” [7] 网络扩大可搜索的方法，判卷的人不因此更换。这种安排的代价见第 5.3 节。

### 2.5 计划中的产品

以下三项都还没有上线。

1. **Evidence Audit（证据审计）**：工程团队带来已有的快速模型和打算的用途，Carbon 为这次独立评估划定范围 [4]。
2. **Sponsored Discovery（赞助研发）**：客户带来一个已经确定的问题并支付约定的研究费用，Carbon 组织研究和独立评估。结果可能是有用的候选模型、更窄的可用范围，也可能是“现有方法不够用”的结论 [4]。
3. **Carbon Model Package（模型包）**：10 月 12 日开始设计。按当日开发更新，它要交付四样东西：模型、物理契约（模型必须遵守哪些规律）、实测质量成绩单，以及一张标出可信范围的图 [16]。

### 2.6 收入与 Alpha

章程原句是 “Carbon intends to use a share of company revenue to support Alpha” [7]，即打算拿公司收入的一部分支持 Alpha，用来维持矿工队伍。这是意向，金额未知，也不构成持币者的任何权益 [7]。首发策略决策把当前方向写为回购并销毁，即用收入把 Alpha 买回再销毁；份额、时间和具体做法都没有定 [13]。

## 3. 运作机制

Carbon 的核心设计，是把出题、交配方、核验和结算交给不同的人，任何一方都不能给自己打分 [1][2][6]：

- 矿工提出可以重做的建模方案，只能在公开练习集上试验，看不到正式考题。
- 验证者照方案重做模型，执行事先登记的考试，并留下可以复查的记录。他们不决定什么叫物理上正确，也不改分数线。
- 评测契约在任何人参赛之前就写好：物理上必须满足的条件、分数怎么算；要改规则，只能发布新版本。

图 1 把这七步画成一张阅读示意图。下面各小节按图中顺序展开，并用电芯快充与老化这道题做例子。选它是因为它是目前证据最完整的一道题；文中引用的数据来自 9 月 24 日的电池考试设计研究，属于开发阶段的证据，不是已经上线的正式考试 [5][11]。

![Carbon SN116 七步工作流程](../assets/sn116-carbon-pipeline.jpg)

**图 1**：七步流程的阅读示意图，顺序与本节正文一致。图中的曲线和柱状图是示意，不是电池考试设计研究的实测。第 2 步列出的 LSTM、Transformer、PINN 等不是当前首发实现，当前只搜索神经算子的训练配方，见第 3.2 节。第 5 步方框里的五条约束，以及第 7 步的「按提升幅度结算」，都不是已经登记的规则；物理条件和报酬以第 3.3 节、第 3.5 节为准。

### 3.1 题目与考题（第 1–2 步）

电池题要求模型预测四个量：电压、温度、析锂裕度和选定循环下的剩余容量。析锂裕度（plating margin）指负极离析锂还有多少余量。快充时余量不足，电池容易短路或迅速衰减。标准答案不来自矿工，而来自锁定版本的开源电池仿真库 PyBaMM 26.8，采用 OKane2022 参数，模拟 30 圈循环 [5][11]。

在电池考试设计研究里，公开训练集有 400 例，公开练习集有 200 例，一个参考算例的求解时间中位数约 71 秒 [11]。矿工可以在练习集上反复比较方法，但决定排名的正式分数，全部来自矿工看不到的受保护考题 [1][11]。

参赛者知道要考哪些能力，但不知道具体抽到哪些算例 [2]。考题本身也要先经过检验：算例生成器要按声明的范围抽样，参考方法要给出正确答案和误差范围。验证者页的说法是：“A deterministic generator can still be scientifically wrong if it samples the wrong population or labels cases inaccurately, which is why Carbon qualifies the exam before the exam qualifies anyone.” [2] 生成器就算每次结果一样，抽错了总体或标错了标签，在科学上仍然是错的，所以要先检验考卷，再拿考卷检验参赛者。

### 3.2 交配方，不交权重（第 3 步）

矿工页写道：“You don't submit trained weights. You submit a reproducible design: the training strategy, its configuration and everything an independent evaluator needs to rebuild it from scratch.” [1] 不交训好的权重，交一份别人能从头重做的设计：训练策略、配置，以及独立重做所需的全部信息。

一份配方要写清网络结构、训练流程、超参数、数据处理、随机种子和算力预算，并且别人照着做时，效果依然成立 [1]。Carbon 不收训好的权重，因为那种文件是否可靠，只有提交者自己清楚，无法独立核对 [1]。

首发阶段的模型类型是神经算子。它学的不是某个工况下的一个数，而是“给定条件，直接给出解”的映射。当前开发路径上有两种代表结构：Li 等在 ICLR 2021 提出的 Fourier Neural Operator（FNO）[22]，以及 Lu 等在 *Nature Machine Intelligence* 2021 提出的 DeepONet [23]。以后会支持更多建模方法，但判卷的人不变 [1]。

配方归谁，目前只有方向，还没有正式许可文本。按首发策略决策，Carbon 拥有它用自己的数据、种子和算力训练出的模型；矿工对提交的配方授予永久、不可撤销、全球、非独占的许可，自己仍可继续使用这套方法；链上只记录配方的哈希值，配方本身不公开。决策同时写明，许可的具体形式要经过法律审阅，而且条款不能把优秀矿工吓走 [13]。

### 3.3 物理门（第 4–5 步）

验证者照配方重做出模型后，第一件事不是打分。矿工页写道：“Physics first. Accuracy second. Nothing is ranked until it's admissible.” [1] 先查物理，再谈精度；没通过准入，就不进入排名。

官方把这一关叫物理门（physics gate）。它不是分数线，而是每道题自己规定的几条必须满足的物理条件，例如该守恒的量是否守恒、边界条件是否正确、连续计算一段时间后结果会不会发散。只要有一条不满足，平均误差再小也不进入排名 [1][2]。

10 月 12 日开发更新把这些条件写成每道题一份物理契约（physics contract）：模型必须遵守哪些规律，用它要替代的那套已核验仿真器来衡量 [16]。电池题就是例子。第一轮检查发现，有些分数很高的模型，预测的温度变化明显不合理；如果只看分数，它们会拿到报酬。更新的原话只有三个词：“Not on Carbon.” [16]

### 3.4 与当前最好的方案比较（第 6 步）

通过物理条件的方案，才进入比较。比较在同一份新考卷上进行，对象是当前最好的方案（incumbent），结果只有三种：更好、不更好、无法判定 [2]。

比什么也在调整。10 月 12 日开发更新指出，工程师关心的不是平均误差，而是在物理极限附近，模型能不能帮他们选对设计。团队用密封题目检验旧规则时发现，平均误差很小的模型，恰恰在设计被选定的极限处出错。因此评分改为：在任何结果出现之前登记规则，把每个模型选出的头部设计拿去和完整仿真器对照 [16]。这次改动有实测背景，第 4.3 节的 EV1 研究会说明旧评分与工程决策的关联有多弱。

### 3.5 报酬怎么结算（第 7 步）

分数、是否超过当前最好方案、给不给报酬，是三件事。分数只给通过物理条件的方案排序；报酬只给在同一份新考卷上、经过核对、确实超过当前最好方案的那一次。一直占着第一但没有新进展，不会拿到报酬。矿工页的说法是：“Carbon pays for verified progress, not incumbency.” [1] 付钱买的是经核实的进步，不是守住第一的位置。

排第一也不等于产品合格。验证者页写道：“Rank nominates. Evidence qualifies. A competition winner is a nomination, not a qualified product.” [2] 排名只是提名，证据才决定合不合格；比赛赢家是被提名的候选，不是合格产品。协议规范把边界说得更直接：“Chain consensus does not determine physical truth.” [4][6] 链上达成一致，不决定物理上对不对。Bittensor 负责把研究者和报酬接进来；物理任务、评分规则以及什么算进步，由 Carbon 定义 [4]。

报酬的去向，目前记录的方向是直接付给赢家，其余销毁（direct winner plus burn），另设金库为可选项 [4][6]。这只说明钱怎么走，不说明主网已经在付钱；这里的报酬也只指研究报酬，与是否购买或持有代币无关。具体的判定规则仍在调整，见第 5.2 节。

## 4. 当前进展

先说结论：重做链路和物理门已经有可以复算的开发证据，但分数能不能指导工程决策、客户是否愿意为这样的模型付钱，都还没有证据。后一件事正是官方自己定下的上线门槛。

### 4.1 所处阶段

按 9 月 28 日审阅的仓库状态页，Carbon 处于开发与测试网阶段，没有具备生产资格的题目，没有生产环境的报酬网络，也没有经过客户认定的模型 [4][5]。

10 月 10 日的首发策略决策说明了接下来做什么：首发题目是公司内部演练，目的是把“客户提出需求，到最后交付可用模型”这条路完整走一遍。演练只用开放求解器和已经公开、权利清楚的数据，不依赖客户试点或客户数据。八道题都走完之后，要产出两样东西：一份说明客户接入时必须提供什么的规格，以及一个能估算新需求成本、时间和质量的报价模型。这份决策没有宣布上线，也没有宣布主网开放 [13]。

### 4.2 八个首发题目

10 月 4 日的八题决策把首发组合定为八道题，名称来自前一天的八题计划 [8][9]，见表 2。

#### 表 2：八题决策中的首发题目与准备记录

| 序号 | 英文名 | 中文 | 准备记录 | 状态 | 成功算例 | 审查 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | AI accelerator cooling design | AI 加速器散热设计 | chip-cold-plate | 提议中 | 20 | 0/5 |
| 2 | Burst-power thermal envelopes for AI chips | AI 芯片突发功率热包络 | 无 | 待建档 | — | — |
| 3 | Manufacturing-tolerant fiber-to-chip grating couplers | 耐制造误差的光纤到芯片光栅耦合器 | photonic-coupler | 提议中 | 12 | 0/5 |
| 4 | Cell-specific fast charging with degradation constraints | 带老化约束的电芯快充 | battery-fastcharge-ageing-development-v1 | 提议中 | 2,631 | 0/5 |
| 5 | Low torque-variation motors for precision robotics | 精密机器人用低转矩波动电机 | electric-motor-magnetics | 提议中 | 17 | 0/5 |
| 6 | Resonance-resistant precision automation structures | 抗共振的精密自动化结构 | 无 | 待建档 | — | — |
| 7 | Compact industrial compressor silencers | 紧凑型工业压缩机消音器 | 无 | 待建档 | — | — |
| 8 | Passive micromixer cartridges for lab automation | 实验室自动化用被动微混合器 | 无 | 待建档 | — | — |

**表注**：准备记录来自题目准备文档 [10]。“提议中”对应原文 PROPOSED_DEVELOPMENT_DESIGN，指尚在提议的开发设计，不是已批准的考试。“审查 0/5”指五项审查（数值参考、科学、安全、客户、上线）一项都没有批准。“—”表示还没有准备记录，不是审查未通过。电池一行的 2,631 是准备记录里的成功算例数，与第 4.3 节考试设计研究的 2,604 个作业不是同一次计数。冷板一行仍是早期的 20 例试跑记录。

进入这份名单不等于批准上线，只表示打算做；真正部署哪几道，仍由流程负责人决定。准备记录目前只覆盖从旧组合接过来的四项，其中电池题已跑完一整轮参考算例，冷板、电机和光子只做过小规模试跑；另外四项要等对应到正式的题目编号后才会建立记录。考题覆盖哪些工况、各项限值以及审查，都没有批准；电池的安全审查正在进行，范围只包括测试网使用的软件镜像 [8][10]。

各题之间也有承接关系。题目 1 是商业上的主打，起点是现有的冷板记录；题目 2 与它共用材料和几何表示，但单独立项。题目 3 是风险更高的一注，以光栅耦合器作为光子方向的主题目，原来的对称耦合器降为配套证据。题目 4、5 分别承接原有的电池和电机工作；题目 6、7、8 是新题目 [8][10]。README 中仍印着旧的四题表，已经过时 [4]。

### 4.3 已有实测

四项实测放在一起看，呈现的是一条从“能做”到“还不够”的线。

**第一，重做链路能跑通。** 9 月 24 日的电池考试设计研究是一次公开的开发研究，使用合成数据，没有涉及报酬、链上状态或正式考试。主运行的 2,604 个作业全部成功（2,588 个算例加 16 次细化）。事先冻结的评分规则通过了一个真实的改进，挡住了整体退步、局部退步和背题式方案，也没有让质量相当的对照方案通过；预先登记的判定标准在 200 个新的私有验证算例上全部通过。这证明的是这次研究范围内的规则有效，不证明生产资格或客户价值 [5][11]。

**第二，分数与工程决策只是弱相关。** 9 月 25 日的 EV1 研究，用 384 个锁定版本的 PyBaMM 求解（16 种快充协议 × 4 × 6 个场景）检验一个问题：分数高的模型，能不能选出更好的充电协议。384 个求解全部成功。但验证场景里没有一种协议是可行的，因此验证只能看出模型会不会误选不可行的协议。获批的对照规则在验证场景上的 Kendall $\tau$ 为 0.165；$\tau$ 越接近 1，说明分数排名与真实优劣越一致，0.165 意味着几乎对不上。报告结论写作 “$\tau$ 0.17 on verification”，定性为弱的正相关，并注明 “indicative, not established”，即只是提示，尚未确立。比较的模型数量少，重做用的是同一配方的重复，这些都限制了结论。这个结果也是 10 月 12 日把评分改去对准设计决策的背景 [12][16]。

**第三，真实矿工提交还没有被接受过。** 记录中唯一一次真实的 JAX 练习完成了独立重做，结果是 REJECTED_MANDATORY，即必须满足的条件没有满足，直接被拒；没有出现被接受的改进，也没有持续多轮的研究 [5]。

**第四，冷板只有一次后续试跑。** 一项散热决策研究在 Docker 容器里用 OpenFOAM 跑通了全部 48 个参考算例，没有重试。但这只是一个固定的合成决策问题，不改变冷板准备记录的任何批准状态。其余题目的准备程度见表 2，不能从这一次试跑外推 [10]。

### 4.4 测试网与链上

按时间看，测试网付款的状态有过变化。9 月 28 日的 README 把当时的测试网发布写成不付款的演示，项目状态页也写明矿工付款和结算尚未得到证明 [4][5]。10 月 12 日开发更新则称，测试网已经跑通从评分到链上付款的完整流程，并配有监控；在相同硬件上重做的模型结果一致 [16]。这仍是测试网，不是主网付款。

开发看板 dashboard v1 已上线，页面自述是开发展示，分数不代表任何资格 [16][21]。链上方面，SN116 于 10 月 4 日在区块 9,210,632 注册，256 个神经元位已满 [20]。

### 4.5 上线时间

外界流传过一个时间表，但已被官方说法取代。10 月 7 日，SubnetRadar 称挖矿约在 4–6 周后开放；这篇报道是 AI 根据 Discord 消息改写的二手材料，Discord 原文未能核对 [18]。10 月 10 日的另一篇二手报道仍说“数周”[19]。

10 月 12 日开发更新给出了不同的标准：上线指系统能做出客户愿意付钱的东西，在此之前不向矿工付报酬 [16]。因此，目前没有确切的上线日期。

## 5. 风险与待验证问题

第 5.1 节是价值还没有被证明。第 5.2 节和第 5.3 节决定这个证明过程是否可信：规则还在变，评判权又集中在团队手里。

### 5.1 价值未证明

README 自己写道：“Paid demand, repeatability, and delivery economics still need commercial evidence.” [4] 客户需求、可重复交付和交付成本，目前都没有商业证据。

技术上也有缺口。第 4.3 节已经说明分数与工程决策只是弱相关 [12]。更根本的一点是，电池考试设计研究的第 11 节写明：“Agreement is with the specified PyBaMM model, not with real-cell lifetime or safety.” [11] 模型对上的是指定版本的 PyBaMM 仿真，不是真实电芯的寿命或安全性。而在八个首发题目中，只有电池跑完了完整研究 [10]。

### 5.2 规则未稳定

判定规则几天内就换过一次。10 月 11 日的设计是每日冠军赛；10 月 12 日的排行榜决策把它换成与领先者两两比较的榜（proven leaderboard），新规则只适用于此后的比赛，并规定每个 coldkey（提交者的账户身份）只占一个名额 [14]。同一份决策否决了约每天 60 美元、每月约 2,000 美元的算例预算，新方案的预算还没有定 [14]。

配方保护也没有定论。接收提交的验证者能看到完整配方，而知识产权条款还在等法律审阅，这可能影响优秀矿工的参与意愿 [13][15]。

### 5.3 评判权集中

评分规则由 Carbon 团队制定。这样做换来了评测的一致性：所有人按同一份契约考试，链上投票改变不了物理上的对错 [4][6]。代价是规则的制定权集中在团队手里，矿工和持有者只能相信团队不会随意改规则；而第 5.2 节显示，规则目前仍在频繁调整。

## 6. 结论

Carbon 要做的是一份可以核对的证据：一个快速模型在哪些条件下可靠，在哪里会失效。模型本身只是这份证据的载体。

它把出题、交配方、核验和结算分开。矿工交的是别人能照着重做的配方，验证者先用物理门筛掉说不通的结果，报酬只发给在同一份新考卷上确实超过当前最好方案的那一次。

开发证据停在“链路能跑”。2,604 个参考作业可以复算，测试网也跑通过付款流程；但 $\tau = 0.165$ 只是提示性的弱相关，八道题的审查都是 0/5，客户是否愿意付钱还没有答案。官方把最后这一点写成了付报酬的前提，所以目前没有上线日期。要跟进的话，看仓库里的 `.agent/decisions/` 和实验报告，比看二手时间表可靠。

## 数据与利益冲突声明

本文引用的网页、GitHub 文件与 X 帖子均为公开来源，见参考文献。作者为独立社区研究者，与 Carbon 无雇佣或报酬关系，正在寻求 Bittensor 生态的工作机会，Carbon 在其关注范围内。作者是否持有 SN116 Alpha，撰写时未确认，本文不作陈述。

## 参考文献（References）

- **[1]** Carbon.（2026）. *Miners · Carbon*. https://carbonphysics.ai/miners/
- **[2]** Carbon.（2026）. *Validators · Carbon*. https://carbonphysics.ai/validators/
- **[3]** Carbon.（2026）. *Carbon 中文 · 物理 AI 模型研发与独立评测*. https://carbonphysics.ai/zh
- **[4]** carbonphysicsai.（2026）. *Carbon README*. GitHub. https://github.com/carbonphysicsai/Carbon
- **[5]** carbonphysicsai.（2026-09-28）. *Carbon project status*. GitHub. https://github.com/carbonphysicsai/Carbon/blob/main/docs/publications/PROJECT_STATUS.md
- **[6]** carbonphysicsai.（2026）. *Carbon protocol specification*. GitHub. https://github.com/carbonphysicsai/Carbon/blob/main/SPEC.md
- **[7]** carbonphysicsai.（2026）. *Carbon Constitution*. GitHub. https://github.com/carbonphysicsai/Carbon/blob/main/CONSTITUTION.md
- **[8]** carbonphysicsai.（2026-10-04）. *OWNER-LAUNCH-PORTFOLIO-02*. GitHub. https://github.com/carbonphysicsai/Carbon/blob/main/.agent/decisions/2026-10-04-OWNER-LAUNCH-PORTFOLIO-02.md
- **[9]** carbonphysicsai.（2026-10-03）. *Carbon Eight Challenge Foundation Plan*. GitHub. https://github.com/carbonphysicsai/Carbon/blob/main/Design_Specs/Eight_Challenge_Foundation_Plan.md
- **[10]** carbonphysicsai.（2026）. *Challenge readiness: the launch portfolio*. GitHub. https://github.com/carbonphysicsai/Carbon/blob/main/docs/development/CHALLENGE_READINESS.md
- **[11]** carbonphysicsai.（2026-09-24）. *Exam-design campaign 1: results*. GitHub. https://github.com/carbonphysicsai/Carbon/blob/main/docs/development/EXAM_DESIGN_CAMPAIGN_RESULT.md
- **[12]** carbonphysicsai.（2026-09-25）. *EV1: does Carbon's scoring select models that make better engineering decisions?*. GitHub. https://github.com/carbonphysicsai/Carbon/blob/main/docs/development/BATTERY_ENGINEERING_VALUE_EV1.md
- **[13]** carbonphysicsai.（2026-10-10）. *OWNER-LAUNCH-STRATEGY-01*. GitHub. https://github.com/carbonphysicsai/Carbon/blob/main/.agent/decisions/2026-10-10-OWNER-LAUNCH-STRATEGY-01.md
- **[14]** carbonphysicsai.（2026-10-12）. *OWNER-PROVEN-LEADERBOARD-01*. GitHub. https://github.com/carbonphysicsai/Carbon/blob/main/.agent/decisions/2026-10-12-OWNER-PROVEN-LEADERBOARD-01.md
- **[15]** carbonphysicsai.（2026）. *Miner FAQ*. GitHub. https://github.com/carbonphysicsai/Carbon/blob/main/docs/development/MINER_FAQ.md
- **[16]** Carbon（@carbonphysicsai）.（2026-10-12）. *Carbon | Development Update: October 5–12*. X. https://x.com/carbonphysicsai/status/2109720761145659441
- **[17]** Ige A.（2026-10-05）. *How Carbon (SN116) Is Building a Validation Layer for Physics AI*. The TAO Daily. https://taodaily.io/how-carbon-sn116-is-building-a-validation-layer-for-physics-ai/
- **[18]** SubnetRadar.（2026-10-07）. *Carbon subnet under new management, mining 4-6 weeks away*（二手，AI 改写自 Discord）. https://subnetradar.com/subnet-news/116/2026-10-07
- **[19]** SubnetRadar.（2026-10-10）. *Carbon SN116 Team Still Tuning Challenges*（二手）. https://subnetradar.com/subnet-news/116/2026-10-10
- **[20]** Bittensor.ai.（快照 2026-10-13）. *Carbon (SN116)*. https://bittensor.ai/subnets/116
- **[21]** Carbon.（2026）. *Carbon Leaderboard*（开发展示）. https://dashboard.carbonphysics.ai
- **[22]** Li, Z., Kovachki, N., Azizzadenesheli, K., Liu, B., Bhattacharya, K., Stuart, A., & Anandkumar, A.（2021）. *Fourier Neural Operator for Parametric Partial Differential Equations*. ICLR 2021. https://arxiv.org/abs/2010.08895
- **[23]** Lu, L., Jin, P., Pang, G., Zhang, Z., & Karniadakis, G. E.（2021）. *Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators*. *Nature Machine Intelligence*, 3, 218–229. https://arxiv.org/abs/1910.03193

## 附录 A：中文 FAQ

### A.1 Carbon / SN116 一句话是做什么的？

Carbon 是 Bittensor 子网 116。它要回答的是：一个算得很快的物理模型，在哪些条件下信得过，而不只是把模型训练出来。见第 2.1 节 [4]。

### A.2 Carbon 说的“证据”和普通排行榜有什么不同？

排行榜上的名次只是提名。Carbon 要确认三件事：哪些行为有数据支撑，模型在哪里会失效，推广之前还缺什么证据。没通过物理门的模型，平均误差再小也不排名；排第一不等于产品合格；链上达成一致也不等于物理上正确。见第 2.3 节与第 3.5 节 [1][2][4]。

### A.3 矿工交的是模型权重还是配方？

交的是可复现的配方：网络结构、训练流程、超参数、数据处理、随机种子和算力预算。不交训好的权重，因为那种文件无法由别人独立核对。见第 3.2 节 [1]。

### A.4 什么时候能开始挖矿、拿报酬？

目前没有确切日期。10 月 7 日 SubnetRadar 说过约 4–6 周，但那是二手转述，已被 10 月 12 日开发更新取代：系统能做出客户愿意付钱的结果之前，不向矿工付报酬。见第 4.5 节 [16][18]。

### A.5 首发有哪些题目？电池是第一个吗？

10 月 4 日的八题决策定了八道题，见第 4.2 节表 2。电池是其中证据最完整、唯一跑完完整研究的一道。进入名单不等于批准上线。有准备记录的四道，审查都是 0/5；另外四道还没有准备记录 [8][10]。

### A.6 挖矿需要 GPU 吗？用什么工具？

目前支持的研究环境是 CPU 开发容器，GPU 支持仍在验收。Miner Control Center 是本地浏览器界面，Miner MCP 供外部智能体做选题和研究操作；两者都不是无人值守的自动挖矿服务 [1][4]。

### A.7 验证者怎么保证不作弊、结果可复现？

评测契约在参赛前固定。验证者照配方重做、执行登记过的考试并留下记录；他们不决定什么叫物理上正确，也不改分数线。考题本身在使用前也要先经过检验。见第 3 节与第 3.1 节 [2]。

### A.8 我的配方会被别人看到吗？

链上只记录配方的哈希值，Carbon 不把配方公开给其他矿工。但接收提交的验证者能看到完整配方，否则无法重做。是否公开发表由矿工自己选择；知识产权条款还在等法律审阅，矿工 FAQ 里标为 HUMAN_INPUT，即仍待人工决定 [13][15]。

### A.9 现在参加测试网有报酬吗？

没有。这条开发路径不带来主网报酬或任何报酬资格，矿工结果里写着 reward 为 false。测试网上的赢家权重只用于测试，不是付款承诺 [15]。

---

<div style="background: #f8fafc; border-top: 1px dashed #cbd5e1; padding: 14px 0 4px; margin-top: 28px; color: #64748b; font-size: 0.86em; line-height: 1.7;">
  <div><strong>研究声明</strong>：本文仅用于行业研究。所有结论受资料范围与截止时间限制，项目仍处于开发与测试网阶段，相关信息可能随官方更新而变化。本文不构成投资建议，也不构成任何代币的购买、质押或持有建议。</div>
</div>
