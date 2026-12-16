# btcli 与矿工常见报错排障合集

> **合规声明**：本文仅做 Bittensor 矿工 / 验证者运行排障整理，不构成任何代币交易指导、投资推荐或收益测算。注册费、排放等涉及资金的操作，请自行核对链上数据后再执行。

| 字段 | 内容 |
| :--- | :--- |
| 适用对象 | 在 Finney 主网运行子网 Miner / Validator 的新手 |
| 工具 | `btcli`（Bittensor 官方命令行；悬赏口径为 11.x，实际以 `btcli --version` 输出为准） |
| 核验日期 | `2026-12-16` |
| 贡献者 | mia03ther（MIA_Ether） |

本文合并整理自作者在 HackQuest Bittensor 中文社区发布的矿工排障 FAQ 系列（原文链接见文末），按「报错现象 → 原因 → 排查 / 解决命令」组织。命令为通用形式，不同 btcli 版本参数可能有差异，执行前请用 `btcli <命令> --help` 核对；标注「未逐条实测」的条目来自公开文档与社区经验汇总，请在自己的环境中验证后再用于生产节点。

## 先搞清两个概念：钱包与注册

- **coldkey 管钱，hotkey 干活**：冷密钥保管 TAO 资金，热密钥用于在子网注册和运行 Miner / Validator；一个 coldkey 可对应多个 hotkey，分别注册到不同子网。密钥文件默认在 `~/.bittensor/wallets/<wallet-name>/`，hotkey 在其 `hotkeys/` 子目录。铁律：冷密钥助记词永不联网、永不泄露，服务器上只放热密钥。
- **注册是按子网进行的**：注册本质是把 hotkey 公钥登记进该子网的神经元（neuron）列表并获得 UID，通常需支付以 TAO 计价的注册费（burn），费用随注册热度动态变化。注册过子网 A 不等于注册了子网 B；长期无表现的神经元会被新注册者挤掉（免疫期机制保护新注册者一段时间）。
- **只读查询零成本**：`btcli subnet list`、`btcli subnet metagraph --netuid <N>`、`btcli wallet overview` 等只读命令不需要冷密钥签名，不产生链上交易，排障时先用它们确认状态，再决定是否执行写操作。

## Q1：启动 Miner 提示 hotkey is not registered / 未注册

**现象**：日志反复出现 `hotkey is not registered on subnet <N>`，Miner 收不到 Validator 请求，在 metagraph 里查不到自己的 hotkey。

**原因**（三选一，先定位再动手）：

1. 该 hotkey 从未在该子网注册（注册按子网独立，见上）。
2. 曾注册但被顶替 / 注销（deregistered）：子网注册位有限，长期不活跃、排名靠后会被挤掉。
3. 钱包与热键不匹配：启动参数 `--wallet.name` / `--wallet.hotkey` 指向了另一把 hotkey。

**排查命令**：

```bash
# 确认 coldkey 余额与 hotkey 名称
btcli wallet overview --wallet.name <钱包名>
# 确认 hotkey 是否在该子网 metagraph 中
btcli subnet metagraph --netuid <子网号> --subtensor.network finney
```

**解决命令**（确认未注册且余额充足后）：

```bash
btcli subnet register --netuid <子网号> --wallet.name <钱包名> --wallet.hotkey <热键名> --subtensor.network finney
```

注册成功后重启 Miner，在日志中确认注册状态，并在 metagraph 中核对自己的 UID。注册费随网络拥堵波动，注册前先确认 coldkey 余额充足（见 Q2）。

## Q2：注册子网时提示余额不足 / 注册交易失败

**现象**：注册交易失败，或提示 TAO 余额不足。

**原因**：注册需支付子网注册费（随子网供需浮动），coldkey 余额不足，或费用估算已过期。

**解决**：

```bash
# 先查余额与各 hotkey 注册状态
btcli wallet overview --wallet.name <钱包名>
# 查子网注册费等参数
btcli subnet show --netuid <子网号>
```

确认当前注册费后充值 TAO 再注册；不要用过期估算反复重试。`btcli subnet show` 的确切子命令名随版本可能变化（部分版本为 `btcli subnet info --netuid <N>`），以 `btcli subnet --help` 为准（未逐条实测）。

## Q3：连不上链，提示 Failed to connect / 超时

**现象**：btcli 或节点连接 Finney 超时、失败。

**原因**：多为网络或节点端点问题，少数是本地 btcli 版本过旧。

**排查与解决**：

```bash
# 检查 btcli 版本
btcli --version
# 显式指定网络重试（在原命令后加参数）
--subtensor.network finney
```

仍失败可换公共端点或稍后重试；升级 btcli 后再试（安装包名随版本有 `bittensor` / `bittensor-cli` 两种口径，以官方文档为准，未逐条实测）：

```bash
pip install --upgrade bittensor
```

安全提醒：不要在不信任的节点 / 端点上输入助记词。

## Q4：节点同步卡住，区块高度不前进

**现象**：节点日志里的区块高度（block height）不再前进，或与链上最新高度差距越来越大，metagraph 数据陈旧，排放随之下降。

**先区分同步慢还是卡死**：

1. 记下本地日志最新区块号；
2. 在任意 Bittensor 区块浏览器查链上最新区块号；
3. 本地高度缓慢增加、落后几百块 = 同步慢；几十分钟完全不动 = 卡死。处理方法不同。

**常见原因与修复**：

| 原因 | 现象 | 排查 | 修复 |
| :--- | :--- | :--- | :--- |
| 网络 / peer 连接问题 | 日志频繁连接超时、peer 断开 | 检查公网连通性与防火墙端口；`curl` 测试公共 RPC 端点可达性 | 重启节点进程重新发现 peer；长期 peer 过少则检查端口映射 / 更换网络出口 |
| 磁盘空间不足 | 写盘失败、数据库报错 | `df -h` 看使用率；全节点数据持续增长，剩余低于 20GB 很危险 | 清理旧日志与缓存、扩容；不要直接删链数据库文件，删错会导致重新同步 |
| 数据库损坏 / 版本不匹配 | 启动即报错退出，或同步到固定高度停止 | 看日志是否有数据库校验失败、版本不兼容；确认客户端版本与网络版本匹配 | 先备份钱包文件，再按官方指引清理重建数据库；升级客户端 |
| 系统时间偏差 | 能连 peer 但区块验证一直失败 | `date` 对比标准时间，偏差超几秒就可能出问题 | 启用 NTP 时间同步，重启节点 |

**排查清单（按顺序）**：对比本地 / 链上高度 → 查磁盘与内存 → 查网络与端口 → 校准系统时间 → 看日志关键词（`error`、`timeout`、`database`、`version`）→ 重启节点观察 10 分钟是否恢复追赶 → 仍无效则备份钱包后重建数据库并升级客户端。

**预防**：给节点留足磁盘余量并设用量告警；定期更新客户端、关注主网 / 子网升级公告；任何删库操作前先确认钱包备份可用；可用定时任务每小时记录区块高度，落后超阈值告警。

## Q5：Validator 权重设置失败 / 权重为 0

**现象**：`set_weights` 失败，或权重提交后 Miner 权重仍为 0。

**原因**：权重向量长度与子网 UID 数量不匹配；Validator 质押不足；评估 / 提交间隔过短。

**解决**：核对 netuid 与 UID 列表长度；确认 Validator 已注册且质押达标；按子网文档的 tempo 间隔提交权重，不要高频重复提交。具体参数以各子网官方文档为准（未逐条实测）。

## Q6：Miner 在跑，但收益 / 排放长期为零

**现象**：Miner 运行正常，但长期无排放、激励为 0。

**原因**：Validator 给你的权重为零——常见于模型输出未通过验证、响应超时、输出格式不符子网要求；或子网本身排放权重很低。

**排查**：

```bash
# 看自己在 metagraph 中的 UID、Stake、Trust、Incentive、Emission
btcli subnet metagraph --netuid <子网号>
```

同时看 Miner 日志是否有超时、报错或被 Validator 拒绝的记录；对照子网文档确认输出格式、超时与质量要求；确认跑的是子网最新版本代码、端口配置正确。

**解决**：先修超时与格式问题，更新到子网最新版本后重启；若多日仍为零，考虑换竞争较小、文档更完善的子网，或先在测试网验证全流程。

## Q7：btcli 命令卡住不动 / 输出看不懂

- **命令卡住**：多半是网络问题，检查代理或稍后重试；btcli 会连接节点同步数据。
- **数字看不懂**：先看表头，再对照官方文档的 metagraph 字段解释；重点盯 `Stake`（质押）、`Trust`（信任分数）、`Emission`（排放）、`Incentive` / `Dividend`（矿工激励 / 验证者分红）几列。
- **版本报错**：btcli 迭代快，遇到奇怪报错先升级到最新版再复现。

## 通用安全建议

- 改配置前备份钱包文件（`~/.bittensor/wallets`），只用官方 btcli 与子网仓库。
- 任何要求提供助记词、私钥或 coldkey 密码的「客服」都是诈骗。
- 注册后定期检查 metagraph 中的 UID、stake 与 incentive；多个子网分别注册，不要混淆 hotkey。

## 来源与参考

作者原文（HackQuest Bittensor 中文社区，2026-12-01 ~ 2026-12-06）：

- 矿工排障 FAQ：未注册、连不上链与收益为零：https://www.hackquest.io/zh-cn/forum/c721a398-2f04-4d34-88ca-1f7e56ff9977
- 节点同步卡住：区块高度不前进的排查与修复：https://www.hackquest.io/zh-cn/forum/29018f8f-a77e-47e4-a46d-2c0cd070049a
- 子网 27 矿工启动报错 “hotkey is not registered” 的定位与修复：https://www.hackquest.io/zh-cn/forum/64de80cb-36ab-4542-a2a1-36b1939f1e6f
- 矿工 / 验证者常见报错速查：注册、同步与权重问题：https://www.hackquest.io/zh-cn/forum/f89e14b4-1a0f-4e61-a3d1-a296ea69b4a5
- 用 btcli 查询 Metagraph：https://www.hackquest.io/zh-cn/forum/ebdca71b-cc54-4aa7-8b6a-3ac3d305eb46
- btcli 基础教程：钱包与注册的原理：https://www.hackquest.io/zh-cn/forum/5ae8ccda-0e3f-4110-b81a-de994f1276b5

官方参考：

- Bittensor 官方文档：https://www.bittensor.com/docs
- Bittensor 源码仓库：https://github.com/opentensor/bittensor
- Taostats 子网数据：https://taostats.io/subnets

核验日期：2026-12-16。未逐条实测的条目已在正文标注，欢迎在 PR / Issue 中补充实测结果与版本差异。
