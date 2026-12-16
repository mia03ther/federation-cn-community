# Bittensor 11.x 环境安装与版本说明

> 本文对齐 `bittensor` 11.x（含 Python SDK 与 `btcli` 11.x），安装步骤与新旧命令对照整理自官方 [Migration Guide](https://www.bittensor.com/docs/migration)。

## 1. 先弄清楚要装哪个包

目前有两个包都会安装 `btcli` 命令，只需安装 `bittensor`：

| 包名 | 装出来的 `btcli` | 说明 |
| :--- | :--- | :--- |
| `bittensor` | 11.x | 当前版本，单个包内同时包含 Python SDK、`btcli` 命令与钱包模块 |
| `bittensor-cli` | 9.x | 旧版独立命令行包，已被 `bittensor` 11 取代，继续升级也停留在 9.x |

很多旧教程写的是 `pip install bittensor-cli`，照着装会得到 9.x，后面的命令参数会对不上。

另外，`bittensor-wallet` 也不用单独安装，钱包功能已经合并进 `bittensor`。

## 2. 新环境安装

系统要求为 macOS 或 Linux，Python `3.10–3.14`。官方不支持原生 Windows 挖矿和验证，Windows 用户请先安装 WSL 2，在 WSL 终端里操作。

推荐使用 [uv](https://docs.astral.sh/uv/)，按用途二选一：

方式 A：全局安装命令行（仅使用 `btcli`）

```bash
uv tool install bittensor
```

方式 B：在项目虚拟环境中安装（第二周本地链实操使用这种方式）

```bash
uv venv --python 3.12
source .venv/bin/activate
uv pip install bittensor
```

如果不用 `uv`，也可以直接用标准库创建虚拟环境并配合 `pip` 安装（克隆 [bittensor-camp-kit](https://github.com/moonshotcommons/bittensor-camp-kit) 后执行）：

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 3. 检查是否装对

```bash
btcli --version
```

输出应显示 `11.x`。如果显示 `9.x`，说明环境里装的是旧包，按第 4 节清理后重装。

接着查两次主网数据，确认能连上链：

```bash
btcli -n finney query burn --netuid 64      # 64 号子网当前注册价格
btcli -n finney subnets show 64             # 子网概况：tempo、注册价格、席位
```

## 4. 已经装过旧版 9.x 怎么办

先查清楚旧版 `btcli` 来自哪个路径：

```bash
which -a btcli
```

情况 1：路径里包含 `uv/tools/bittensor-cli`（通过 `uv tool install bittensor-cli` 安装）

```bash
uv tool uninstall bittensor-cli
uv tool install bittensor
```

情况 2：在某个 Python 环境中用 `pip` 安装

顺序很关键，必须先卸载旧包再升级。两个包都声明自己提供 `btcli` 命令，顺序反了容易把新命令删掉：

```bash
pip uninstall -y bittensor-cli bittensor-wallet
pip install -U bittensor
```

如果已经先升级、后卸载导致 `btcli` 命令消失，强制重装一次即可，不会影响已有钱包数据：

```bash
pip install --force-reinstall --no-deps bittensor
```

情况 3：`requirements.txt` 里锁死了旧版本

把 `bittensor-cli`、`bittensor-wallet` 从依赖清单中删掉，并将 `bittensor` 改为 `bittensor>=11`。写着 `bittensor<11` 或 `bittensor~=10` 的项目会停留在旧版且没有明显提示。

## 5. 钱包与配置迁移

- **钱包文件不用转换**：11.x 依然读取 `~/.bittensor/wallets/`，目录结构与密钥格式不变，原有钱包可直接沿用，执行 `btcli wallet list` 确认即可。
- **配置文件更换路径**：旧版 `~/.bittensor/config.yml` 在 11.x 下会被忽略并在每次运行时发出提醒。新配置保存在 `~/.bittensor/btcli.json`，用以下命令重新设置：

  ```bash
  btcli config set network finney
  btcli config set wallet camp
  btcli config get
  ```

  配置完成后，可将旧的 `config.yml` 改名或删除。
- **环境变量改名**：`BT_SUBTENSOR_NETWORK` 改为 `BT_NETWORK`，`BT_WALLET_NAME` 改为 `BT_WALLET`；`BT_WALLET_HOTKEY` 与 `BT_WALLET_PATH` 保持不变。

## 6. 旧教程命令对照

v11 的结构很规整：所有链上查询归入 `btcli query <名称>`，所有链上交易归入 `btcli tx <名称>`，`wallet`、`subnets`、`stake`、`weights` 等常用命令组继续保留。

参数写法变化：

| 旧写法（9.x） | 新写法（11.x） |
| :--- | :--- |
| `--wallet.name camp` 或 `--wallet-name` | `-w camp` |
| `--wallet.hotkey default` | `-H default` |
| `--subtensor.network test`、`--chain` | `-n test` 或 `--network test`（也可直接填 `ws://` 地址） |
| `--no-prompt` | `-y` |
| `--json-output` | `--json` |
| `--mev-protection` | `--mev-shield` |
| 无对应项 | `--dry-run`（任意交易可先预览费用与结果，不上链提交） |

常用 11.x 命令速查：

| 常见操作 | 11.x 命令 |
| :--- | :--- |
| 查询余额 | `btcli wallet balance <地址>` |
| 子网列表与概况 | `btcli subnets list`、`btcli subnets show 64`（编号直接跟在后面，不再用 `--netuid`） |
| 查询元图 | `btcli query metagraph --netuid 64` |
| 查询注册销毁价 | `btcli query burn --netuid 64` |
| 查询新手保护期 | `btcli query immunity-period --netuid 64` |
| 查询 commit-reveal 开关 | `btcli query commit-reveal-enabled --netuid 64` |
| 注册矿工或验证者 | `btcli subnets register --netuid <编号>`（对应交易 `btcli tx burned-register`） |
| 查询 hotkey 已注册子网 | `btcli wallet registrations` |
| 发布矿工网络端点 | `btcli tx serve-axon --netuid <编号> --ip <IP> --port <端口>` |
| 提交验证者权重 | `btcli weights set --netuid <编号> --uids 0,1 --weights 0.6,0.4`（自动处理 commit-reveal） |
| 查看全部查询与交易子命令 | `btcli query --help`、`btcli tx --help` |
| 解读链上错误码 | `btcli explain <错误码>` |

旧版简写（如 `w`、`s`、`st`）与下划线写法（如 `wallet new_hotkey`）仍暂时兼容，但文档与实操统一采用上表写法。

命令行在主网和公开测试网均不支持领测试币（调用会报 `FaucetDisabled`）。第二周使用自带测试 TAO 的本地教学链完成完整流程；如需体验公开测试网注册，可通过 [TaoSwap Testnet Faucet](https://taoswap.org/testnet-faucet) 网页端领水。

## 7. SDK 11.x 编程接口变化

阅读旧版矿工或验证者代码教程时，注意以下破坏性变动：

- **`bt.Axon`、`bt.Dendrite`、`bt.Synapse` 已移除**：矿工与验证者改为普通 HTTP 通信，使用 `bt.http_auth.sign` 和 `bt.http_auth.verify` 对请求做 hotkey 签名与校验，链上仅登记矿工的 `ip:port`。详见 [Signed Requests](https://www.bittensor.com/docs/guides/signed-requests)。
- **`bt.Subtensor` 方法重构**：读数据改用分组接口，例如 `client.subnets.metagraph(netuid)`；发交易统一通过 `client.execute(bt.SetWeights(...), wallet)` 执行。
- **元图改为节点对象列表**：不再是按字段拆开的多个平行数组，而是直接访问节点属性，如 `n.uid`、`n.incentive`、`n.validator_permit`、`n.axon`。
- **权重提交直接传浮点数**：只需给出相对比例，归一化与整型转换由 SDK 自动完成，旧 `weight_utils` 已移除。开启 commit-reveal 的子网会在 reveal 周期后由链自动解密生效，无需手动 reveal。
- **交易结果按错误码判断**：检查 `result.success` 与 `result.error.code`，不要通过字符串匹配解析报错文本。

## 8. 常见问题排查

| 现象 | 原因与处理 |
| :--- | :--- |
| `btcli --version` 显示 9.x | 误装了旧包 `bittensor-cli`，按第 4 节先卸载再重装 `bittensor` |
| 每次运行都提示 legacy config | 旧 `~/.bittensor/config.yml` 尚未清理，按第 5 节用 `btcli config set` 重设后删除旧文件 |
| 报错 `No such option: --wallet.name` | 使用了 9.x 参数写法，改为 `-w` |
| 质押报 `SlippageTooHigh` | 11.x 默认开启 5% 滑点保护，先用 `--dry-run` 查看报价，确认后再视情况调整 `--rate-tolerance` |
| 发布端点报 `InvalidIpAddress` | 链上拒绝登记 `127.0.0.1` 回环地址，或代理软件 TUN 模式分配了 `198.18.x.x` 虚拟网卡地址；改用局域网 IP 或公网 IP |
| Windows 原生终端无法安装 | 官方不支持原生 Windows 运行节点，改用 WSL 2 或 Linux 云主机 |
