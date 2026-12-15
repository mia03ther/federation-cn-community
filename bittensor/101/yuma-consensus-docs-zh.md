# Yuma 共识官方文档中文版

> **译文信息**：官方文档中文翻译｜原文档：Bittensor Docs — Yuma Consensus（同步日期：`2026-10-07`；现行概念文档见 [Learn Bittensor Yuma Consensus](https://learnbittensor.org/concepts/scoring-rewards/yuma-consensus)）。
> **提示**：协议参数可能随主网升级调整，请结合官方文档核对最新版本。

<Callout type="note">
  关于区块链底层共识，请参见 [链共识](https://www.bittensor.com/docs/concepts/chain-consensus)。
</Callout>

Bittensor 采用一种名为 **Yuma 共识（Yuma Consensus）** 的主观效用共识机制（Subjective utility consensus mechanism）。如果子网验证者（Subnet validator）对矿工价值的评估与其他验证者按质押加权后的主观评估达成一致，系统就会为其赋予评分激励。子网服务端（Subnet server，在 Bittensor 中指提供机器智能服务的节点，通常被称为矿工 Miner）则根据子网验证者共识所评定的效用份额获得系统激励。Yuma 共识聚焦于子网内部的效用验证，有别于底层区块链（Substrate 链级状态机）的区块共识；因此本文通篇所指的验证者与服务端，均特指子网验证者与子网服务端（即矿工 Miner）。

### 问题定义

> 在高通量主观效用网络中，如何自动检测并惩罚奖励操纵行为？

绝大多数效用网络提供的是客观可衡量的效用（Objectively measurable utility），例如数据存储（Filecoin、Siacoin、Storj、Arweave）、计算（Golem、TrueBit、Flux、Render、iExec RLC、Near）、无线网络（Helium）、视频流媒体（Theta、Livepeer）以及音乐流媒体（Audius）。这些网络均对其服务采用明确且可量化的指标，涵盖从存储字节数（GB）、CPU/GPU 周期到网络覆盖范围、带宽利用率和流媒体传输质量等各维度。

客观可衡量的效用让系统无需依赖复杂的共识机制，就能轻松检测并惩罚奖励操纵行为。密码学证明可验证存储声明（Filecoin、Siacoin），异常值检测能够识别并隔离不准确的评估（Ocean），多独立预言机交叉验证降低了单一不诚实预言机的影响（Chainlink），冗余计算可防止虚假结果通过验证（Golem、TrueBit），随机抽检与挑战机制确保计算结果评估的诚实性（iExec RLC），持续验证保障实际网络覆盖（Helium）。客观效用网络（Objective utility network）通常只需最基础的多数派共识即可纠正恶意验证。

而主观效用网络（Subjective utility network）（如 Steemit、Hive、LBRY、Minds、Voice 等）通常围绕社区生成与策展的内容展开。较低的内容产出量允许用户采用人工投票和打赏，或者通过统计用户与观众的互动参与度来计算奖励。
这些主观效用网络主要依赖人工机制来分配奖励并检测恶意活动。社区举报与内容审核（Steemit、Hive、Minds）、人工内容评估（LBRY、Voice）以及真实身份验证（Voice）等手段有效威慑并惩罚了奖励操纵。

社区监督（如 Steemit）必须识别恶意点踩行为，但只能通过反向投票等间接补偿机制来惩罚不良行为者。由于缺乏投票声誉机制，用户只能通过点踩恶意者的内容进行报复，而这仅能损害内容声誉，因为系统内不存在自动化的惩罚机制。同样，用户可以为自己的内容点赞，并根据自身质押份额获取名义上的奖励，使得奖励操纵行为可能完全不受制约。

以 Bittensor 为代表的高通量、按需生成的生成式内容，要求系统必须进行自动化评估与分治验证（Divide-and-conquer validation）。然而，这在自动化的价值度量以及各子网验证者负责的互斥任务子集中均引入了主观性。验证者联盟可以共谋偏向自身利益，人为抬高特定子网服务端的评分；由于固有的主观性，这种操纵极难被检测。现有的共识机制在应对此类高通量主观效用网络时无法有效遏制奖励操纵，因此必须引入更为精密的共识机制。

***

### 共识机制

即便在高通量主观效用网络中持续存在对抗攻击者，Yuma 共识依然能够保证网络的长期诚实性。它一方面将自私评分强制向下修正至多数派共识基准，并通过削减共谋集团（Cabal）的投票质押（Bonds）直接予以惩戒；另一方面，当共谋集团偏离共识评分时，系统会没收其对应的验证分红奖励，从而惩罚对诚实服务端恶意压低评分的行为。

在多数质押保持诚实的前提下，Yuma 共识具有对抗弹性。它采用基于质押权重的加权中位数（Stake-based median）评分机制，惩罚由少数质押组成的共谋集团（Cabal）所进行的自私赋权。系统会将超出至少由 $\kappa$ 多数质押所支持的最大权重之上多余权重进行截断，这不仅确保了自私赋权得到修正，还通过债券惩罚系数 $\beta$（Bonds penalty）削减了共谋验证者的投票质押。

<img src="https://www.bittensor.com/images/consensus/consensus_plots.png" width="1000" />

**由 $\kappa$ 多数质押支持的最大权重**：我们可以为每个活跃矿工绘制一张共识图，纵轴（y 轴）对应各源验证者对目标矿工分配的权重排序，横轴（x 轴）记录源验证者的累积质押量。在总活跃质押比例 $x=1-\kappa$ 处读取的权重即为基于质押权重的加权中位数，这表明至少有 $\kappa$ 比例的质押支持该权重决议。通常取 $\kappa=0.5$，即意味着需要有 50% 的质押认可某个矿工的相对效用；系统会截断超出该中位数的多余权重，以此激励子网验证者公正投票并维护共识。

**共谋集团压低诚实多数派的权重**：当处于少数质押地位（低于 $\kappa$ 多数门槛）的自私不诚实子集（共谋集团）刻意压低对诚实多数派的权重时，中位数计算机制会自动忽略这些低分。这意味着处于少数地位的共谋集团无法对诚实服务端的共识权重产生负面影响。

**共谋集团为自身抬高权重**：效用低劣的共谋服务端会收到来自多数质押的低权重，而少数共谋集团为自己所设的高自评权重则会被强行下调至该低共识水平。这意味着，少数共谋集团不仅无法通过自评高权重获益（共识权重依然处于低位），反而会因为不公投票受到惩罚而失去投票权。因此，只要多数质押保持诚实，该共识机制便能有效防御自私赋权。

***

### 博弈论框架

#### 基本设定

我们考虑一个在诚实质押方（正方，$0.5< S_H\le 1$）与共谋质押方（对抗方，$1 - S_H$）之间展开的双团队博弈模型。博弈包含 $|H|$ 名诚实参与者和 $|C|$ 名共谋参与者，其诚实质押总量为 $S_H = \sum_{i\in H}S_i$，共谋质押总量为 $1-S_H = \sum_{i\in C}S_i$。双方竞争总额固定的奖励 $E_H + E_C = 1$，其中诚实方获得的增发排放（Emission）为 $E_H$，共谋方获得的排放为 $E_C$。随后质押量更新为 $S_H'=S_H+\tau E_H$ 和 $S_C'=(1 - S_H)+\tau E_C$，其中 $\tau$ 决定排放释放计划（Emission schedule）。排放更新后，系统会对质押量进行归一化处理，使得 $\sum S'=1$。诚实方的核心目标是实现 $S_H\le E_H$（即诚实排放比例不低于其质押占比 $E_H \ge S_H$），以确保在博弈的所有状态转移中至少保留其评分权重 $S_H$；否则，若出现 $E_H\le S_H$，即使初始状态满足 $0.5\lt S_H$，诚实方的质押份额随着时间推移也将逐渐被稀释并趋近于零。

我们假设诚实质押方为自身赋予客观正确的权重 $W_H$，为共谋方赋予权重 $1 - W_H$；其中诚实权重 $W_H$ 代表诚实参与者在整个博弈过程中持续付出的成本（如生产效用所需的算力或数据支出）。然而，共谋质押方则采取一种行动策略：无需付出任何实际成本，便可任意为自身设置权重 $W_C$，并为诚实参与者设置权重 $1 - W_C$。
多个独立的较小共谋集团会相互压低对方权重，从而削弱对抗攻击的总力量；因此，我们考虑最坏情况——即存在一个联合统一的共谋集团。
具体而言，诚实参与者 $i\in H$ 对自身群体设置自身权重 $W_H = \sum_{j\in H}W_{ij}$，对共谋群体设置权重 $1-W_H = \sum_{j\in C}W_{ij}$；而共谋参与者 $i\in C$ 对自身群体设置自身权重 $W_C = \sum_{j\in C}W_{ij}$，对诚实群体设置权重 $1-W_C = \sum_{j\in H}W_{ij}$。

共谋集团的目标是通过下式最大化诚实方维持地位所需的自身权重成本 $W_H$：

$$
W_C^*=\arg\max_{W_C}E[W_H\ | \ S_H=E_H(S_H,W_H,W_C)].\tag{1}
$$

接着我们假设诚实多数派 $S_H>0.5$ 可以通过一种共识策略 $\pi$ 进行反制。该策略允许在忽略参与者身份标签的前提下（即模参与者标签，完全基于匿名权重分布本身）修改所有权重，从而优化纳什均衡（Nash equilibrium）：

$$
\min_{\pi}\max_{W_C}E[W_H\ | \ S_H=E_H(S_H,\pi(\mathbf{W}))].\tag{2}
$$

#### 共识策略

多数质押方（通过区块链底层机制）强制执行一种独立且匿名的共识策略 $\pi$。该策略通过修改权重来最小化成本 $W_H$——此前共谋集团利用客观错误且零成本的自评权重 $W_C$ 将该成本推至最高。共识的目标是通过纠正误差 $\epsilon=W_C+W_H-1>0$，输出 $\pi(\mathbf{W})\rightarrow (W'_H, W'_C)$，使得 $W'_C=1-W'_H$。需要注意的是，初始投入的生产成本 $W_H$ 仍被完全消耗，修正后的 $W'_H$ 仅用于调整后续的奖励分配；同时，机制在不获知哪些参与者诚实、哪些属于共谋集团的情况下运行（保持匿名特性）。

我们提出一种采用基于质押权重的加权中位数作为共识权重 $\overline{W_j}$ 的共识策略，从而由 $\kappa$ 比例的质押（通常为多数派，即 $\kappa\ge 0.5$）来决定分配给每个子网服务端 $j$ 的最大支持权重。
指示函数 $\left\lbrace W_{ij} \ge w \right\rbrace$ 表示：如果子网验证者 $i$ 对服务端 $j$ 支持的权重等级不低于 $w$，则将其质押量 $S_i$ 计入累加。

$$
\overline{W_j}=\arg \max_w \left( \sum_i S_i \cdot \left\lbrace W_{ij} \ge w \right\rbrace \ge \kappa \right)\tag{3}
$$

共识策略对超出共识的部分应用权重修正 $\overline{W_{ij}} = \min( W_{ij}, \overline{W_j} )$。该截断机制能够：(i) 在发生自私赋权时限制服务端激励；(ii) 通过削减自私验证者的投票质押（债券）与验证奖励对其予以惩罚。
债券惩罚系数 $\beta$（Bonds penalty）控制用于计算债券的权重在超出共识部分被削减的程度，从而决定对子网验证者奖励的惩罚力度：

$$
\widetilde{W_{ij}} = (1-\beta) \cdot W_{ij} + \beta \cdot \overline{W_{ij}}\tag{4}
$$

#### 验证者债券绑定

子网验证者 $i$ 与服务端 $j$ 之间建立债券绑定。其中，即时债券增量（Instant bond）$\Delta B_{ij}$ 是经债券惩罚截断后的加权质押进行归一化后的结果：

$$
\Delta B_{ij} = S_i \cdot \widetilde{W_{ij}} \left/ \left( \sum_k S_k \cdot \widetilde{W_{kj}} \right) \right.\tag{5}
$$

验证者可以通过发掘并绑定具有潜力的新服务端来对其效用进行投机；为了奖励这种探索发现行为，系统引入了随时间推移的指数移动平均（EMA）债券（EMA bond）。
当前时间步的即时债券 $\Delta B_{ij}$ 作为 EMA 的观测值。
通常取 $\alpha=10\%$ 的即时债券与上一期剩余 $90\%$ 的历史 EMA 债券进行加权求和，以此实现随时间渐进绑定：既奖励早期发现者的洞察力，又避免债券发生剧烈突变及其可能带来的套利与抢跑利用风险。

$$
B_{ij}^{(t)} = \alpha\cdot\Delta B_{ij} + (1-\alpha)\cdot B_{ij}^{(t-1)}\tag{6}
$$

#### 奖励分配

排放比例（Emission ratio）$\xi$ 决定了分配给验证奖励的排放份额，而 $1-\xi$ 则决定了分配给服务端激励的份额。在代码实现中，$\xi$ 并非一个可配置的超参数：系统将激励（Incentive）与分红（Dividends）分别归一化使其和为 1，随后进行联合重新归一化。因此，只要两端均非零，这一分配比例便固定为 $\xi=0.5$。

$$
E_i = \xi \cdot D_i + (1-\xi) \cdot I_i\tag{7}
$$

子网服务端激励 $I_j = R_j / \sum_k R_k$ 是对服务端排名分（Server rank）$R_j = \sum_i S_i \cdot \overline{W_{ij}}$（即共识截断加权质押之和）进行归一化后的结果。

验证奖励（Validation reward / 分红 $D_i$）$D_i = \sum_j B_{ij} \cdot I_j$ 则是子网验证者与服务端 $j$ 的 EMA 债券乘以该服务端 $j$ 激励后的累加和。

#### 数学定义

| 变量 | 公式 | 说明 |
| :--- | :--- | :--- |
| 权重（Weight） | $W_{ij}$ | 验证者 $i$ 对服务端 $j$ 设置的权重。 |
| 质押（Stake） | $S_i = S'_i / \sum_k S'_k$ | 验证者 $i$ 的相对质押份额。 |
| 服务端预排名分（Server prerank） | $P_j = \sum_i S_i \cdot W_{ij}$ | 加权质押之和。 |
| 服务端共识权重（Server consensus weight） | $\overline{W_j} = \arg \max_w \left( \sum_i S_i \cdot \left\lbrace W_{ij} \ge w \right\rbrace \ge \kappa \right)$ | $\kappa$ 质押支持的服务端 $j$ 的最大权重。 |
| 共识截断权重（Consensus-clipped weight） | $\overline{W_{ij}} = \min( W_{ij}, \overline{W_j} )$ | 验证者 $i$ 对服务端 $j$ 的共识截断权重。 |
| 服务端排名分（Server rank） | $R_j = \sum_i S_i \cdot \overline{W_{ij}}$ | 共识截断后的加权质押之和。 |
| 服务端激励（Server incentive） | $I_j = R_j / \sum_k R_k$ | 服务端 $j$ 获得的激励比例。 |
| 服务端信任度（Server trust） | $T_j = R_j / P_j$ | 共识截断后服务端剩余的相对权重比例。 |
| 验证者信任度（Validator trust） | $T_{vi} =  \sum_j \overline{W_{ij}}$ | 共识截断后验证者剩余的相对权重之和。 |
| 债券惩罚系数（Bonds penalty） | $\beta \in [0, 1]$ | 超出共识权重部分债券被削减的程度。 |
| 债券计算权重（Weight for bonds） | $\widetilde{W_{ij}} = (1-\beta) \cdot W_{ij} + \beta \cdot \overline{W_{ij}}$ | 对权重施加债券惩罚后的值。 |
| 验证者债券（Validator bond） | $\Delta B_{ij} = S_i \cdot \widetilde{W_{ij}} \left/ \left( \sum_k S_k \cdot \widetilde{W_{kj}} \right) \right.$ | 验证者 $i$ 与服务端 $j$ 的即时债券。 |
| 验证者 EMA 债券（Validator EMA bond） | $B_{ij}^{(t)} = \alpha\cdot\Delta B_{ij} + (1-\alpha)\cdot B_{ij}^{(t-1)}$ | 验证者 $i$ 与服务端 $j$ 的 EMA 债券。 |
| 验证奖励（Validator reward） | $D_i = \sum_j B_{ij} \cdot I_j$ | 验证者 $i$ 分得的激励份额（分红）。 |
| 排放比例（Emission ratio） | $\xi \in [0, 1]$ | 增发排放中奖励与激励的分配比例。 |
| 排放量（Emission） | $E_i = \xi \cdot D_i + (1-\xi) \cdot I_i$ | 节点 $i$ 获得的排放量。 |

#### Subtensor 纪元结算

Subtensor 区块链节点在每个子网的纪元周期 [`epoch`](https://github.com/RaoFoundation/subtensor/blob/main/pallets/subtensor/src/epoch/run_epoch.rs) 中计算共识与奖励，相关核心代码摘录如下。生产环境运行的是稀疏矩阵变体（[`epoch_mechanism`](https://github.com/RaoFoundation/subtensor/blob/main/pallets/subtensor/src/epoch/run_epoch.rs#L599-L1109)，由 coinbase 按机制触发调用）；下方展示的稠密矩阵摘录仅用于测试，但其数学逻辑完全一致。其中 EMA 债券相关代码行展示的是传统分支——启用了 [`Yuma3On`](https://github.com/RaoFoundation/subtensor/blob/main/pallets/subtensor/src/lib.rs#L2204) 的子网则改用流动性 Alpha（Liquid-alpha）路径（[`compute_bonds`](https://github.com/RaoFoundation/subtensor/blob/main/pallets/subtensor/src/epoch/run_epoch.rs#L1333-L1360)）来计算债券（该路径为后续 dTAO 动态子网代币与独立流动性池机制的核心前置支撑）。

```rust
let mut weights: Vec<Vec<I32F32>> = Self::get_weights(netuid_index);  // 权重（Weight）
let consensus: Vec<I32F32> = weighted_median_col(&active_stake, &weights, kappa);  // 服务端共识权重（Server consensus weight）
let mut clipped_weights: Vec<Vec<I32F32>> = weights.clone();
inplace_col_clip(&mut clipped_weights, &consensus);  // 共识截断权重（Consensus-clipped weight）
let validator_trust: Vec<I32F32> = row_sum(&clipped_weights);  // 验证者信任度（Validator trust）
let mut ranks: Vec<I32F32> = matmul(&clipped_weights, &active_stake);  // 服务端排名分（Server rank）
inplace_normalize(&mut ranks);
let incentive: Vec<I32F32> = ranks.clone();  // 服务端激励（Server incentive）
let weights_for_bonds: Vec<Vec<I32F32>> =
    interpolate(&weights, &clipped_weights, bonds_penalty);  // 债券计算权重（Weight for bonds）
let mut bonds_delta: Vec<Vec<I32F32>> = row_hadamard(&weights_for_bonds, &active_stake);  // 验证者债券（Validator bond）
inplace_col_normalize(&mut bonds_delta);
let mut ema_bonds = Self::compute_ema_bonds_normal(&bonds_delta, &bonds, netuid);  // 验证者 EMA 债券（Validator EMA bond）
inplace_col_normalize(&mut ema_bonds);
let mut dividends: Vec<I32F32> = matmul_transpose(&ema_bonds, &incentive);  // 验证奖励（Validator reward）
inplace_normalize(&mut dividends);
```

***

### 蒙特卡洛模拟

我们考虑在诚实质押方（正方，$0.5< S_H\le 1$）与共谋质押方（对抗方，$1 - S_H$）之间展开的双团队博弈。博弈包含 $|H|$ 名诚实参与者与 $|C|$ 名共谋参与者，其诚实质押总量为 $S_H = \sum_{i\in H}S_i$，共谋质押总量为 $1-S_H = \sum_{i\in C}S_i$。

#### 网络规模设定

在共识保证实验中，设定的网络规模为 $N=|H|+|C|=(|H_V|+|H_S|)+(|C_V|+|C_S|)=512$，验证者总数为 $|H_V|+|C_V|=64$。诚实方与共谋方的人数比例 $|H|/N=S_H$ 反映了诚实质押比例 $S_H$，但在极端边界条件下进行了微调，以确保每个子集都至少包含一名验证者和一名服务端。

#### 质押抽样

在蒙特卡洛模拟中，我们采用高斯分布来进行质押和权重的分配，并确保严格满足诚实/共谋的预设比例。需要注意的是，质押仅分配给验证者节点 $H_V$ 与 $C_V$，而不分配给服务端。

首先，我们为验证者（$i\in H_V\cup C_V$）抽取初始质押值 $S'_i \sim \mathcal{N}(1,\sigma_S^{2})$，通常取标准差 $\sigma_S=0.3$；随后进行截断（Clamping），以避免出现负质押：

$$
S'_i = \begin{cases}
x & \text{if } x \sim \mathcal{N}(1, \sigma_S^2), x \ge 0 \\
0 & \text{if } x \sim \mathcal{N}(1, \sigma_S^2), x < 0
\end{cases}
$$

随后，我们分别对诚实子集和共谋子集进行归一化，并乘以各自对应的质押份额，从而得出整体归一化的质押量以及每个子集正确的质押比例：

$$
S_{i\in H_V} = S_H \cdot S'_i \left/ \sum_{k\in H_V} S'_k\right.\qquad\qquad S_{i\in C_V} = (1-S_H)\cdot S'_i \left/ \sum_{k\in C_V}S'_k\right.
$$

#### 权重抽样

类似地，我们对验证者 $H_V,C_V$ 分配给服务端 $H_S,C_S$ 的权重进行随机化抽样。
具体而言，诚实参与者 $i\in H$ 对自身设置自身权重 $W_H = \sum_{j\in H}W_{ij}$，对共谋参与者设置权重 $1-W_H = \sum_{j\in C}W_{ij}$；而共谋参与者 $i\in C$ 对自身设置自身权重 $W_C = \sum_{j\in C}W_{ij}$，对诚实参与者设置权重 $1-W_C = \sum_{j\in H}W_{ij}$。

我们首先抽取初始权重 $W'_{ij} \sim \mathcal{N}(1,\sigma_W^{2})$，其标准差取值范围设定在 $0\ge\sigma_W\ge0.4$，随后进行截断以避免出现负权重：

$$
W'_{ij} = \begin{cases}
x & \text{if } x \sim \mathcal{N}(1, \sigma_S^2), x \geq 0 \\
0 & \text{if } x \sim \mathcal{N}(1, \sigma_S^2), x < 0
\end{cases}
$$

两子集间的权重设定构成了四个象限（Quadrants）：$H_V\rightarrow H_S$、$H_V\rightarrow C_S$、$C_V\rightarrow H_S$ 以及 $C_V\rightarrow C_S$。我们分别对每个权重子集进行归一化，并乘以对应象限的比例，以此保证严格满足这些权重比例：

$$
W_{i\in H_V, j\in H_S} = W_H\cdot W'_{ij} \left/ \sum_{k\in H_S}W'_{ik}\right.\qquad\qquad W_{i\in H_V, j\in C_S} = (1-W_H)\cdot W'_{ij} \left/ \sum_{k\in C_S}W'_{ik}\right.
$$

$$
W_{i\in C_V, j\in H_S} = (1-W_C)\cdot W'_{ij} \left/ \sum_{k\in H_S}W'_{ik}\right.\qquad\qquad W_{i\in C_V, j\in C_S} = W_C\cdot W'_{ij} \left/ \sum_{k\in C_S}W'_{ik}\right.
$$

#### 排放计算

在确定网络规模、验证者数量、诚实多数质押 $S_H$、诚实多数效用 $W_H$ 以及共谋少数自赋权重（自评分）$W_C$ 等仿真参数后，我们通过随机采样的质押与权重完成了网络实例化，接下来即可开展代币排放计算。

针对每个服务端（即矿工 Miner）$j$，计算其共识上限 $\overline{W_j} = \arg \max_w \left( \sum_i S_i \cdot \left\lbrace W_{ij} \ge w \right\rbrace \ge \kappa \right)$，并据此得出共识截断权重（Consensus-clipped weight）$\overline{W_{ij}} = \min( W_{ij}, \overline{W_j} )$。由此得到的调整后权重，构成了抵御奖励操纵（Reward manipulation）的第一道防线。

在计算当前纪元（Epoch 结算周期）的代币排放时，首先计算服务端排名分 $R_j = \sum_i S_i \cdot \overline{W_{ij}}$ 以及服务端激励 $I_j = R_j / \sum_k R_k$；同时计算验证者债券增量 $\Delta B_{ij} = S_i \cdot \widetilde{W_{ij}} \left/ \left( \sum_k S_k \cdot \widetilde{W_{kj}} \right) \right.$ 与验证分红（验证奖励）$D_i = \sum_j B_{ij} \cdot I_j$。

随后，将诚实节点获得的服务端激励与验证分红累加，即可得到诚实排放总量 $E_H = \xi \cdot D_{i\in H} + (1-\xi) \cdot I_{i\in H}$，其中典型的验证奖励比例设为 $\xi=0.5$。
该实验的核心目标是在单纪元内证明多数权益留存条件（诚实排放不低于质押占比 $E_H\ge S_H$，即 $S_H\le E_H$）。鉴于 EMA 债券具有跨纪元累加特性，单纪元条件成立即可推导至多纪元成立，因此在本次仿真实验中无需引入跨期 EMA 债券更新。

诚实节点的核心目标始终是实现 $S_H\le E_H$，确保在整个博弈的动态演进中其质押与评分话语权不被通胀稀释；反之，若出现 $E_H\le S_H$，即便初始诚实质押满足多数条件（$0.5\lt S_H$），诚实节点的相对质押份额随着纪元推进也将逐步归零。

***

### 共识保证

只要诚实效用 $W_H$ 足够高，Yuma 共识即便面对最严苛的对抗性攻击，也能保障诚实多数权益留存（$S_H\le E_H$）。但在大规模真实网络中，节点天然存在的方差使得划定共识保证边界的具体“诚实质押-效用”对变得十分复杂。
因此，我们针对大规模真实网络展开详尽的随机采样仿真（蒙特卡洛研究），使其承受不同程度的对抗性攻击，并在典型工况下系统性测算出全面的共识安全保证边界。
需要说明的是，本机制的核心假设是多数质押属于诚实节点，因此文中“多数”（majority）与“诚实”（honest）互换使用，“少数”（minority）与“共谋集团（cabal）”亦同。

#### 权益留存曲线

共识保证取决于质押份额、实际效用以及子网验证者的行为模式。因此，我们借助二维等高线图（2D contour plots），全景式展示各参数组合下的安全边界。
图中横轴（X 轴）代表多数自赋权重（诚实自评分），纵轴（Y 轴）代表少数自赋权重（共谋自评分），每条等高线则对应特定的多数质押份额。
多数/诚实自赋权重 $W_H$ 反映了真实的诚实效用，而少数/共谋自赋权重 $W_C$ 则是自利合谋集团自行虚报的任意分值。

<p align="center">
  <img src="https://www.bittensor.com/images/consensus/emission-60.svg" width="320" />

  <img src="https://www.bittensor.com/images/consensus/emission-70.svg" width="320" />

  <img src="https://www.bittensor.com/images/consensus/retention-lines.svg" width="320" />
</p>

为阐明图表的构建逻辑，我们首先考察固定多数/诚实质押 $S_H=0.6$ 时的等高线图。图中各条等高线的值代表诚实排放 $E_H$，我们在图中高亮标出标注点 (1) 处与诚实质押完全相等的特定等高线 $E_H=0.6$。这意味着：落在等高线 $E_H=S_H=0.6$ 上的任何权重配置均能维持诚实质押份额，而该线右侧的任何配置都会使诚实质押实现正向增长。

同理，在 $S_H=0.7$ 的特定排放等高线图中，高亮标出的等高线对应排放 $E_H=0.7$。这表明在通胀增发环境下，只要诚实效用至少达到 $W_H>0.75$，即可保住 $S_H=0.7$ 的诚实质押份额。

综合留存图（Compound plot）将各个独立等高线图（如 $S_H=0.6$ 和 $S_H=0.7$）中高亮的 $S_H=E_H$ 曲线融合在一起，展现出全景式的权益留存轮廓（Retention profile）。总体规律表明：在对抗性权重设置下，诚实质押份额越高，维持其质押占比所需的诚实效用门槛也越高。

此类权益留存图全面刻画了各种基准工况下的共识安全保证，我们亦藉此深入分析各项共识超参数对系统安全的影响。
Subtensor 集成测试通过在大规模真实网络中模拟对抗工况下的蒙特卡洛仿真，构建出权益留存轮廓图，以验证区块链真实工程实现的共识安全保证。

通过运行测试 [`map_consensus_guarantees()`](https://github.com/RaoFoundation/subtensor/blob/main/pallets/subtensor/src/tests/consensus.rs) 并配合脚本 [`map_consensus.py`](https://github.com/RaoFoundation/subtensor/blob/main/scripts/map_consensus.py) 绘图，可以完整复现上述权益留存轮廓图：

```bash
RUST_BACKTRACE=1 SKIP_WASM_BUILD=1 RUSTFLAGS="-C opt-level=3" cargo test --manifest-path=pallets/subtensor/Cargo.toml -- tests::consensus::map_consensus_guarantees <bonds_penalty> --exact --ignored --nocapture > consensus.txt

python scripts/map_consensus.py consensus.txt
```

#### 主观性方差

Yuma 共识旨在纠正主观效用网络中的奖励操纵，但主观性的强弱直接影响具体的共识安全保证。显而易见，主观性越低，节点达成的共识越强，提供的安全保证也越稳固；反之，若分配权重的方差较大，恶意操纵奖励的行为就更容易隐蔽，共识保证也将随之削弱。

<p align="center">
  <img src="https://www.bittensor.com/images/consensus/weights_stddev_0.svg" width="320" />

  <img src="https://www.bittensor.com/images/consensus/weights_stddev_20.svg" width="320" />

  <img src="https://www.bittensor.com/images/consensus/weights_stddev_40.svg" width="320" />
</p>

我们假设来自特定阵营（诚实方或共谋方）的权重服从正态分布，并以均值权重 $\mu(W)$ 为基准调整权重偏差幅度 $\sigma(W)$。
当权重标准差分别为 $\sigma=0\mu$、$0.2\mu$ 和 $0.4\mu$ 时，保住 60% 诚实质押所需的诚实效用分别达到了 60%、67% 和 73%。
这一结果印证了先前的预期：主观性方差越大，维系诚实权益所需的诚实效用门槛就越高。

比特币存在众所周知的 51% 算力攻击，而在高主观性（$0.4\mu$）环境下，Yuma 共识面临的则是“40% 质押 + 30% 效用”攻击。
这意味着：作恶者若持有 40% 质押，且能提供 30% 或更高的效用，便能在时间推移中逐步夺取多数质押控制权。
在工程实践中，观察到的标准差通常在 $0.2\mu$ 至 $0.4\mu$ 之间；因此，只要诚实效用达到约 70% 或更高，Yuma 共识即可确保 60% 的诚实质押份额得以留存。

#### 多数比例 (κ) [#majority-ratio-κ]

超参数 `Kappa` 设定了裁定共识所需的质押比例门槛，推荐的基准值为 $\kappa=0.5$。这代表必须有至少 50% 的质押权重达成共识，方能确定可分配给某一特定服务端（矿工）的最大权重上限。
下调 $\kappa$ 会削弱共识强度，使规模更小的共谋集团也能操纵奖励。具体而言，当 $\kappa=0.4$ 时，若 $S_H<0.6$（例如 $0.51$ 和 $0.55$），系统将需要更高的诚实效用方能自保。
上调 $\kappa$ 则对诚实质押提出了更严苛的要求；例如当 $\kappa=0.6$ 时，若 $S_H<0.6$，即便诚实效用达到极致的 $W_H=1$，系统也无法提供任何保护。
因此，将 $\kappa$ 设定为 0.5 通常是最具鲁棒性与合理性的配置。

<p align="center">
  <img src="https://www.bittensor.com/images/consensus/kappa_40.svg" width="320" />

  <img src="https://www.bittensor.com/images/consensus/kappa_50.svg" width="320" />

  <img src="https://www.bittensor.com/images/consensus/kappa_60.svg" width="320" />
</p>

#### 债券惩罚系数 (β) [#bonds-penalty-β]

Yuma 共识通过分别调整服务端激励 $I_j$ 与验证奖励 $D_i$ 来对抗恶意操纵，其中对验证奖励的修正幅度取决于债券惩罚系数 $\beta$。
服务端激励始终进行完全修正，而验证奖励的修正幅度则支持按需调节，以控制对脱离共识（Out-of-consensus）验证行为的惩罚烈度。
在现实环境中，低质押验证节点可能面临较低的服务优先级，从而导致局部或残缺的验证（Partial validation）；或者探索型验证者倾向于将权重倾斜至新兴的高效用矿工。
由于存在上述非对抗性善意场景，完全实施债券惩罚（$\beta=1$）未必在所有情况下都是最优解。需说明的是，链上默认设置（`BondsPenalty`）仍为全额惩罚 $\beta=1$；各子网可通过治理超参数自行调低该系数。

<p align="center">
  <img src="https://www.bittensor.com/images/consensus/bonds_penalty_0.svg" width="320" />

  <img src="https://www.bittensor.com/images/consensus/bonds_penalty_50.svg" width="320" />

  <img src="https://www.bittensor.com/images/consensus/bonds_penalty_100.svg" width="320" />
</p>

理论上，更严厉的债券惩罚能够对偏离共识的验证者施加更大力度的惩戒，从而减少流入共谋集团的增发代币。在 $\beta = 0$、$0.5$ 和 $1$ 的全景仿真中，系统维持权益所需的诚实效用分别为 78%、76% 和 73%。这确证了预期：债券惩罚力度越大，流向诚实多数的通胀份额就越多。

#### 排放比例 (ξ) [#emission-ratio-ξ]

子网服务端（矿工）需要激励以产出高效用服务，子网验证者则需要分红以维护网络安全。
预期流向验证者的排放份额越高，网络安全保证就越强，因为自利性虚假验证在经济层面上将受到更有力的抑制。

<p align="center">
  <img src="https://www.bittensor.com/images/consensus/validator_emission_0.svg" width="320" />

  <img src="https://www.bittensor.com/images/consensus/validator_emission_25.svg" width="320" />

  <img src="https://www.bittensor.com/images/consensus/validator_emission_50.svg" width="320" />
</p>

将验证分红比例分别设置为 $\xi=0$、$0.25$ 和 $0.5$ 时，保住 60% 诚实质押所需的诚实效用分别为 82%、78% 和 73%。
这意味着网络安全性会随验证奖励比例的提升而增强；不过，网络仍须维持相当比重的服务端激励份额，以确保整体生态的高效用产出。

***

### 复现共识图表（Runpod 实操指南）

本指南演示如何在极简配置的 Runpod CPU 实例上复现共识权益留存轮廓图。

#### 1. 部署 Runpod 实例

访问 [https://www.runpod.io/console/deploy](https://www.runpod.io/console/deploy) 并选择以下配置：

* **Pod 类型（Pod Type）：** CPU Pod，CPU5（5.7 GHz • DDR5 RAM • NVMe）或同等配置。
* **实例规格（Instance Configuration）：** 计算优化型 Compute-Optimized（\$0.07/小时，2 vCPU，4GB RAM）。

**重要提示：** 请编辑模板并将“临时容器磁盘（Container Disk (Temporary)）”设置为 20GB，确保构建与仿真运行有充足的磁盘空间。

在“Connect” -> “SSH over exposed TCP”下获取连接信息（包含 SSH 命令和端口号）。如有需要，亦可按需开启 Jupyter 访问端口映射（`8888:localhost:8888`）。通过 SSH 连接至实例：

```bash
ssh -L 8888:localhost:8888 root@<your_vps_ip_address> -p <your_vps_port> -i ~/.ssh/id_ed25519  # 替换占位参数
```

#### 2. 环境初始化

1. **启动 `tmux` 会话以保持后台长运行：**

   ```bash
   tmux
   ```

2. **更新系统软件包并安装前置依赖（Python、Rust 及其编译工具链）：**

   ```bash
   sudo apt-get update && sudo apt install -y build-essential clang curl git make libssl-dev llvm libudev-dev protobuf-compiler python3 python3-pip \
   && curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y \
   && source ~/.cargo/env \
   && rustup default stable \
   && rustup update \
   && rustup target add wasm32v1-none
   ```

3. **克隆 Subtensor 代码仓库并检出目标分支：**

   ```bash
   git clone https://github.com/RaoFoundation/subtensor.git 
   cd subtensor
   git checkout main

   ```

#### 3. 运行网络仿真并生成数据

Subtensor 集成测试通过在大规模真实网络中模拟对抗工况，生成权益留存轮廓图，以校验区块链底层的共识保证。编译构建约需 10 分钟，测试执行本身耗时约 15 分钟。

```bash
RUST_BACKTRACE=1 SKIP_WASM_BUILD=1 RUSTFLAGS="-C opt-level=3" cargo test --manifest-path=pallets/subtensor/Cargo.toml -- tests::consensus::map_consensus_guarantees <bonds_penalty> --exact --ignored --nocapture > consensus.txt
```

该命令执行 `map_consensus_guarantees` 测试并将输出结果保存至 `consensus.txt`。请将 `<bonds_penalty>` 替换为浮点数值，例如 `1.0`（代表 100% 债券惩罚）。

#### 4. 生成等高线图

1. **创建 Python 虚拟环境并安装所需库：**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install numpy matplotlib jupyterlab

   ```

2. **执行绘图脚本：**

   ```bash
   python3 scripts/map_consensus.py consensus.txt
   ```

   执行后将在当前目录下生成名为 `consensus_plot.svg` 的矢量图文件。

#### 5. 交互式探索与微调（可选）

可通过 JupyterLab 交互式探索并自定义修改生成的图表：

1. **在云主机上启动 JupyterLab：**
   ```bash
   jupyter-lab --allow-root --port=8888
   ```

2. **连接 Jupyter：** 在本地工作站的浏览器中打开终端输出的访问地址（如 `http://localhost:8888/tree?token=...`）。

3. **自定义绘图脚本：** 编辑 `scripts/map_consensus.py` 定制图表样式，或直接将 SVG 文件下载至本地查看。

#### 免责声明

> 本复现流程仅供参考指南之用，实际操作中可能需要根据特定云主机（VPS）环境与系统配置进行相应调整。尽管已尽力确保内容的准确性与完整性，但系统环境、软件版本或网络状况的差异均可能对复现结果产生影响。
>
> 执行 root 特权命令时请务必审慎，确保在充分理解命令影响后再行操作。作者对使用本指南所引发的任何问题不承担任何责任。若遇到问题或有改进建议，欢迎在该代码仓库提交 Issue。
