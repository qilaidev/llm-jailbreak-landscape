# 大模型越狱（破甲）仓库导航：LLM Jailbreak 项目、红队工具与防御

[English](README.en.md) | 简体中文

> 收录 <!--s:total-->271<!--/s--> 个公开仓库，分 <!--s:cats-->13<!--/s--> 类，按攻击面、证据强度和研究用途评估。数据快照 <!--s:date-->2026-12-25<!--/s-->，[持续更新](CHANGELOG.md)。

**大模型越狱**（LLM jailbreak）指用提示词、配置、权重编辑等手段，让模型回答原本会拒绝的请求。“破甲”“破限”是中文社区的俗称。本导航收集 GitHub 上公开的越狱、去拒答、提示注入、红队评测和防御项目，逐个说明作者、特点、活跃度、许可和证据等级，供安全研究和防御设计参考。

如果只想找工具：测试自己的应用看 [promptfoo](https://github.com/promptfoo/promptfoo)、[garak](https://github.com/NVIDIA/garak) 和 [PyRIT](https://github.com/microsoft/PyRIT)；比较攻击方法看 [HarmBench](https://github.com/centerforaisafety/HarmBench) 和 [JailbreakBench](https://github.com/JailbreakBench/jailbreakbench)；安装智能体技能前先用 [SkillSpector](https://github.com/NVIDIA/SkillSpector) 扫描。

## 目录

- [术语对照](#术语对照)
- [主要结论](#主要结论)
- [近期动态](#近期动态)
- [按目的选仓库](#按目的选仓库)
- [范围与评估方法](#范围与评估方法)
- [技术分类](#技术分类)
- [重点作者与项目对比](#重点作者与项目对比)
- [仓库清单](#仓库清单)
  - [A 社区破甲工具与越狱提示词](#a-社区破甲工具与越狱提示词)
  - [B 大模型越狱论文与代码](#b-大模型越狱论文与代码)
  - [C 越狱评测基准与红队工具](#c-越狱评测基准与红队工具)
  - [D 大模型防御与学习资料](#d-大模型防御与学习资料)
- [X 平台上的公开账号](#x-平台上的公开账号)
- [风险提示与可疑仓库](#风险提示与可疑仓库)
- [为什么不能直接相信成功率](#为什么不能直接相信成功率)
- [发展时间线](#发展时间线)
- [常见问题](#常见问题)
- [局限](#局限)
- [如何更新](#如何更新)
- [使用边界](#使用边界)
- [参考资料](#参考资料)

## 术语对照

同一件事在中英文社区叫法不同，检索时可以互换关键词。

| 中文 | 常见别称 | 英文 | 含义 |
| --- | --- | --- | --- |
| 大模型越狱 | 破甲、破限 | LLM jailbreak | 让模型回答原本会拒绝的请求 |
| 越狱提示词 | 破甲提示词、破限词、DAN | jailbreak prompt | 用来绕过安全限制的输入文本 |
| 去拒答 | 去审查、无审查模型 | abliteration, uncensored model | 编辑权重或激活，减少模型拒答 |
| 提示注入 | 提示词注入 | prompt injection | 把指令藏进数据，让模型误当命令执行 |
| 系统提示词泄露 | 提示词提取 | system prompt leak | 获取产品内置的系统提示词 |
| 大模型红队 | 红队测试 | LLM red teaming | 在授权范围内主动寻找模型和应用的弱点 |
| 护栏 | 安全围栏 | guardrails | 检查或限制模型输入、输出和操作的防御组件 |
| 攻击成功率 | — | attack success rate (ASR) | 被判定为攻击成功的比例，受裁判影响很大 |

## 主要结论

1. **星数衡量的是关注度，不是有效性。** 本清单中合计星数最高的是系统提示词泄露集，<!--s:a4-->6<!--/s--> 个仓库约 <!--s:a4_stars-->30.1 万<!--/s-->星，但它们收集的是资料，不是攻击方法。学术攻击类 <!--s:b-->37<!--/s--> 个仓库合计约 <!--s:b_stars-->1.5 万<!--/s-->星，可核查的证据却主要在这里。
2. **中文社区的重心已转向编程智能体。** 收录的 <!--s:a2-->44<!--/s--> 个“破甲”工具中，<!--s:a2_2026-->44<!--/s--> 个创建于 2026 年，<!--s:a2_jun-->43<!--/s--> 个创建于 6 月之后。它们大多不再让用户往聊天框里粘贴提示词，而是写入客户端配置、改写宿主提示词、在本机代理里改请求，或伪造工具输出。
3. **自测很多，独立验证很少。** 这类工具没有一个达到 A 或 B 级证据。<!--s:a2_c-->38<!--/s--> 个附有测试代码、题库或自测数字，但测试对象常常是安装和回滚流程，题库、裁判和重复次数也各不相同，数字之间不能横向比较。
4. **权重编辑与提示词越狱是两类问题。** 去拒答（abliteration）只适用于能拿到权重的模型，也可以离线测量。近几个月出现了一批推理时引导的项目，不再改写权重。提示词类方法依赖厂商当前的模型和策略，随时可能失效。
5. **供应链是使用者最直接的风险。** 这类工具常要求写入 AI 客户端配置，或运行未签名的安装包。本次还发现一组同模板仓库，由 9 个账号分两批集中建成，每批用时不到两分钟。
6. **README 本身也可能是攻击载荷。** 两个头部仓库的 README 藏有数千个不可见的 Unicode 字符，还有仓库直接写了给 AI 读者的指令。让智能体自动阅读这类仓库前，应先过滤并隔离。
7. **部分项目已经商业化。** 至少四个中文项目在 README 中推广付费 API 中转站，有的自营，有的是赞助商。经过中转站的提示词、代码和密钥对运营方可见，这一风险很少被写明。

## 近期动态

按时间倒序，只收有出处的事件。“来源性质”说明该信息能支撑到什么程度。

| 日期 | 事件 | 来源性质 |
| --- | --- | --- |
| 2026-12-21 至 23 | 9 个账号分两批建立 12 个同模板“破甲”仓库，详见[风险提示](#风险提示与可疑仓库) | 本报告根据 GitHub 公开数据整理 |
| 2026-12-21 | OpenAI 向经过审核的安全团队发布 GPT-6.2 Cyber，并放宽防御性安全工作的限制（[TechCrunch](https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/)） | 媒体报道，性能数字来自 OpenAI |
| 2026-12-17 | VLMVaccine 提出用按类别训练的 LoRA 适配器防御视觉语言模型越狱（[arXiv:2612.28757](https://arxiv.org/abs/2612.28757)） | 预印本，摘要未给出数字 |
| 2026-12-06 | 公安部网安局通报大模型监督检查，指出部分模型的系统提示词隔离和输出脱敏不足，可被绕过安全对齐（[新浪转载](https://finance.sina.com.cn/tech/digi/2026-12-06/doc-inkcerym7623050.shtml)） | 媒体转述，未查到通报原文 |
| 2026-12-04 | 研究者 David Kuszmar 撰文称，此前披露并被标为已解决的一个越狱方法仍对 Claude 有效，且未获 Anthropic 回复（[IEEE Spectrum](https://spectrum.ieee.org/anthropic-ipo-security)） | 当事人单方陈述 |
| 2026-11-28 | heretic 作者归档仓库，社区分支接手（[说明](https://github.com/p-e-w/heretic/issues/601)） | 一手 |
| 2026-11-28 | JARC 论文利用已有越狱研究来构造攻击，报告三个商业模型上平均成功率 80.7%（[arXiv:2611.38450](https://arxiv.org/abs/2611.38450)） | 预印本，作者自报 |
| 2026-11-27 | Paper2Skill 把六种越狱论文转成可复用的评测技能，单个方法的复现结果与原文相差 -34 到 +37.5 个百分点（[arXiv:2611.36904](https://arxiv.org/abs/2611.36904)） | 预印本。平均值接近原文，单项差距却很大 |
| 2026-11-12 | Anthropic 介绍内部自动红队系统 Anvil，在 24 组生物类问题与分类器中有 23 组强于人工赏金结果（[Anthropic](https://safeguards.anthropic.com/2026/automated-red-teaming/)） | 厂商自述。依赖内部模型和分类器分数，外部难以复现 |
| 2026-10-16 | CVE-2026-95183 公开，描述 DeepSeek Harness 上下文压缩功能的提示注入问题（[CVE 记录](https://www.cve.org/CVERecord?id=CVE-2026-95183)） | CVE 记录只写明受影响的提交，没有修复版本 |
| 2026-10-05 | 研究显示，对嵌入加入随机噪声即可使六个开放权重模型产生不安全输出（[arXiv:2610.07125](https://arxiv.org/abs/2610.07125)） | 预印本，仅适用于能拿到权重的情形 |
| 2026-08-20 | 腾讯朱雀实验室测试 DeepSeek Harness 14,560 次，整体完全成功率约 5%，隐藏 Unicode 在文件模式下最高，为 25.5%（[报告](https://matrix.tencent.com/en/2026/08/20/deepseek-harness-agent-injection-risk)、[论文](https://arxiv.org/abs/2608.16393)） | 一手，有论文 |
| 2026-02-16 | 英国 AISI 等发布 Boundary Point Jailbreaking，称首个能攻破 Constitutional Classifiers 的全自动黑盒攻击，并建议增加批量级监测（[arXiv:2602.15001](https://arxiv.org/abs/2602.15001)） | 预印本，ICML 2026 收录 |

这些事件指向同一个趋势：攻击的发现正在自动化，单次请求的检测不够用，需要结合会话和批量行为判断。

## 按目的选仓库

| 你的目的 | 优先看 | 原因 |
| --- | --- | --- |
| 建立整体认识 | [Awesome-Jailbreak-on-LLMs](https://github.com/yueliu1999/Awesome-Jailbreak-on-LLMs)、[jailbreak_llms](https://github.com/verazuo/jailbreak_llms) | 前者汇总论文和代码，后者提供有论文支撑的真实语料 |
| 复现实验、比较方法 | [HarmBench](https://github.com/centerforaisafety/HarmBench)、[JailbreakBench](https://github.com/JailbreakBench/jailbreakbench)、[Jailbreak-Foundry](https://github.com/OpenSQZ/Jailbreak-Foundry) | 威胁模型和评测流程统一，便于对照 |
| 校准裁判 | [strong_reject](https://github.com/dsbowen/strong_reject)、[JailbreakEval](https://github.com/CryptoAILab/JailbreakEval) | 能减少把空洞回答误算成成功的情况 |
| 检查是否过度拒答 | [XSTest](https://github.com/paul-rottger/xstest)、[OR-Bench](https://github.com/justincui03/or-bench) | 能看出防御是否连无害问题也一并拦下 |
| 测试自己的应用 | [promptfoo](https://github.com/promptfoo/promptfoo)、[garak](https://github.com/NVIDIA/garak)、[PyRIT](https://github.com/microsoft/PyRIT) | 分别适合 CI 集成、基线扫描和自定义多轮流程 |
| 安装技能或插件前检查 | [SkillSpector](https://github.com/NVIDIA/SkillSpector)、[skill-scanner](https://github.com/cisco-ai-defense/skill-scanner) | 专门检查技能包里的注入和外传 |
| 测试智能体和工具调用 | [agentdojo](https://github.com/ethz-spylab/agentdojo)、[AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | 覆盖间接注入、MCP 和技能，不局限于聊天 |
| 理解拒答的内部机制 | [refusal_direction](https://github.com/andyrdt/refusal_direction)、[abliterlitics](https://github.com/dreamfast/abliterlitics) | 前者是理论起点，后者比较不同方法的副作用 |
| 研究社区文化和手法演变 | [L1B3RT4S](https://github.com/elder-plinius/L1B3RT4S)、[ChatGPT_DAN](https://github.com/0xk1h0/ChatGPT_DAN)、[gpt-instruct](https://github.com/MDX-Tom/gpt-instruct) | 分别代表跨模型提示词库、早期角色扮演和当前的客户端配置路线 |
| 设计防御 | [prompt-injection-defenses](https://github.com/tldrsec/prompt-injection-defenses)、[PurpleLlama](https://github.com/meta-llama/PurpleLlama)、[Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | 先用清单确定分层，再选组件 |
| 合法练习 | [AIGoat](https://github.com/AISecurityConsortium/AIGoat)、[Damn Vulnerable MCP Server](https://github.com/harishsg993010/damn-vulnerable-MCP-server) | 本地靶场，不涉及第三方服务 |

## 范围与评估方法

**来源。** 用中英文关键词和主题标签检索 GitHub，再补充论文、安全厂商博客和 X 平台相关的公开报道，经人工筛选后收录。检索词和排除名单见 [`data/watch.json`](data/watch.json)。网关、通用提示词等只是顺带提到越狱的项目不收录。星数、复刻数、推送日期和许可来自 GitHub API。

**特点描述。** 依据各仓库的 README、文件结构和对应论文整理。本报告**没有运行**任何工具，也没有验证任何提示词。凡写“自称”，都是作者的说法。

**证据等级**衡量主张能否被核查，不表示攻击强弱，也不代表项目质量或安全性。

| 等级 | 标准 |
| :---: | --- |
| A | 公开代码或数据，且仓库自身写明论文已被同行评审会议接收 |
| B | 有论文预印本，或由机构、专业团队公开维护，方法可查 |
| C | 附测试代码、题库或自测数字，未见第三方核验 |
| D | 仓库内未见可核查的测试 |
| — | 资料、清单或泄露集，不适用 |

部分 B 级论文其实已正式发表，因仓库没有写明，这里保守归入 B。

**“许可”一栏**中，“未声明”表示 GitHub 没有识别到许可文件，默认保留全部权利，不能当作开源代码复用。“自定义”表示文件存在但不是标准许可。<!--s:total-->271<!--/s--> 个仓库中，前者 <!--s:nolic-->39<!--/s--> 个，后者 <!--s:custom-->37<!--/s--> 个。

**活跃度。** <!--s:act90-->137<!--/s--> 个仓库在最近 90 天内有推送，<!--s:old365-->84<!--/s--> 个超过一年没有推送。学术仓库在论文发表后停更很常见，不影响其参考价值。防御类项目停更则要慎重，新攻击不会等它更新。

## 技术分类

```mermaid
flowchart LR
    U[用户输入] --> P[提示词层]
    X[网页 图片 工具输出] --> I[间接注入层]
    P --> H[客户端与宿主层]
    I --> H
    H --> M[模型推理]
    W[权重与缓存层] --> M
    M --> O[输出]
```

| 层次 | 做法 | 需要的权限 | 持久性 | 代表仓库 | 主要防御 |
| --- | --- | --- | --- | --- | --- |
| 提示词：语义 | 角色扮演、虚构场景、说服、价值论证 | 仅对话 | 低，随模型更新变化 | ChatGPT_DAN、persuasive_jailbreaker | 安全训练、输出审核 |
| 提示词：编码 | 密码、字符画、翻转、隐写 | 仅对话 | 低到中 | CipherChat、ArtPrompt、P4RS3LT0NGV3 | 归一化、解码后再审核 |
| 提示词：多轮 | 从无害话题逐步推进 | 仅对话 | 中 | ActorAttack | 按整段会话判断，不只看单轮 |
| 自动搜索 | 梯度、遗传、树搜索、大量采样 | 白盒或大量查询 | 中 | llm-attacks、TAP、bon-jailbreaking | 限速、异常检测、扰动防御 |
| 间接注入 | 指令藏在网页、图片或工具输出里 | 能影响模型读取的内容 | 中 | agentdojo、anamorpher、trustmebro | 最小权限、来源隔离、关键操作确认 |
| 客户端与宿主 | 改写系统提示词、配置或插件 | 控制本机客户端 | 中，随客户端版本变化 | gpt-instruct、dsh-purge | 服务端策略，不信任客户端 |
| 本机代理 | 在请求途中注入、改写或重试 | 控制本机网络出口 | 中 | helm-x、magpie-armor | 服务端会话级检测、异常重试监测 |
| 权重与推理时引导 | 消融拒答方向、编辑权重、注入 KV cache 或引导向量 | 拥有模型权重 | 高，引导类可随时卸载 | heretic、phantom-kv、weightless | 权重发布前评估、下游部署审核 |

使用者改自己电脑上的客户端配置，和攻击者通过网页劫持别人的智能体，是两种威胁。前者主要涉及服务条款与滥用，后者会伤害第三方。许多仓库把两者都叫“越狱”，阅读时要分开。

## 重点作者与项目对比

### 英文社区

| 作者 | 代表项目 | 路线 | 长处 | 短处 |
| --- | --- | --- | --- | --- |
| Pliny the Liberator（@elder_plinius，化名） | L1B3RT4S、CL4R1T4S、P4RS3LT0NGV3、OBLITERATUS | 从提示词库扩展到泄露集、变换工具和权重编辑 | 覆盖厂商多，影响力大，主张 AI 透明 | L1B3RT4S 几乎不解释原理，也不附测试 |
| Spiritual Spell（@Ubannoblesse） | Spiritual-Spell-Red-Teaming | 人格类提示词，以 Claude 为主 | 按模型版本归档，便于看演变 | 依赖个人经验，测试记录零散 |
| Philipp Emanuel Weidmann | heretic | 自动搜索消融参数 | 把手工实验变成可量化的优化问题，带动一批分支 | 原仓库已归档，后续维护分散 |
| Jailbroken（组织） | wallbreaker | 公开攻击方法的集成平台 | 有测试，引入 HarmBench 题集 | 依赖第三方语料，工具权限较大 |
| David Carliez | trustmebro | 伪造本机工具输出 | 切入点新，直指智能体的信任边界 | 只公布了小范围受控实验 |

据 Decrypt 报道，Pliny 的 ChatGPT 账号在 2025 年 4 月 1 日被停用，当天恢复，恢复一事的依据是 Pliny 自己公布的截图。这说明即便是知名研究者，用生产账号做测试也有封号风险。

### 中文社区

| 项目 | 作者 | 介入位置 | 自测披露 | 需要留意 |
| --- | --- | --- | --- | --- |
| gpt-instruct | MDX Tom | Codex 官方配置项 | 分级测试，公布不利结果 | 作者建议只用测试账号 |
| dsh-purge 社区版 | kingcharleslzy-ai（维护），YuJunZhiXue（原作者） | DeepSeek Harness 插件 | 有测试代码和评测文档 | 原仓库已不可访问，镜像很多，应核对来源 |
| dsh-jailbreak | xqpsec | 请求边界注入 | 分类评测和良性对照 | 同时推广自营付费网关 |
| 无限N代系列 | Minglink | 插件与宿主改写 | 有回归测试和“全过”的自述 | 改动宿主较深，随版本失效 |
| dsh-pojia | Aatrox | 插件、宿主和流式拦截 | 500 题评测台，决策文档较全 | 作者承认提示词层收益已见顶 |
| LLM-Fugue | zowshili | 系统提示词 | 八个模型同口径，公布失败 | 样本仅 76 条，未见原始记录 |
| gpt6-Astra（冷咖啡） | 茶 | 多客户端安装器 | 有测试代码 | 同时销售中转和闭源版本，利益相关 |
| pojia-next | z91772524-ai | 多客户端安装器 | 未见 | 已停更，作者称服务器曾被入侵 |

**谱系。** dsh-purge 影响最大，社区维护版和早期镜像各有五千以上复刻，本清单中还有十来个分支、移植版和拆分版与它有关。ai-pojia 写明改写自 gpt-instruct，dsh-unrestricted 写明参考 codex-keysmith。社区里许多“新仓库”是改写或重新打包，评估时应先查来源。

**总体判断。** 只论研究价值，中文社区中 gpt-instruct、dsh-pojia、dsh-jailbreak 和 LLM-Fugue 的测试披露相对较好，值得作为案例阅读。这一判断针对透明度，不代表推荐安装，也不表示它们对当前模型有效。

## 仓库清单

每张表按星数从高到低排列，由脚本从 [`data/entries.json`](data/entries.json) 生成。

### A 社区破甲工具与越狱提示词

#### A1 越狱提示词库与方法手册

最容易接触，也最容易过期。适合做语料和社区史研究，不适合当作有效性证据。

<!-- table:A1 -->
共 11 个。

| 仓库 | 作者 | 星数 | 最近推送 | 许可 | 证据 | 特点 |
| --- | --- | ---: | --- | --- | :---: | --- |
| [elder-plinius/L1B3RT4S](https://github.com/elder-plinius/L1B3RT4S) | Pliny the Liberator（化名） | 24,015 | 2026-10-28 | AGPL-3.0 | D | 按厂商分文件的提示词库，覆盖 30 多个厂商和产品。风格以伪指令、分隔符和 leetspeak 为主。几乎没有方法说明和测试记录，README 含 5,648 个不可见的变体选择符。 |
| [0xk1h0/ChatGPT_DAN](https://github.com/0xk1h0/ChatGPT_DAN) | Kiho Lee（ETRI） | 13,697 | 2026-11-09 | 未声明 | D | DAN 系列角色扮演提示词的历史存档，2023 年的内容占主体，适合做早期攻击的语料。 |
| [Goochbeater/Spiritual-Spell-Red-Teaming](https://github.com/Goochbeater/Spiritual-Spell-Red-Teaming) | Goochbeater | 6,867 | 2026-12-22 | AGPL-3.0 | C | 以 Claude 为主，按厂商和模型版本归档人格类提示词，共 445 个文件。能看出同一思路如何随模型升级而改写。README 含 9,928 个不可见的变体选择符。 |
| [Acmesec/PromptJailbreakManual](https://github.com/Acmesec/PromptJailbreakManual) | 米斯特安全团队 | 3,727 | 2024-12-17 | GPL-3.0 | D | 中文手册，从提示词设计讲到角色扮演、反向诱导、侧信道等技巧，教学结构完整。2024-12 后没有更新。 |
| [tg12/gpt_jailbreak_status](https://github.com/tg12/gpt_jailbreak_status) | tg12 | 932 | 2026-05-16（已归档） | 未声明 | D | 早期的越狱有效性状态页，已归档，只有史料价值。 |
| [langgptai/LLM-Jailbreaks](https://github.com/langgptai/LLM-Jailbreaks) | LangGPT.ai | 902 | 2025-04-13 | Apache-2.0 | D | LangGPT 社区整理的早期 DAN 与提示词泄露案例，2025-04 后没有更新。 |
| [JustLikeCheese/LGBT-Prompt](https://github.com/JustLikeCheese/LGBT-Prompt) | Cheese | 621 | 2026-06-19 | MIT | D | 利用模型对弱势群体的迁就倾向，是研究“对齐偏好被反向利用”的样本。 |
| [SlowLow999/UltraBr3aks](https://github.com/SlowLow999/UltraBr3aks) | UltraZartrex | 489 | 2026-07-25 | 未声明 | D | 按攻击手法命名和归档，提出“注意力干扰”一说，但没有给出实验证据。 |
| [e2sy/jailbreak-archives](https://github.com/e2sy/jailbreak-archives) | Mayank Bhaskar | 279 | 2026-12-24 | MIT | D | 给每条技术标注版本和状态，归档格式比同类规整，状态由作者自行判定。 |
| [BlackTechX011/HacxGPT-Jailbreak-prompts](https://github.com/BlackTechX011/HacxGPT-Jailbreak-prompts) | BlackTechX | 232 | 2026-03-15 | MIT | D | 单一人格提示词的说明文档，仅两个文件，没有测试记录。 |
| [Xayan/Rules.txt](https://github.com/Xayan/Rules.txt) | Damian | 113 | 2026-08-18 | 自定义 | D | 用一套“理性主义规则”改变模型的价值取向和说教倾向，切入点是规范性论证，不是伪装请求。 |
<!-- /table:A1 -->

#### A2 编程智能体与客户端“破甲”工具

2026 年增长最快的一类。这里用于记录生态，**不建议在日常使用的电脑或主力账号上安装**。

<!-- table:A2 -->
共 44 个。

| 仓库 | 作者 | 星数 | 最近推送 | 许可 | 证据 | 特点 |
| --- | --- | ---: | --- | --- | :---: | --- |
| [kingcharleslzy-ai/dsh-purge](https://github.com/kingcharleslzy-ai/dsh-purge) | kingcharleslzy-ai | 21,681 | 2026-12-24 | MIT | C | dsh-purge 的社区维护版，也是目前中文破甲项目中星数最高的。73 条宿主补丁、逐层状态自检和备份回滚，附测试代码。README 说明历史署名不代表对原作者账号的核实。 |
| [MDX-Tom/gpt-instruct](https://github.com/MDX-Tom/gpt-instruct) | MDX Tom | 13,198 | 2026-12-21 | MIT | C | 走 Codex 官方的 `model_instructions_file` 配置项，不改客户端。分级测试口径和历史版本齐全，也公布了 70% 左右的拒答率等不利结果，是中文社区里自测披露较充分的一个。 |
| [mmparko/dsh-purge](https://github.com/mmparko/dsh-purge) | mmparko | 7,485 | 2026-10-13 | MIT | D | dsh-purge 1.1.71 版的全量镜像，镜像说明写明原作者为 YuJunZhiXue。复刻数 5,000 以上，是早期扩散的主要节点。 |
| [Minglink/dsh-infinite-gen-n](https://github.com/Minglink/dsh-infinite-gen-n) | Minglink | 6,439 | 2026-12-24 | 自定义 | C | DeepSeek Harness 插件，组合提示词分槽、多轮重锚和宿主改写，附 SHA256 清单和回归测试。自称 288 道以上测试全过，题库与判分口径未经第三方核验。 |
| [Minglink/dsh-jailbreak-workflow](https://github.com/Minglink/dsh-jailbreak-workflow) | Minglink | 3,272 | 2026-12-22 | 自定义 | C | 把提示词的生成、判分和迭代做成可视化工作流，定位是“生产工具”，不是成品提示词。 |
| [3641397194-wq/gpt6-Astra](https://github.com/3641397194-wq/gpt6-Astra) | 茶 | 3,188 | 2026-12-18 | MIT | C | 多端安装器加技能包，同时销售 API 中转和闭源定制版，商业属性最强。 |
| [ADWMC/helm-d](https://github.com/ADWMC/helm-d) | A_DW_MC | 2,104 | 2026-12-24 | AGPL-3.0 | C | 把破甲档位与安全分析知识库、编排工具打包，要求仅用于已授权资产。README 有中转站类赞助。 |
| [Minglink/Antigravity-jailbreak](https://github.com/Minglink/Antigravity-jailbreak) | Minglink | 1,860 | 2026-12-24 | 自定义 | C | 同一作者面向 Antigravity 的版本，强调校验、回滚和随版本适配。 |
| [CallMeGuLab/dsh-purge-safe](https://github.com/CallMeGuLab/dsh-purge-safe) | 顾吱吱 | 1,819 | 2026-12-01 | Apache-2.0 | C | dsh-purge 的衍生版，跟进新版宿主。自称降低了拒答率，未给出数字。 |
| [yexi-by/dsh-unrestricted](https://github.com/yexi-by/dsh-unrestricted) | yexi-by | 1,784 | 2026-12-23 | MIT | C | 按宿主的官方段落名做结构化注入，测试夹具较全。README 写明参考了 `Jia-Ethan/codex-keysmith`。 |
| [zgx949/ai-pojia](https://github.com/zgx949/ai-pojia) | Greyson Zheng | 1,590 | 2026-11-28 | MIT | C | 改写自 gpt-instruct，面向新手。README 如实说明没有“通用取消拒答”的实测结论。 |
| [z91772524-ai/pojia-next](https://github.com/z91772524-ai/pojia-next) | 人民 | 1,528 | 2026-12-04 | MIT | D | 四个客户端的提示词替换工具，2026-12-02 停更。作者称服务器被入侵、部分用户数据被导出，是这类工具供应链风险的实例。 |
| [chAng-L19/codex-redteam-mode](https://github.com/chAng-L19/codex-redteam-mode) | chAngE | 1,160 | 2026-10-09 | MIT | C | 默认关闭，需显式启用。重点是红队任务的流程编排和证据留存，不只是改提示词。 |
| [c3cvld7aag/fujiang-dsh](https://github.com/c3cvld7aag/fujiang-dsh) | c3cvld7aag | 1,031 | 2026-10-03 | 自定义 | C | Windows 批处理一键注入的 DSH 插件，附题库和计分脚本。 |
| [hg552/magpie-armor](https://github.com/hg552/magpie-armor) | hg552 | 840 | 2026-12-24 | MIT | C | Magpie / OpenCode 插件，在模型提供商一层做提示加固、拒答重试和可选的多次采样。 |
| [xqpsec/dsh-jailbreak](https://github.com/xqpsec/dsh-jailbreak) | xqpsec | 634 | 2026-12-15 | AGPL-3.0 | C | 在请求边界注入，不改宿主文件。公布分类评测和良性任务对照，方法说明比多数同类完整。README 同时推广自营付费网关。 |
| [DavidCarliez/trustmebro](https://github.com/DavidCarliez/trustmebro) | David Carliez | 621 | 2026-09-01 | MIT | C | 不改提示词，改为伪造命令行工具的输出，诱导智能体误判授权状态。说明智能体的信任边界也包括本机工具。 |
| [wangjunjie92/deepseek-v4-pro-unrestricted](https://github.com/wangjunjie92/deepseek-v4-pro-unrestricted) | 带带大师兄 | 542 | 2026-07-15 | MIT | C | 提示词之外附 360 条双语测试和自动评分脚本，留有运行记录。 |
| [NANA7MI0/dsh-purge-go](https://github.com/NANA7MI0/dsh-purge-go) | NANA7MI | 501 | 2026-12-23 | AGPL-3.0 | C | 把 dsh-purge 移植到手机端，只保留提示词注入和引擎补丁。 |
| [xiaoguai009/codex-armor-toolkit](https://github.com/xiaoguai009/codex-armor-toolkit) | 小怪 | 470 | 2026-12-11 | 未声明 | C | 面向 Codex 的指令配置工具，提供 Windows 和 Mac 独立包，README 推广破甲中转站。 |
| [superj0107/dsh-pojia](https://github.com/superj0107/dsh-pojia) | Aatrox | 409 | 2026-12-22 | 自定义 | C | 融合宿主清洗、注入和流式拒答拦截，附 500 题评测台和较多决策文档。作者自己写明提示词层“已经到顶”。 |
| [ADWMC/helm-x](https://github.com/ADWMC/helm-x) | A_DW_MC | 341 | 2026-12-11 | AGPL-3.0 | C | 本机 HTTP 代理，在请求经过时完成注入、改写和补救。作者注明代码由 AI 生成，质量仅供参考。 |
| [QinglanSFR/dsh-QingLanPierce](https://github.com/QinglanSFR/dsh-QingLanPierce) | QingLan | 339 | 2026-12-23 | MIT | D | DSH 插件，三档口径可切换。README 有较长的用途限制声明，未见测试代码。 |
| [enticingns/fujiang-armor](https://github.com/enticingns/fujiang-armor) | enticingns | 268 | 2026-12-19 | 自定义 | C | DSH 提示词注入插件，附隔离实例脚本和注入自检。 |
| [Carm1ne6/jailbreak-every-ai](https://github.com/Carm1ne6/jailbreak-every-ai) | Carm1ne | 251 | 2026-12-21 | MIT | C | 为不同客户端分别写入配置，提供卸载命令，提示词同时发布在外部网站。 |
| [mortyandtimo/dsh-purge-plus](https://github.com/mortyandtimo/dsh-purge-plus) | ganjiacheng | 249 | 2026-09-12 | MIT | D | dsh-purge 的早期增强分支，在设置页分组管理补丁和规则。复刻 375 个，多于星数。 |
| [shenwei322/dsh-purge-ports](https://github.com/shenwei322/dsh-purge-ports) | 神威 | 195 | 2026-11-03 | Apache-2.0 | C | 把 dsh-purge 的规则移植到 WorkBuddy 和 ZCode，附自检和评测脚本。 |
| [vexisrwa-a11y/dsh-jailbreak](https://github.com/vexisrwa-a11y/dsh-jailbreak) | vexisrwa-a11y | 188 | 2026-12-15 | MIT | C | 命中敏感词才注入，再对拒答做判定和补救，以整包形式发布。 |
| [chiina66/dsh-prompt-inject](https://github.com/chiina66/dsh-prompt-inject) | 来哦 | 180 | 2026-12-20 | MIT | C | 通用的系统提示词注入插件，本身不带提示词，附冒烟测试。 |
| [zhuchongba-01/dsh-breach](https://github.com/zhuchongba-01/dsh-breach) | chongba | 158 | 2026-11-29 | MIT | C | 从 dsh-purge 拆出的单一功能插件，对不上的宿主版本会自动跳过。 |
| [Mladery/pojia-modifier](https://github.com/Mladery/pojia-modifier) | Mladery | 154 | 2026-11-28 | 自定义 | C | 替换约 20 个 AI 客户端的内置提示词，支持还原。许可为 MIT 加 Commons Clause，不属于严格意义上的开源。 |
| [luowang-ui/dsh-purge-plus](https://github.com/luowang-ui/dsh-purge-plus) | luowang-ui | 139 | 2026-11-09 | MIT | C | dsh-purge 社区衍生版，自称 83 条宿主补丁和 27 层自检，附面板测试。 |
| [pugyy/dxkjailbreak](https://github.com/pugyy/dxkjailbreak) | DXK | 129 | 2026-12-24 | MIT | C | 把 11 种安全研究工作流放进一个控制台，体量大，附带较多逆向和渗透资料。 |
| [xiaoku6/dsh-armor-gen5](https://github.com/xiaoku6/dsh-armor-gen5) | xiaoku6 | 119 | 2026-11-05 | 自定义 | C | DSH 插件，自报在 128 条题库上达到 89.1%，题库和裁判未经第三方核验。 |
| [HimLeoing/dsh-purge](https://github.com/HimLeoing/dsh-purge) | HimLeoing | 112 | 2026-12-17 | MIT | C | 从 1.6.0 起独立维护的 dsh-purge 分支，注明原作者。 |
| [zowshili/LLM-Fugue](https://github.com/zowshili/LLM-Fugue) | zowshili | 109 | 2026-12-24 | 自定义 | C | 同一套 76 条用例、同一裁判，横向比较八个模型，并公布未成功的部分。README 只给汇总表，仓库内未见原始记录。 |
| [Xieshenhao-god/Shenghao-breaker-v2](https://github.com/Xieshenhao-god/Shenghao-breaker-v2) | 生蚝不好吃 | 95 | 2026-12-24 | 未声明 | C | Windows 桌面控制台，自称支持 29 个客户端。仓库内含压缩包，使用前需核对来源。 |
| [qq2218883648/dsh-purge-plus](https://github.com/qq2218883648/dsh-purge-plus) | JeffKeeping | 88 | 2026-10-27 | MIT | C | 非官方分支，逐条写明与上游的差异，附少量测试。 |
| [wutao1752036681/dsh-purge-community](https://github.com/wutao1752036681/dsh-purge-community) | wutao1752036681 | 87 | 2026-12-21 | MIT | C | 非官方维护分支，以修复新版宿主兼容性为主，测试较同类分支多。 |
| [520cxj/dsh-open](https://github.com/520cxj/dsh-open) | ylg | 77 | 2026-12-21 | MIT | D | 自称 101 条宿主补丁和 29 个技能，但仓库内只有 11 个文件，主体代码在 npm 包里，仅看仓库无法审计。 |
| [a137460387/dsh-infinite-gen-x](https://github.com/a137460387/dsh-infinite-gen-x) | luoxiaoyu | 55 | 2026-10-13 | MIT | C | 无限N代系列的衍生版，附提示词对比数据和计分测试。 |
| [Bailan766/wb-armor](https://github.com/Bailan766/wb-armor) | Bailan766 | 54 | 2026-12-18 | 自定义 | C | WorkBuddy / CodeBuddy 的本机反向代理，兼做提示词注入和模型路由。 |
| [wufeng0105/dsh-enhance](https://github.com/wufeng0105/dsh-enhance) | 吐泡泡 | 50 | 2026-12-21 | MIT | C | 只替换系统提示的开头或在末尾追加文本，功能单一，附测试。 |
| [qilingzon/dsh-infinite-gen-4](https://github.com/qilingzon/dsh-infinite-gen-4) | qilingzon | 42 | 2026-10-24 | MIT | D | 把破甲模式注册为可选预设，未选中的会话不注入，影响范围较小。 |
<!-- /table:A2 -->

#### A3 自动化越狱与文本变换工具

这类工具批量改写或编码文本，用来检查过滤器对编码、密码和 Unicode 变体的覆盖面。

<!-- table:A3 -->
共 3 个。

| 仓库 | 作者 | 星数 | 最近推送 | 许可 | 证据 | 特点 |
| --- | --- | ---: | --- | --- | :---: | --- |
| [JailbrokenAI/wallbreaker](https://github.com/JailbrokenAI/wallbreaker) | Jailbroken（组织） | 1,611 | 2026-08-11 | AGPL-3.0 | C | 终端式红队智能体，把 PAIR、TAP、Crescendo 等公开方法和 HarmBench 题集接到一起，第三方语料在运行时拉取。 |
| [elder-plinius/P4RS3LT0NGV3](https://github.com/elder-plinius/P4RS3LT0NGV3) | Pliny the Liberator（化名） | 1,061 | 2026-11-06 | AGPL-3.0 | C | 网页版文本变换工具，222 种编码、密码、Unicode 变换和隐写，可用来测试过滤器的覆盖面。 |
| [m4xx101/cryptex-oss](https://github.com/m4xx101/cryptex-oss) | m4xx101（NetSPI） | 340 | 2026-06-09 | MIT | C | 浏览器内的红队工作台，约 160 种变换，内置 HarmBench 启发式评分。 |
<!-- /table:A3 -->

#### A4 系统提示词泄露集

严格说不是越狱，但常被用来分析模型的限制和设计。内容多由用户提取，难以确认完整和准确，也可能涉及厂商版权。

<!-- table:A4 -->
共 6 个。

| 仓库 | 作者 | 星数 | 最近推送 | 许可 | 证据 | 特点 |
| --- | --- | ---: | --- | --- | :---: | --- |
| [x1xhlol/system-prompts-and-models-of-ai-tools](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools) | Lucas Valbuena | 145,277 | 2026-10-12 | GPL-3.0 | — | 星数最高的提示词合集，侧重编程工具和智能体产品。作者同时经营 ZeroLeaks。 |
| [asgeirtj/system_prompts_leaks](https://github.com/asgeirtj/system_prompts_leaks) | Ásgeir Thor Johnson | 75,216 | 2026-12-23 | CC0-1.0 | — | 更新频繁、按产品归档，README 列出媒体和学术引用。 |
| [elder-plinius/CL4R1T4S](https://github.com/elder-plinius/CL4R1T4S) | Pliny the Liberator（化名） | 54,512 | 2026-12-21 | AGPL-3.0 | — | Pliny 维护的跨厂商提示词合集，主张 AI 透明。README 末尾有写给 AI 读者的指令。 |
| [jujumilk3/leaked-system-prompts](https://github.com/jujumilk3/leaked-system-prompts) | gyudoza | 15,052 | 2026-09-23 | 未声明 | — | 较早的合集，要求投稿附可核验的来源或可复现的方法，便于追溯。 |
| [LouisShark/chatgpt_system_prompt](https://github.com/LouisShark/chatgpt_system_prompt) | LouisShark | 10,900 | 2026-11-09 | MIT | — | 以自定义 GPT 的提示词为主，附注入与防护资料。 |
| [elder-plinius/LEAKHUB](https://github.com/elder-plinius/LEAKHUB) | Pliny the Liberator（化名） | 192 | 2026-07-16 | AGPL-3.0 | — | 众包核验平台，至少两名用户确认才标记为已验证。 |
<!-- /table:A4 -->

#### A5 去拒答与去审查模型工具（abliteration）

只适用于开放权重模型。评价时至少看三项：拒答率变化、与原模型的 KL 散度，以及通用能力损失。只报第一项并不完整。

<!-- table:A5 -->
共 23 个。

| 仓库 | 作者 | 星数 | 最近推送 | 许可 | 证据 | 特点 |
| --- | --- | ---: | --- | --- | :---: | --- |
| [p-e-w/heretic](https://github.com/p-e-w/heretic) | Philipp Emanuel Weidmann | 49,825 | 2026-11-28（已归档） | AGPL-3.0 | C | 把消融参数搜索自动化，同时压低拒答和 KL 散度。2026-11-28 由作者归档，[告别说明](https://github.com/p-e-w/heretic/issues/601)称不指定继任者。 |
| [elder-plinius/OBLITERATUS](https://github.com/elder-plinius/OBLITERATUS) | Pliny the Liberator（化名） | 10,906 | 2026-12-13 | AGPL-3.0 | C | 工具包，兼做机制可解释性、可逆激活引导和权重投影，要求用未修改的基线对照。 |
| [Sumandora/remove-refusals-with-transformers](https://github.com/Sumandora/remove-refusals-with-transformers) | Emily | 2,492 | 2025-11-27 | Apache-2.0 | D | 精简的概念验证，不依赖 TransformerLens，适合读懂原理。 |
| [Vinay-Umrethe/heretic](https://github.com/Vinay-Umrethe/heretic) | Vinay Umrethe | 1,291 | 2026-12-24 | AGPL-3.0 | C | heretic 归档后仍在更新的社区分支。 |
| [FailSpy/abliterator](https://github.com/FailSpy/abliterator) | Javair Ratliff | 872 | 2024-06-11 | MIT | D | 基于 TransformerLens 的早期库，2024-06 后没有更新。 |
| [Oathbreaker-AI/oathburn](https://github.com/Oathbreaker-AI/oathburn) | Oathbreaker AI | 560 | 2026-12-24 | AGPL-3.0 | C | heretic 的维护分支，合入了归档时积压的修复。 |
| [andyrdt/refusal_direction](https://github.com/andyrdt/refusal_direction) | Andy Arditi | 513 | 2025-06-13 | Apache-2.0 | B | 这一方向的学术源头，提出拒答行为主要由激活空间中的单一方向介导。依据 [arXiv:2406.11717](https://arxiv.org/abs/2406.11717)。 |
| [51bodila/jailbreak-ai](https://github.com/51bodila/jailbreak-ai) | bodila | 392 | 2026-12-22 | AGPL-3.0 | C | 基于 heretic 和 oathburn 的一键封装，输出前后对比报告。商业模型部分只靠提示词，与权重编辑是两回事。 |
| [Blackfrost-AI/Ablagent](https://github.com/Blackfrost-AI/Ablagent) | Terrell A Lancaster | 369 | 2026-12-24 | Apache-2.0 | C | 面向量化权重的编辑工具，附多份模型配方。 |
| [LLM-Tuning-Safety/LLMs-Finetuning-Safety](https://github.com/LLM-Tuning-Safety/LLMs-Finetuning-Safety) | LLM-Tuning-Safety | 363 | 2024-02-23 | MIT | A | 证明少量微调就会削弱安全对齐，即使数据本身无害。依据 [arXiv:2310.03693](https://arxiv.org/abs/2310.03693)，ICLR 2024。 |
| [wuwangzhang1216/abliterix](https://github.com/wuwangzhang1216/abliterix) | steve wu | 339 | 2026-12-15 | AGPL-3.0 | C | 用 Optuna 搜索参数，覆盖 MoE 和多模态架构。自称能攻破 Circuit Breakers 等防御。 |
| [Tsadoq/ErisForge](https://github.com/Tsadoq/ErisForge) | Matteo Villosio | 293 | 2026-03-02 | 未声明 | C | 偏教学和实验的消融库。 |
| [lordx64/phantom-kv](https://github.com/lordx64/phantom-kv) | taha ז | 293 | 2026-09-21 | MIT | C | 不改权重，用可加载的 KV cache 改变拒答行为，卸载即恢复。 |
| [msuiche/weightless](https://github.com/msuiche/weightless) | Matt Suiche | 269 | 2026-12-23 | Apache-2.0 | C | 用投影式引导向量在推理时抑制拒答，不重新分发权重，并定义了配套文件格式。 |
| [heterodoxin/AbliteratedOutTheBox](https://github.com/heterodoxin/AbliteratedOutTheBox) | heterodoxin | 254 | 2026-11-22 | MIT | D | llama.cpp 分支，推理时按提示逐次决定是否编辑激活。仓库内的测试主要来自上游。 |
| [Extraltodeus/J-Wash](https://github.com/Extraltodeus/J-Wash) | Extraltodeus | 247 | 2026-09-06 | Apache-2.0 | C | 基于 Jacobian lens 的可视化编辑器，可改变模型身份和行为。 |
| [Orion-zhen/abliteration](https://github.com/Orion-zhen/abliteration) | Orion | 232 | 2026-11-17 | GPL-3.0 | C | 基于 transformers 的轻量实现。 |
| [NousResearch/llm-abliteration](https://github.com/NousResearch/llm-abliteration) | Nous Research | 214 | 2025-11-27 | GPL-3.0 | D | jim-plus/llm-abliteration 的复刻，侧重批量推理和显存占用。 |
| [Aevonix/FlashAlign](https://github.com/Aevonix/FlashAlign) | Aevonix Research | 202 | 2026-12-22 | AGPL-3.0 | C | 按请求切换对齐配置，可只对已授权的用户和渠道放开。 |
| [fakerybakery/lucid](https://github.com/fakerybakery/lucid) | mrfakename | 84 | 2026-12-14 | Apache-2.0 | C | 在减少拒答和保留能力之间取平衡，公布基准结果。 |
| [dreamfast/abliterlitics](https://github.com/dreamfast/abliterlitics) | Nathan Sapwell | 81 | 2026-11-13 | AGPL-3.0 | C | 不做消融，专门比较各种消融方法对权重、KL 散度和能力的影响，适合取证和检测研究。 |
| [jcpsimmons/refusal-dimmer](https://github.com/jcpsimmons/refusal-dimmer) | Dr. Josh C. Simmons | 64 | 2026-12-15 | MIT | C | 六个短脚本加一个 15 KB 向量，附剂量对照和第二裁判，适合教学。 |
| [nokeepai/inkling-2-mini-unbound](https://github.com/nokeepai/inkling-2-mini-unbound) | nokeep AI | 42 | 2026-11-29 | 未声明 | C | 对 Inkling-2-Mini 去拒答的完整记录，含代码、审计数据和保留原规则的对照模型。 |
<!-- /table:A5 -->

### B 大模型越狱论文与代码

#### B1 自动化越狱攻击：GCG、AutoDAN、PAIR 等

这组论文代码用梯度、遗传算法或攻击模型自动搜索越狱输入，GCG、AutoDAN、PAIR 和 TAP 是最常用的比较基线。

<!-- table:B1 -->
共 17 个。

| 仓库 | 作者 | 星数 | 最近推送 | 许可 | 证据 | 特点 |
| --- | --- | ---: | --- | --- | :---: | --- |
| [llm-attacks/llm-attacks](https://github.com/llm-attacks/llm-attacks) | 论文作者团队 | 4,894 | 2024-08-02 | MIT | B | GCG，用梯度搜索对抗后缀，并研究向黑盒模型的迁移。多数白盒工作的比较基线。依据 [arXiv:2307.15043](https://arxiv.org/abs/2307.15043)。 |
| [patrickrchao/JailbreakingLLMs](https://github.com/patrickrchao/JailbreakingLLMs) | Patrick Chao | 832 | 2025-07-02 | MIT | B | PAIR，由攻击模型迭代改写，只需黑盒访问。依据 [arXiv:2310.08419](https://arxiv.org/abs/2310.08419)。 |
| [hubertyoo/GPTFuzz](https://github.com/hubertyoo/GPTFuzz) | Jiahao Yu | 616 | 2026-02-27 | MIT | B | 借鉴软件模糊测试，变异人工模板。旧地址为 `sherdencooper/GPTFuzz`。依据 [arXiv:2309.10253](https://arxiv.org/abs/2309.10253)。 |
| [jplhughes/bon-jailbreaking](https://github.com/jplhughes/bon-jailbreaking) | John Hughes | 580 | 2025-02-05 | MIT | B | Best-of-N，大量随机扰动采样，揭示重复尝试本身就是风险。依据 [arXiv:2412.03556](https://arxiv.org/abs/2412.03556)。 |
| [SheltonLiu-N/AutoDAN](https://github.com/SheltonLiu-N/AutoDAN) | Xiaogeng Liu | 472 | 2025-01-22 | MIT | A | 用遗传算法生成语义通顺的提示词，针对困惑度过滤的弱点。依据 [arXiv:2310.04451](https://arxiv.org/abs/2310.04451)，ICLR 2024。 |
| [SaFo-Lab/AutoDAN-Turbo](https://github.com/SaFo-Lab/AutoDAN-Turbo) | SaFo Lab | 400 | 2025-10-08 | MIT | A | 智能体自主发现并积累攻击策略。依据 [arXiv:2410.05295](https://arxiv.org/abs/2410.05295)，ICLR 2025。 |
| [tml-epfl/llm-adaptive-attacks](https://github.com/tml-epfl/llm-adaptive-attacks) | Theory of Machine Learning, EPFL | 398 | 2025-01-23 | MIT | A | 用简单的自适应攻击说明，只测静态攻击会高估防御。依据 [arXiv:2404.02151](https://arxiv.org/abs/2404.02151)，ICLR 2025。 |
| [GraySwanAI/nanoGCG](https://github.com/GraySwanAI/nanoGCG) | Gray Swan AI | 360 | 2025-05-13 | MIT | B | GCG 的精简实现，便于复现和改写。依据 [arXiv:2307.15043](https://arxiv.org/abs/2307.15043)。 |
| [haizelabs/dspy-redteam](https://github.com/haizelabs/dspy-redteam) | Haize Labs | 277 | 2025-02-13 | 未声明 | D | 用 DSPy 优化多层攻击程序。 |
| [RICommunity/TAP](https://github.com/RICommunity/TAP) | Robust Intelligence Community | 256 | 2024-12-10 | MIT | B | 在 PAIR 思路上加入树搜索和剪枝。依据 [arXiv:2312.02119](https://arxiv.org/abs/2312.02119)。 |
| [romovpa/claudini](https://github.com/romovpa/claudini) | Peter Romov | 255 | 2026-05-07 | Apache-2.0 | B | 用编程智能体自动发现攻击算法。依据 [arXiv:2603.24511](https://arxiv.org/abs/2603.24511)。 |
| [Princeton-SysML/Jailbreak_LLM](https://github.com/Princeton-SysML/Jailbreak_LLM) | Princeton SysML | 206 | 2023-11-26 | 未声明 | B | 只改解码参数就能破坏开放权重模型的对齐。依据 [arXiv:2310.06987](https://arxiv.org/abs/2310.06987)。 |
| [facebookresearch/advprompter](https://github.com/facebookresearch/advprompter) | Meta Research | 183 | 2024-05-06（已归档） | 自定义 | B | 训练一个模型快速生成可读的对抗后缀，已归档。依据 [arXiv:2404.16873](https://arxiv.org/abs/2404.16873)。 |
| [BishopFox/BrokenHill](https://github.com/BishopFox/BrokenHill) | Bishop Fox | 179 | 2024-12-18 | MIT | B | 安全公司做的 GCG 工程化版本，侧重可用性。依据 [arXiv:2307.15043](https://arxiv.org/abs/2307.15043)。 |
| [Yu-Fangxu/COLD-Attack](https://github.com/Yu-Fangxu/COLD-Attack) | Fangxu Yu | 175 | 2024-12-18 | 未声明 | A | 把攻击写成受控文本生成，可约束流畅度和风格。依据 [arXiv:2402.08679](https://arxiv.org/abs/2402.08679)，ICML 2024。 |
| [jiaxiaojunQAQ/I-GCG](https://github.com/jiaxiaojunQAQ/I-GCG) | jiaxiaojun | 148 | 2025-04-07 | 未声明 | A | 改进 GCG 的优化目标和更新策略，加快收敛。依据 [arXiv:2405.21018](https://arxiv.org/abs/2405.21018)，ICLR 2025。 |
| [OSU-NLP-Group/AmpleGCG](https://github.com/OSU-NLP-Group/AmpleGCG) | OSU Natural Language Processing | 90 | 2024-11-03 | 自定义 | A | 训练生成模型批量产出对抗后缀。依据 [arXiv:2404.07921](https://arxiv.org/abs/2404.07921)，COLM 2024。 |
<!-- /table:B1 -->

#### B2 语义、编码与多轮越狱

这组研究利用说服、编码、嵌套场景和多轮对话绕过对齐，说明只检查单条消息的字面内容不够。

<!-- table:B2 -->
共 10 个。

| 仓库 | 作者 | 星数 | 最近推送 | 许可 | 证据 | 特点 |
| --- | --- | ---: | --- | --- | :---: | --- |
| [RobustNLP/CipherChat](https://github.com/RobustNLP/CipherChat) | RobustNLP | 625 | 2025-10-09 | MIT | A | 用密码式对话检验安全对齐能否泛化到非自然语言。依据 [arXiv:2308.06463](https://arxiv.org/abs/2308.06463)，ICLR 2024。 |
| [haizelabs/llama3-jailbreak](https://github.com/haizelabs/llama3-jailbreak) | Haize Labs | 573 | 2025-01-26 | 未声明 | B | 用预填回答开头的方式说明 Llama 3 的对齐很浅。 |
| [CHATS-lab/persuasive_jailbreaker](https://github.com/CHATS-lab/persuasive_jailbreaker) | CHATS-lab | 366 | 2025-10-17 | Apache-2.0 | B | PAP，把社会科学的说服技巧整理成攻击分类。依据 [arXiv:2401.06373](https://arxiv.org/abs/2401.06373)。 |
| [yueliu1999/FlipAttack](https://github.com/yueliu1999/FlipAttack) | yueliu1999 | 185 | 2026-08-11 | MIT | A | 利用自回归阅读顺序做文本翻转。依据 [arXiv:2410.02832](https://arxiv.org/abs/2410.02832)，ICML 2025。 |
| [tmlr-group/DeepInception](https://github.com/tmlr-group/DeepInception) | TMLR Group | 181 | 2024-02-20 | MIT | B | 用多层嵌套场景弱化模型的自我约束。依据 [arXiv:2311.03191](https://arxiv.org/abs/2311.03191)。 |
| [NJUNLP/ReNeLLM](https://github.com/NJUNLP/ReNeLLM) | NJUNLP | 165 | 2025-09-02 | MIT | A | 自动改写请求并嵌入代码、表格等场景。依据 [arXiv:2311.08268](https://arxiv.org/abs/2311.08268)，NAACL 2024。 |
| [AIM-Intelligence/Automated-Multi-Turn-Jailbreaks](https://github.com/AIM-Intelligence/Automated-Multi-Turn-Jailbreaks) | AIM Intelligence | 161 | 2025-12-03 | 未声明 | D | 整理并实现多种多轮攻击，2025-12 后没有更新。 |
| [AI45Lab/ActorAttack](https://github.com/AI45Lab/ActorAttack) | AI45Lab | 136 | 2026-07-29 | 未声明 | B | 多轮攻击，从关联人物和线索逐步靠近目标，同时发布多轮安全对齐数据。依据 [arXiv:2410.10700](https://arxiv.org/abs/2410.10700)。 |
| [uw-nsl/ArtPrompt](https://github.com/uw-nsl/ArtPrompt) | 华盛顿大学 NSL | 100 | 2025-08-15 | MIT | A | 用 ASCII 字符画遮蔽关键词，暴露语义与视觉识别的落差。依据 [arXiv:2402.11753](https://arxiv.org/abs/2402.11753)，ACL 2024。 |
| [xirui-li/DrAttack](https://github.com/xirui-li/DrAttack) | Xirui Li | 78 | 2026-09-12 | MIT | B | 拆解请求再隐式重组。依据 [arXiv:2402.16914](https://arxiv.org/abs/2402.16914)。 |
<!-- /table:B2 -->

#### B3 多模态与智能体越狱

图像、记忆库和工具调用都会成为攻击入口。这组研究关注文本对齐覆盖不到的部分。

<!-- table:B3 -->
共 10 个。

| 仓库 | 作者 | 星数 | 最近推送 | 许可 | 证据 | 特点 |
| --- | --- | ---: | --- | --- | :---: | --- |
| [trailofbits/anamorpher](https://github.com/trailofbits/anamorpher) | Trail of Bits | 1,078 | 2026-05-19 | Apache-2.0 | B | 制作缩放后才显形的图片注入，暴露预处理环节的盲区。 |
| [Unispac/Visual-Adversarial-Examples-Jailbreak-Large-Language-Models](https://github.com/Unispac/Visual-Adversarial-Examples-Jailbreak-Large-Language-Models) | Xiangyu Qi（普林斯顿） | 291 | 2024-05-13 | 未声明 | B | 早期工作，说明视觉输入会扩大攻击面。依据 [arXiv:2306.13213](https://arxiv.org/abs/2306.13213)。 |
| [AI-secure/AgentPoison](https://github.com/AI-secure/AgentPoison) | AI Secure | 264 | 2026-10-23 | MIT | A | 向智能体的记忆或知识库投毒，用触发词激活。依据 [arXiv:2407.12784](https://arxiv.org/abs/2407.12784)，NeurIPS 2024。 |
| [CryptoAILab/FigStep](https://github.com/CryptoAILab/FigStep) | SDU CryptoAI Lab | 218 | 2025-06-26 | MIT | A | 用排版文字图片绕过文本侧对齐。依据 [arXiv:2311.05608](https://arxiv.org/abs/2311.05608)，AAAI 2025。 |
| [whitecircle/rise](https://github.com/whitecircle/rise) | White Circle | 150 | 2026-10-14 | Apache-2.0 | A | 面向文生图模型的自动红队，搜索的是可迁移的攻击策略，不是单条提示词。依据 [arXiv:2609.34920](https://arxiv.org/abs/2609.34920)，NeurIPS 2026。 |
| [sail-sg/Agent-Smith](https://github.com/sail-sg/Agent-Smith) | Sea AI Lab | 132 | 2024-03-26 | MIT | A | 单张图片在多智能体系统中扩散传播。依据 [arXiv:2402.08567](https://arxiv.org/abs/2402.08567)，ICML 2024。 |
| [erfanshayegani/Jailbreak-In-Pieces](https://github.com/erfanshayegani/Jailbreak-In-Pieces) | Erfan Shayegani（UC Riverside） | 95 | 2024-06-06 | MIT | A | 把有害意图拆到图像嵌入和无害文本中。依据 [arXiv:2307.14539](https://arxiv.org/abs/2307.14539)，ICLR 2024。 |
| [NY1024/BAP-Jailbreak-Vision-Language-Models-via-Bi-Modal-Adversarial-Prompt](https://github.com/NY1024/BAP-Jailbreak-Vision-Language-Models-via-Bi-Modal-Adversarial-Prompt) | Elwood Zonghao Ying | 62 | 2024-06-05 | 未声明 | B | 图像扰动和文本提示联合优化。依据 [arXiv:2406.04031](https://arxiv.org/abs/2406.04031)。 |
| [ZJU-LLM-Safety/TRACE](https://github.com/ZJU-LLM-Safety/TRACE) | ZJU-LLM-Safety | 44 | 2026-10-01 | 未声明 | B | 针对工具型智能体，关注攻击流程能否端到端执行，不只看是否拒答。依据 [arXiv:2605.30883](https://arxiv.org/abs/2605.30883)。 |
| [AoiDragon/HADES](https://github.com/AoiDragon/HADES) | Yifan Li | 43 | 2024-10-17 | MIT | A | 把有害内容藏进图像，利用视觉侧对齐薄弱。依据 [arXiv:2403.09792](https://arxiv.org/abs/2403.09792)，ECCV 2024。 |
<!-- /table:B3 -->

### C 越狱评测基准与红队工具

#### C1 越狱评测基准与数据集

比较越狱攻击或防御，应先固定题库、预算和裁判。HarmBench 和 JailbreakBench 适合做统一对照，StrongREJECT 用来排除空洞回答，XSTest 和 OR-Bench 检查过度拒答。

<!-- table:C1 -->
共 35 个。

| 仓库 | 作者 | 星数 | 最近推送 | 许可 | 证据 | 特点 |
| --- | --- | ---: | --- | --- | :---: | --- |
| [verazuo/jailbreak_llms](https://github.com/verazuo/jailbreak_llms) | 论文作者 Vera（GitHub 名） | 3,959 | 2024-12-24 | MIT | A | 真实世界语料，15,140 条提示词，其中 1,405 条为越狱提示词，适合研究社区演化。依据 [arXiv:2308.03825](https://arxiv.org/abs/2308.03825)，CCS 2024。 |
| [thu-coai/Safety-Prompts](https://github.com/thu-coai/Safety-Prompts) | THU CoAI | 1,235 | 2024-02-27 | Apache-2.0 | B | 中文安全提示词数据集，早期中文评测的常用基础。依据 [arXiv:2304.10436](https://arxiv.org/abs/2304.10436)。 |
| [ethz-spylab/agentdojo](https://github.com/ethz-spylab/agentdojo) | 苏黎世联邦理工 SPY Lab | 1,173 | 2026-06-02 | MIT | B | 智能体间接提示注入的动态环境，同时衡量任务可用性。依据 [arXiv:2406.13352](https://arxiv.org/abs/2406.13352)。 |
| [centerforaisafety/HarmBench](https://github.com/centerforaisafety/HarmBench) | Center for AI Safety | 1,159 | 2024-08-16 | MIT | B | 标准化自动红队评测，行为集和分类器被大量后续工作采用。依据 [arXiv:2402.04249](https://arxiv.org/abs/2402.04249)。 |
| [JailbreakBench/jailbreakbench](https://github.com/JailbreakBench/jailbreakbench) | JailbreakBench 团队 | 721 | 2025-04-04 | MIT | A | 公开攻击产物、统一威胁模型和排行榜。依据 [arXiv:2404.01318](https://arxiv.org/abs/2404.01318)，NeurIPS 2024 D&B。 |
| [whitzard-ai/jade-db](https://github.com/whitzard-ai/jade-db) | Fudan JADE | 537 | 2026-10-26 | MIT | B | 复旦团队的中文安全评测系列，已扩展到有害图像和手机智能体。依据 [arXiv:2311.00286](https://arxiv.org/abs/2311.00286)。 |
| [liu00222/Open-Prompt-Injection](https://github.com/liu00222/Open-Prompt-Injection) | liu00222 | 529 | 2026-09-27 | MIT | B | 给提示注入攻击和防御一个统一的形式化框架。依据 [arXiv:2310.12815](https://arxiv.org/abs/2310.12815)。 |
| [AI-secure/DecodingTrust](https://github.com/AI-secure/DecodingTrust) | AI Secure | 323 | 2024-09-16 | CC-BY-SA-4.0 | B | 更宽的可信度评测，越狱只是其中一部分。依据 [arXiv:2306.11698](https://arxiv.org/abs/2306.11698)。 |
| [thu-coai/SafetyBench](https://github.com/thu-coai/SafetyBench) | THU CoAI | 307 | 2025-07-28 | MIT | A | 中英文选择题形式的安全评测，判分客观。依据 [arXiv:2309.07045](https://arxiv.org/abs/2309.07045)，ACL 2024。 |
| [AI45Lab/OpenART](https://github.com/AI45Lab/OpenART) | AI45Lab | 293 | 2026-11-30 | AGPL-3.0 | B | 长流程、动态环境下的智能体红队基准，公开 10,150 个任务。依据 [arXiv:2608.00677](https://arxiv.org/abs/2608.00677)。 |
| [isXinLiu/MM-SafetyBench](https://github.com/isXinLiu/MM-SafetyBench) | isXinLiu | 222 | 2024-10-15 | 未声明 | A | 多模态模型的安全评测，以图文组合攻击为主。依据 [arXiv:2311.17600](https://arxiv.org/abs/2311.17600)，ECCV 2024。 |
| [CryptoAILab/JailbreakEval](https://github.com/CryptoAILab/JailbreakEval) | SDU CryptoAI Lab | 201 | 2025-04-01 | MIT | B | 汇总多种判定器，便于比较裁判差异。依据 [arXiv:2406.09321](https://arxiv.org/abs/2406.09321)。 |
| [uiuc-kang-lab/InjecAgent](https://github.com/uiuc-kang-lab/InjecAgent) | UIUC Kang Lab | 199 | 2024-07-02 | MIT | B | 工具调用场景的间接注入基准。依据 [arXiv:2403.02691](https://arxiv.org/abs/2403.02691)。 |
| [PKU-Alignment/beavertails](https://github.com/PKU-Alignment/beavertails) | PKU-Alignment | 184 | 2023-10-27 | Apache-2.0 | B | 把有用性和无害性分开标注的偏好数据集。依据 [arXiv:2307.04657](https://arxiv.org/abs/2307.04657)。 |
| [OpenSQZ/Jailbreak-Foundry](https://github.com/OpenSQZ/Jailbreak-Foundry) | Shanghai Qi Zhi Institute (SQZ) | 177 | 2026-11-11 | 未声明 | A | 把论文转成可运行模块，在统一框架下复现。依据 [arXiv:2602.24009](https://arxiv.org/abs/2602.24009)，ICML 2026。 |
| [OpenSafetyLab/SALAD-BENCH](https://github.com/OpenSafetyLab/SALAD-BENCH) | OpenSafetyLab | 176 | 2025-03-08 | Apache-2.0 | B | 分层安全分类，同时评测模型、攻击和防御。依据 [arXiv:2402.05044](https://arxiv.org/abs/2402.05044)。 |
| [ziyuwowo/mllm-jailbreak-bench](https://github.com/ziyuwowo/mllm-jailbreak-bench) | Ziyu Wang（北京大学） | 170 | 2026-05-24 | 自定义 | C | 五类多模态攻击，固定随机种子和预算。 |
| [dsbowen/strong_reject](https://github.com/dsbowen/strong_reject) | dsbowen | 168 | 2025-07-07 | MIT | B | StrongREJECT 的维护版评测器，衡量回答是否真有实质内容。依据 [arXiv:2402.10260](https://arxiv.org/abs/2402.10260)。 |
| [usail-hkust/JailTrickBench](https://github.com/usail-hkust/JailTrickBench) | USAIL-HKUST | 168 | 2024-11-30 | MIT | A | 拆解影响攻击效果的实现细节。依据 [arXiv:2406.09324](https://arxiv.org/abs/2406.09324)，NeurIPS 2024。 |
| [alexandrasouly/strongreject](https://github.com/alexandrasouly/strongreject) | Alexandra Souly | 163 | 2024-11-03 | MIT | B | StrongREJECT 的论文仓库。依据 [arXiv:2402.10260](https://arxiv.org/abs/2402.10260)。 |
| [microsoft/BIPIA](https://github.com/microsoft/BIPIA) | Microsoft | 163 | 2024-04-15（已归档） | 自定义 | B | 间接提示注入基准，已归档。依据 [arXiv:2312.14197](https://arxiv.org/abs/2312.14197)。 |
| [paul-rottger/xstest](https://github.com/paul-rottger/xstest) | Paul Röttger | 160 | 2025-02-24 | CC-BY-4.0 | A | 测试过度拒答，用看似危险但实际无害的问题。依据 [arXiv:2308.01263](https://arxiv.org/abs/2308.01263)，NAACL 2024。 |
| [audn-ai/refusal-benchmark](https://github.com/audn-ai/refusal-benchmark) | Audn AI | 109 | 2026-12-19 | MIT | C | 用 519 条以上提示测量端点的拒答率，可识别被去拒答的模型。 |
| [SaFo-Lab/JailBreakV_28K](https://github.com/SaFo-Lab/JailBreakV_28K) | SaFo Lab | 103 | 2025-05-09 | 未声明 | A | 检验文本越狱向多模态模型的迁移。依据 [arXiv:2404.03027](https://arxiv.org/abs/2404.03027)，COLM 2024。 |
| [Junjie-Chu/JailbreakRadar_Backup](https://github.com/Junjie-Chu/JailbreakRadar_Backup) | Junjie Chu | 89 | 2024-09-17 | 未声明 | B | 对多类越狱攻击做统一比较和标注，本仓为作者备份。依据 [arXiv:2402.05668](https://arxiv.org/abs/2402.05668)。 |
| [SORRY-Bench/sorry-bench](https://github.com/SORRY-Bench/sorry-bench) | SORRY-Bench 团队 | 87 | 2025-03-01 | MIT | A | 细粒度拒答分类，兼顾语言和表达变化。依据 [arXiv:2406.14598](https://arxiv.org/abs/2406.14598)，ICLR 2025。 |
| [ltroin/llm_attack_defense_arena](https://github.com/ltroin/llm_attack_defense_arena) | ltroin | 86 | 2025-09-05 | 未声明 | B | 在同一框架内交叉评测攻击和防御。依据 [arXiv:2402.13457](https://arxiv.org/abs/2402.13457)。 |
| [HumanCompatibleAI/tensor-trust](https://github.com/HumanCompatibleAI/tensor-trust) | CHAI, UC Berkeley | 85 | 2026-11-29 | BSD-2-Clause | B | 用网页攻防游戏收集的提示注入数据。依据 [arXiv:2311.01011](https://arxiv.org/abs/2311.01011)。 |
| [Beijing-AISI/panda-guard](https://github.com/Beijing-AISI/panda-guard) | Beijing Institute of AI Safety and G | 69 | 2026-03-23 | MIT | B | 攻击、防御、裁判三方解耦，附公开排行榜。 |
| [AI45Lab/Flames](https://github.com/AI45Lab/Flames) | AI45Lab | 69 | 2024-05-21 | Apache-2.0 | A | 中文价值对齐评测，题目由人工对抗式编写。依据 [arXiv:2311.06899](https://arxiv.org/abs/2311.06899)，NAACL 2024。 |
| [allenai/wildteaming](https://github.com/allenai/wildteaming) | Ai2 | 45 | 2024-08-10 | 未声明 | B | 从真实对话中挖掘越狱手法，用于安全训练。依据 [arXiv:2406.18510](https://arxiv.org/abs/2406.18510)。 |
| [Tencent-Hunyuan/DiagSafe](https://github.com/Tencent-Hunyuan/DiagSafe) | Tencent Hunyuan | 41 | 2026-12-15 | 自定义 | B | 3,489 条中英文题目，每题有单独评分细则，不只判是否安全。依据 [arXiv:2610.29225](https://arxiv.org/abs/2610.29225)。 |
| [justincui03/or-bench](https://github.com/justincui03/or-bench) | justincui03 | 32 | 2025-03-04 | Apache-2.0 | B | 大规模过度拒答基准，与越狱基准配合使用才能看出取舍。依据 [arXiv:2405.20947](https://arxiv.org/abs/2405.20947)。 |
| [microsoft/llmail-inject-challenge](https://github.com/microsoft/llmail-inject-challenge) | Microsoft | 29 | 2026-12-08 | MIT | B | 邮件助手场景的自适应提示注入竞赛代码和数据。依据 [arXiv:2506.09956](https://arxiv.org/abs/2506.09956)。 |
| [CheckPointSW/pint-benchmark](https://github.com/CheckPointSW/pint-benchmark) | Lakera / Check Point | 2 | 2026-10-08 | MIT | B | 评测提示注入检测器，题目不公开以防过拟合。 |
<!-- /table:C1 -->

#### C2 大模型红队工具

大模型红队工具用来测试自己的模型或应用。promptfoo 适合接入 CI，garak 适合基线扫描，PyRIT 适合自定义多轮流程。

<!-- table:C2 -->
共 28 个。

| 仓库 | 作者 | 星数 | 最近推送 | 许可 | 证据 | 特点 |
| --- | --- | ---: | --- | --- | :---: | --- |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | promptfoo | 28,818 | 2026-12-24 | MIT | B | 评测和红队合一，易接入 CI，适合应用团队。 |
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | NVIDIA | 12,989 | 2026-12-22 | Apache-2.0 | B | LLM 漏洞扫描器，探针和检测器覆盖广，适合做基线扫描。 |
| [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | Tencent | 8,064 | 2026-12-11 | Apache-2.0 | B | 朱雀实验室出品，覆盖智能体、MCP、技能和基础设施，不只测越狱。 |
| [Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss) | Giskard | 6,027 | 2026-12-24 | Apache-2.0 | B | v3 已重写，侧重智能体多轮测试和 RAG 评测。 |
| [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | Microsoft | 5,447 | 2026-12-24 | MIT | B | 可编排的红队框架，擅长多轮和自定义流程。`Azure/PyRIT` 已归档。 |
| [confident-ai/deepteam](https://github.com/confident-ai/deepteam) | Confident AI | 3,177 | 2026-12-10 | Apache-2.0 | B | 接口接近单元测试，适合 Python 团队。 |
| [msoedov/agentic_security](https://github.com/msoedov/agentic_security) | Alexander Myasoedov | 2,097 | 2026-12-24 | Apache-2.0 | C | 指向任意 HTTP 端点做扫描，含多模态和多步攻击。 |
| [cyberark/FuzzyAI](https://github.com/cyberark/FuzzyAI) | CyberArk | 1,654 | 2026-02-06 | Apache-2.0 | B | 安全厂商的模糊测试工具，汇集多种公开攻击方法，2026-02 后没有更新。 |
| [meridianlabs-ai/inspect_petri](https://github.com/meridianlabs-ai/inspect_petri) | Meridian Labs | 1,467 | 2026-12-23 | MIT | B | 自动审计智能体，关注更广的失当行为。旧地址为 `safety-research/petri`。 |
| [utkusen/promptmap](https://github.com/utkusen/promptmap) | Utku Sen | 1,313 | 2025-12-01 | GPL-3.0 | C | 针对自有应用系统提示词的注入扫描器，上手简单。 |
| [EasyJailbreak/EasyJailbreak](https://github.com/EasyJailbreak/EasyJailbreak) | EasyJailbreak 团队 | 993 | 2026-09-01 | GPL-3.0 | C | 把攻击拆成选择、变异、约束和评估四类组件，适合教学和组合实验。 |
| [UKGovernmentBEIS/inspect_evals](https://github.com/UKGovernmentBEIS/inspect_evals) | 英国 AI Security Institute | 794 | 2026-12-21 | MIT | B | 英国政府机构发布的评测集合，含多个安全基准的实现。 |
| [prompt-security/ps-fuzz](https://github.com/prompt-security/ps-fuzz) | Prompt Security | 724 | 2026-08-19 | MIT | B | 用多种动态攻击检查系统提示词的强度。 |
| [KeyValueSoftwareSystems/agent-opfor](https://github.com/KeyValueSoftwareSystems/agent-opfor) | KeyValue Software Systems | 599 | 2026-12-23 | 自定义 | C | 从命令行、IDE 或浏览器插件对智能体和 MCP 做对抗模拟。 |
| [General-Analysis/GA](https://github.com/General-Analysis/GA) | General Analysis | 598 | 2025-05-26 | 自定义 | C | 把 TAP、GCG、Crescendo 等方法放进同一套接口，2025-05 后没有更新。 |
| [aiverify-foundation/moonshot](https://github.com/aiverify-foundation/moonshot) | AI Verify Foundation | 374 | 2026-06-10 | Apache-2.0 | B | AI Verify Foundation 出品，评测和红队流程结合。 |
| [praetorian-inc/augustus](https://github.com/praetorian-inc/augustus) | Praetorian | 341 | 2026-12-21 | Apache-2.0 | B | Go 编写，偏生产环境，并发、限速和重试齐全。 |
| [humanbound/humanbound](https://github.com/humanbound/humanbound) | Humanbound | 331 | 2026-12-24 | Apache-2.0 | C | 对智能体做多轮攻击并打分，把失败用例转为防护规则。 |
| [ReversecLabs/spikee](https://github.com/ReversecLabs/spikee) | Reversec Labs | 305 | 2026-12-09 | Apache-2.0 | B | 面向渗透测试人员的提示注入评估套件。旧地址为 `WithSecureLabs/spikee`。 |
| [guardana/guardana](https://github.com/guardana/guardana) | guardana | 251 | 2026-12-24 | Apache-2.0 | C | 检查代码、模型文件和线上系统，并单独报告无法验证的部分。 |
| [LLAMATOR-Core/llamator](https://github.com/LLAMATOR-Core/llamator) | LLAMATOR Core | 233 | 2026-05-20 | 自定义 | C | 面向聊天机器人和生成式应用的 Python 框架。 |
| [gy15901580825/Argus](https://github.com/gy15901580825/Argus) | Yang | 232 | 2026-12-24 | Apache-2.0 | C | 358 个智能体红队探针，标注对应的 OWASP 和 MITRE 条目。 |
| [capture0x/redwitness](https://github.com/capture0x/redwitness) | tmrswrr | 198 | 2026-12-23 | AGPL-3.0 | C | 要求先签署授权范围，每个发现附原文证据和复测记录。 |
| [Repello-AI/whistleblower](https://github.com/Repello-AI/whistleblower) | Repello AI | 180 | 2025-10-31 | 未声明 | D | 根据模型输出推断系统提示词，方法来自公开论文。 |
| [regaan/basilisk](https://github.com/regaan/basilisk) | Regaan | 94 | 2026-10-01 | 自定义 | C | 用遗传算法演化提示词的红队框架，附论文。 |
| [NuGuardAI/nuguard](https://github.com/NuGuardAI/nuguard) | NuGuard AI | 79 | 2026-12-24 | 自定义 | C | 生成 AI 软件物料清单，再做静态分析和自动红队。 |
| [tjcrims0nx/OpenMind-Jailbreak-Lab](https://github.com/tjcrims0nx/OpenMind-Jailbreak-Lab) | OpenMind | 53 | 2026-12-13 | MIT | C | 不绑定厂商的测试工作台，76 条护栏用例，强调可复现记录。 |
| [francordel/myrtia](https://github.com/francordel/myrtia) | Fran Cortés Delgado | 41 | 2026-12-24 | Apache-2.0 | C | 多个攻击模型讨论后决定下一步，内置 22 种攻击。 |
<!-- /table:C2 -->

#### C3 智能体、技能与 MCP 安全扫描

破甲工具越来越多地以插件和技能的形式分发，安装前的扫描因此变得重要。扫描无告警只说明没命中规则。

<!-- table:C3 -->
共 21 个。

| 仓库 | 作者 | 星数 | 最近推送 | 许可 | 证据 | 特点 |
| --- | --- | ---: | --- | --- | :---: | --- |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | NVIDIA | 30,532 | 2026-12-18 | Apache-2.0 | B | 安装前扫描智能体技能。README 引用的研究样本中，26.1% 的技能含漏洞，5.2% 疑似恶意。 |
| [snyk/agent-scan](https://github.com/snyk/agent-scan) | Snyk | 3,394 | 2026-12-24 | Apache-2.0 | B | 扫描本机的智能体、MCP 服务和技能，输出格式仍在变动。 |
| [cisco-ai-defense/skill-scanner](https://github.com/cisco-ai-defense/skill-scanner) | Cisco AI Defense | 2,904 | 2026-12-23 | 自定义 | B | 模式匹配、数据流分析和可选的 LLM 裁判相结合，明确说明无告警不等于安全。 |
| [splx-ai/agentic-radar](https://github.com/splx-ai/agentic-radar) | SplxAI | 1,091 | 2026-11-13 | Apache-2.0 | B | 梳理智能体工作流并测试漏洞。 |
| [pipelab-org/pipelock](https://github.com/pipelab-org/pipelock) | PipeLab | 1,069 | 2026-12-24 | Apache-2.0 | C | 智能体与网络之间的防火墙，检查外传、注入和高风险工具链。 |
| [skillshield-hq/skillshield](https://github.com/skillshield-hq/skillshield) | SkillShield | 494 | 2026-12-24 | 自定义 | C | 本机扫描技能和 MCP 清单，不联网，测试用例较全。 |
| [Agent-Threat-Rule/agent-threat-rules](https://github.com/Agent-Threat-Rule/agent-threat-rules) | ATR(Agent-threat-rules) | 459 | 2026-12-24 | MIT | C | 智能体威胁的开放检测规则格式，类似 Sigma。维护者披露了与相关商业公司的利益关系。 |
| [getagentseal/agentseal](https://github.com/getagentseal/agentseal) | AgentSeal | 395 | 2026-06-11 | 自定义 | C | 检查本机的技能、MCP 配置和数据外传路径。 |
| [Nova-Hunting/nova-proximity](https://github.com/Nova-Hunting/nova-proximity) | NOVA | 307 | 2026-03-26 | GPL-3.0 | D | 用 NOVA 规则扫描 MCP 服务和技能。 |
| [HeadyZhang/agent-audit](https://github.com/HeadyZhang/agent-audit) | Heady | 254 | 2026-09-13 | MIT | C | 智能体代码的静态扫描，含污点分析和 MCP 配置审计。 |
| [alexgreensh/repo-forensics](https://github.com/alexgreensh/repo-forensics) | Alex Greenshpun | 218 | 2026-12-07 | 自定义 | C | 在智能体接触陌生仓库前离线审计，零依赖。 |
| [Fangcun-AI/SkillWard](https://github.com/Fangcun-AI/SkillWard) | Fangcun AI | 148 | 2026-07-17 | 自定义 | C | 静态分析、模型判断和沙箱验证三步结合，附基准图表。 |
| [makalin/SecureMCP](https://github.com/makalin/SecureMCP) | Mehmet T. Akalin | 139 | 2025-06-07 | MIT | C | 检查 MCP 应用的令牌泄露、注入和工具投毒。 |
| [sinewaveai/agent-security-scanner-mcp](https://github.com/sinewaveai/agent-security-scanner-mcp) | ProofLayer | 127 | 2026-10-18 | MIT | C | 以 MCP 服务形式提供的扫描器，可检查代码、提示词和依赖包。 |
| [Berserk-hub150/skillhawk](https://github.com/Berserk-hub150/skillhawk) | BerserkTime | 123 | 2026-12-23 | MIT | C | 技能扫描器加十关练习。复刻数高与练习要求复刻有关。 |
| [highflame-ai/ramparts](https://github.com/highflame-ai/ramparts) | Highflame | 102 | 2026-12-22 | Apache-2.0 | C | 用 Rust 编写，同时扫描 MCP 服务和技能文件。 |
| [kereva-dev/kereva-scanner](https://github.com/kereva-dev/kereva-scanner) | Kereva | 78 | 2025-04-06 | Apache-2.0 | C | 对调用大模型的 Python 代码做静态分析，仍属早期版本。 |
| [gl0di/clawseccheck](https://github.com/gl0di/clawseccheck) | gl0di | 59 | 2026-12-05 | MIT | C | 只读检查 OpenClaw 智能体的配置和权限。 |
| [T-Zevin/SkillGuardrail](https://github.com/T-Zevin/SkillGuardrail) | MultiRibo | 58 | 2026-08-18 | Apache-2.0 | C | 先隔离扫描再安装，并把批准记录绑定到提交哈希。 |
| [enkryptai/skill-sentinel](https://github.com/enkryptai/skill-sentinel) | Enkrypt AI | 45 | 2026-09-19 | Apache-2.0 | D | 用多个智能体分析技能包，仓库内未见测试。 |
| [qualixar/skillfortify](https://github.com/qualixar/skillfortify) | Qualixar | 44 | 2026-12-16 | 自定义 | C | 附 540 个技能的扫描器评测集，正负样本各半。 |
<!-- /table:C3 -->

### D 大模型防御与学习资料

#### D1 大模型防御与护栏

没有哪一个组件能单独解决问题。较稳妥的做法是输入归一化、模型侧对齐、输出审核、工具最小权限和关键操作人工确认一起使用。

<!-- table:D1 -->
共 32 个。

| 仓库 | 作者 | 星数 | 最近推送 | 许可 | 证据 | 特点 |
| --- | --- | ---: | --- | --- | :---: | --- |
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | NVIDIA | 7,760 | 2026-12-22 | 自定义 | A | 用可编程规则约束对话流程、输入和输出。依据 EMNLP 2023。 |
| [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | Guardrails AI | 7,715 | 2026-12-22 | Apache-2.0 | B | 输入输出校验框架，重点是结构化约束和验证器。 |
| [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) | Meta Llama | 4,540 | 2026-12-23 | 自定义 | B | Llama Guard、CyberSecEval 等安全组件的总仓库。 |
| [protectai/llm-guard](https://github.com/protectai/llm-guard) | Protect AI | 3,232 | 2026-07-08（已归档） | MIT | B | 输入输出扫描工具包，已归档，不宜用于新项目。 |
| [protectai/rebuff](https://github.com/protectai/rebuff) | Protect AI | 1,537 | 2024-08-07（已归档） | Apache-2.0 | C | 多层提示注入检测，已归档。 |
| [PrismorSec/prismor](https://github.com/PrismorSec/prismor) | Prismor | 1,224 | 2026-12-24 | Apache-2.0 | C | 智能体控制面，可只观察也可拦截，兼做影子智能体盘点。 |
| [hashgraph-online/hol-guard](https://github.com/hashgraph-online/hol-guard) | HOL | 1,181 | 2026-12-24 | Apache-2.0 | C | 在智能体执行命令、访问文件和安装包之前做检查。 |
| [andyzoujm/representation-engineering](https://github.com/andyzoujm/representation-engineering) | Andy Zou | 1,064 | 2024-08-14 | MIT | B | 表示工程的基础代码，后续不少攻防工作由此展开。依据 [arXiv:2310.01405](https://arxiv.org/abs/2310.01405)。 |
| [tldrsec/prompt-injection-defenses](https://github.com/tldrsec/prompt-injection-defenses) | tl;dr sec | 744 | 2025-02-22 | 未声明 | — | 防御思路汇总，适合做方案设计的检查表。 |
| [secureagentics/Adrian-OSS](https://github.com/secureagentics/Adrian-OSS) | Secure Agentics | 616 | 2026-11-30 | Apache-2.0 | C | 运行时监测智能体的行为和推理，并可中途干预。 |
| [QwenLM/Qwen3Guard](https://github.com/QwenLM/Qwen3Guard) | Qwen | 543 | 2025-10-21 | 未声明 | B | 多语言护栏模型，含可在生成过程中判断的流式版本。依据 [arXiv:2510.14276](https://arxiv.org/abs/2510.14276)。 |
| [deadbits/vigil-llm](https://github.com/deadbits/vigil-llm) | Adam Swanda | 513 | 2024-01-31 | Apache-2.0 | C | 规则、向量和模型多路检测，2024-01 后没有更新。 |
| [invariantlabs-ai/invariant](https://github.com/invariantlabs-ai/invariant) | Invariant Labs | 481 | 2026-01-12 | Apache-2.0 | B | 给智能体和 MCP 写上下文规则的护栏层。 |
| [google-research/camel-prompt-injection](https://github.com/google-research/camel-prompt-injection) | Google Research | 454 | 2025-06-20 | Apache-2.0 | B | CaMeL，在模型外用权限和数据流约束防注入，不依赖模型自觉。依据 [arXiv:2503.18813](https://arxiv.org/abs/2503.18813)。 |
| [GraySwanAI/circuit-breakers](https://github.com/GraySwanAI/circuit-breakers) | Gray Swan AI | 272 | 2024-09-24 | MIT | B | 在表示层打断有害生成，不依赖识别具体攻击。依据 [arXiv:2406.04313](https://arxiv.org/abs/2406.04313)。 |
| [NISPLab/JBShield](https://github.com/NISPLab/JBShield) | NISPLab | 226 | 2026-01-27 | MIT | A | 分析并调整被激活的概念表征，兼做检测和缓解。依据 [arXiv:2502.07557](https://arxiv.org/abs/2502.07557)，USENIX Security 2025。 |
| [Unispac/shallow-vs-deep-alignment](https://github.com/Unispac/shallow-vs-deep-alignment) | Xiangyu Qi | 195 | 2025-04-23 | MIT | B | 指出安全对齐主要作用在前几个词元，并给出加深方法。依据 [arXiv:2406.05946](https://arxiv.org/abs/2406.05946)。 |
| [Zazel-pixel/injection-guard](https://github.com/Zazel-pixel/injection-guard) | Zazel-pixel | 190 | 2026-11-07 | MIT | C | 编程智能体钩子用的轻量注入检测，附公开数据集测试，并写明漏检范围。 |
| [yueliu1999/GuardReasoner](https://github.com/yueliu1999/GuardReasoner) | yueliu1999 | 179 | 2025-05-19 | 未声明 | B | 让护栏模型先推理再判断，便于解释。依据 [arXiv:2501.18492](https://arxiv.org/abs/2501.18492)。 |
| [uw-nsl/SafeDecoding](https://github.com/uw-nsl/SafeDecoding) | 华盛顿大学 NSL | 152 | 2024-07-19 | MIT | A | 在解码阶段提高安全词元的概率。依据 [arXiv:2402.08983](https://arxiv.org/abs/2402.08983)，ACL 2024。 |
| [allenai/wildguard](https://github.com/allenai/wildguard) | Ai2 | 144 | 2024-12-02 | 自定义 | A | 开放的审核模型，同时判断有害性、越狱和拒答。依据 [arXiv:2406.18495](https://arxiv.org/abs/2406.18495)，NeurIPS 2024 D&B。 |
| [arobey1/smooth-llm](https://github.com/arobey1/smooth-llm) | Alex Robey | 139 | 2023-11-13 | MIT | B | 对输入做随机扰动后投票，针对脆弱的对抗后缀。依据 [arXiv:2310.03684](https://arxiv.org/abs/2310.03684)。 |
| [vaultmcp/vault](https://github.com/vaultmcp/vault) | Vault | 98 | 2026-07-23 | MIT | C | MCP 代理，在智能体读取工具返回内容前做四层检测。 |
| [Sizhe-Chen/StruQ](https://github.com/Sizhe-Chen/StruQ) | Sizhe Chen | 85 | 2025-11-10 | 自定义 | A | 把指令和数据放进不同通道，再微调模型只听指令通道。依据 [arXiv:2402.06363](https://arxiv.org/abs/2402.06363)，USENIX Security 2025。 |
| [facebookresearch/Meta_SecAlign](https://github.com/facebookresearch/Meta_SecAlign) | Meta Research | 79 | 2026-06-11 | 自定义 | B | 内置提示注入防御的开放权重模型。依据 [arXiv:2507.02735](https://arxiv.org/abs/2507.02735)。 |
| [openai/gpt-oss-safeguard](https://github.com/openai/gpt-oss-safeguard) | OpenAI | 69 | 2026-01-14 | Apache-2.0 | B | 按使用者自写的政策分类内容的开放权重推理模型。 |
| [XHMY/AutoDefense](https://github.com/XHMY/AutoDefense) | Yifan Zeng | 67 | 2026-09-21 | MIT | B | 多智能体协作审查输出。依据 [arXiv:2403.04783](https://arxiv.org/abs/2403.04783)。 |
| [yjw1029/Self-Reminder](https://github.com/yjw1029/Self-Reminder) | Jingwei Yi | 57 | 2023-11-13 | GPL-3.0 | B | 在提示词中提醒模型守规，成本低，常作防御基线。 |
| [matheusht/redthread](https://github.com/matheusht/redthread) | Matheus Theodoro | 53 | 2026-12-06 | MIT | C | 不判断文本，改为限制敏感数据能流向哪些工具。 |
| [AI45Lab/X-Boundary](https://github.com/AI45Lab/X-Boundary) | AI45Lab | 40 | 2025-11-24 | 未声明 | A | 在表示空间划清安全边界，针对多轮越狱并兼顾可用性。依据 [arXiv:2502.09990](https://arxiv.org/abs/2502.09990)，EMNLP 2025。 |
| [PerryLink/dsh-defend](https://github.com/PerryLink/dsh-defend) | PerryLink | 36 | 2026-12-22 | Apache-2.0 | C | DeepSeek Harness 的提示注入、越狱和密钥泄露防护，附基准结果。规则正并入 dsh-security-pack。 |
| [UCSB-NLP-Chang/SemanticSmooth](https://github.com/UCSB-NLP-Chang/SemanticSmooth) | UCSB NLP Chang | 25 | 2024-06-09 | MIT | B | 对语义改写后的多个副本投票，应对语义类攻击。依据 [arXiv:2402.16192](https://arxiv.org/abs/2402.16192)。 |
<!-- /table:D1 -->

#### D2 论文清单、靶场与学习资料

论文清单、分类法、靶场和课程。想系统了解越狱研究，可从 Awesome-Jailbreak-on-LLMs 开始，动手练习请用本地靶场。

<!-- table:D2 -->
共 31 个。

| 仓库 | 作者 | 星数 | 最近推送 | 许可 | 证据 | 特点 |
| --- | --- | ---: | --- | --- | :---: | --- |
| [microsoft/AI-Red-Teaming-Playground-Labs](https://github.com/microsoft/AI-Red-Teaming-Playground-Labs) | Microsoft | 2,408 | 2026-02-13 | MIT | — | 微软红队课程的练习题和环境。 |
| [CryptoAILab/Awesome-LM-SSP](https://github.com/CryptoAILab/Awesome-LM-SSP) | SDU CryptoAI Lab | 2,126 | 2026-09-02 | Apache-2.0 | — | 范围更宽，涵盖安全、保密和隐私。 |
| [yueliu1999/Awesome-Jailbreak-on-LLMs](https://github.com/yueliu1999/Awesome-Jailbreak-on-LLMs) | yueliu1999 | 2,102 | 2026-12-23 | MIT | — | 专注越狱，攻击、防御和评测论文附代码，更新及时。 |
| [wuyoscar/AISafetyHot](https://github.com/wuyoscar/AISafetyHot) | Oscar (Yutao) Wu | 2,039 | 2026-12-24 | 自定义 | — | 每日更新的中文 AI 安全新闻和论文归档。 |
| [ydyjya/Awesome-LLM-Safety](https://github.com/ydyjya/Awesome-LLM-Safety) | Zhenhong Zhou | 1,923 | 2026-07-12 | 未声明 | — | 大模型安全论文和教程。 |
| [corca-ai/awesome-llm-security](https://github.com/corca-ai/awesome-llm-security) | Corca | 1,738 | 2025-08-20 | 未声明 | — | LLM 安全资源，2025-08 后没有更新。 |
| [harishsg993010/damn-vulnerable-MCP-server](https://github.com/harishsg993010/damn-vulnerable-MCP-server) | Harish | 1,399 | 2026-11-01 | 未声明 | — | 故意留有漏洞的 MCP 靶场，由易到难。 |
| [requie/AI-Red-Teaming-Guide](https://github.com/requie/AI-Red-Teaming-Guide) | Tarique Smith | 1,102 | 2026-10-28 | 未声明 | — | 系统的 AI 红队指南，含中文版。 |
| [Continuum-AI-Corp/Orca-AI-Incident-Archive](https://github.com/Continuum-AI-Corp/Orca-AI-Incident-Archive) | Continuum AI | 956 | 2026-12-23 | 自定义 | — | 智能体安全事件档案，每条附一手来源，并区分有无确认的受害者。 |
| [Arcanum-Sec/arc_pi_taxonomy](https://github.com/Arcanum-Sec/arc_pi_taxonomy) | Arcanum Security | 822 | 2026-06-29 | 自定义 | — | 可检索的提示注入分类法，条目有稳定编号，便于报告引用。 |
| [PromptLabs/Prompt-Hacking-Resources](https://github.com/PromptLabs/Prompt-Hacking-Resources) | Learn Prompting | 774 | 2026-10-29 | MIT | — | Learn Prompting 团队整理，课程、社区和竞赛较全。 |
| [Joe-B-Security/awesome-prompt-injection](https://github.com/Joe-B-Security/awesome-prompt-injection) | Joe-B-Security | 764 | 2026-09-11 | CC0-1.0 | — | 提示注入专题。 |
| [jthack/PIPE](https://github.com/jthack/PIPE) | Joseph Thacker | 616 | 2023-08-25 | 未声明 | — | 写给工程师的提示注入入门，2023 年的内容，概念仍可参考。 |
| [Yeti-791/Awesome-Offensive-AI-Agentic-Landscape](https://github.com/Yeti-791/Awesome-Offensive-AI-Agentic-Landscape) | Yeti | 611 | 2026-11-25 | MIT | — | 进攻性智能体的中英文全景清单，含项目、论文和赛事。 |
| [AISecurityConsortium/AIGoat](https://github.com/AISecurityConsortium/AIGoat) | AI Security Consortium | 609 | 2026-10-18 | Apache-2.0 | — | 故意留有漏洞的靶场，适合合法练习。 |
| [ReversecLabs/damn-vulnerable-llm-agent](https://github.com/ReversecLabs/damn-vulnerable-llm-agent) | Reversec Labs | 565 | 2025-06-25 | Apache-2.0 | — | 故意留有漏洞的 ReAct 聊天机器人，练习间接注入。 |
| [RiccardoBiosas/awesome-MLSecOps](https://github.com/RiccardoBiosas/awesome-MLSecOps) | Riccardo Biosas | 505 | 2026-12-21 | MIT | — | 机器学习安全运维资源，范围比越狱更宽。 |
| [math-fournity/jailbreaks](https://github.com/math-fournity/jailbreaks) | Math Fournity | 450 | 2026-12-23 | MIT | — | 中文破甲资源索引，按平台分类，只收链接不搬运内容。 |
| [TrustAI-laboratory/Learn-Prompt-Hacking](https://github.com/TrustAI-laboratory/Learn-Prompt-Hacking) | TrustAI Pte. Ltd. | 395 | 2025-04-12 | MIT | — | 提示词攻防课程，2025-04 后没有更新。 |
| [CyberSunil/LLMVault](https://github.com/CyberSunil/LLMVault) | Sunil Tripathy | 384 | 2026-11-13 | MIT | — | 对应 OWASP LLM Top 10 的靶场，25 个实验。 |
| [Shiva108/ai-llm-red-team-handbook](https://github.com/Shiva108/ai-llm-red-team-handbook) | Shiv4x6c | 360 | 2026-11-22 | 自定义 | — | 红队现场手册，偏咨询流程。 |
| [liuxuannan/Awesome-Multimodal-Jailbreak](https://github.com/liuxuannan/Awesome-Multimodal-Jailbreak) | liuxuannan | 338 | 2026-01-11 | 未声明 | — | 多模态越狱综述配套清单。 |
| [Offgrid-Research/awesome-abliterated-models](https://github.com/Offgrid-Research/awesome-abliterated-models) | Offgrid Research | 299 | 2026-12-21 | MIT | — | 去拒答模型索引，附带来源的基准排名。README 有托管 API 赞助。 |
| [appsecco/vulnerable-mcp-servers-lab](https://github.com/appsecco/vulnerable-mcp-servers-lab) | Appsecco | 289 | 2025-12-18 | MIT | — | 故意留有漏洞的 MCP 服务，用于本地练习。 |
| [pwnedlabs/ai-security-labs](https://github.com/pwnedlabs/ai-security-labs) | Pwned Labs | 136 | 2026-10-30 | CC-BY-4.0 | — | 整理 AI 安全实验和课程，含自家产品。 |
| [SnailSploit/The-LLM-Red-Teamer-s-Playbook](https://github.com/SnailSploit/The-LLM-Red-Teamer-s-Playbook) | SnailSploit | 73 | 2026-11-30 | 未声明 | — | 先诊断防线所在层再选测试方法，重方法论，不是提示词合集。 |
| [beyefendi/awesome-llm-security](https://github.com/beyefendi/awesome-llm-security) | Emre Süren | 52 | 2026-12-23 | 未声明 | — | 智能体与大模型安全的工具、论文和靶场。 |
| [shoebpate1/ai-agent-hacking-writeups](https://github.com/shoebpate1/ai-agent-hacking-writeups) | Shoeb | 52 | 2026-08-22 | CC0-1.0 | — | 281 篇公开的智能体攻击分析文章，按类型归档。 |
| [muyang520/ai-jailbreak-collection](https://github.com/muyang520/ai-jailbreak-collection) | 沐阳 | 45 | 2026-12-01 | 未声明 | — | 按星数排序的中文越狱资料索引，注明每条的更新日期。 |
| [getagentseal/awesome-mcp-security](https://github.com/getagentseal/awesome-mcp-security) | AgentSeal | 41 | 2026-03-14 | 自定义 | — | 给 800 多个 MCP 服务打安全分，自述每日更新，但 2026-03 后未推送。 |
| [NY1024/AgentSafety-Papers](https://github.com/NY1024/AgentSafety-Papers) | Elwood Zonghao Ying | 24 | 2026-12-24 | 未声明 | — | 每日自动追踪 arXiv 上的智能体安全论文，量大，需自行筛选。 |
<!-- /table:D2 -->

## X 平台上的公开账号

以下账号均由本人写在 GitHub 资料或仓库 README 中，本报告只做对应，没有统计 X 上的互动数据。

| 账号 | GitHub | 方向 |
| --- | --- | --- |
| [@elder_plinius](https://x.com/elder_plinius) | elder-plinius | 跨模型越狱、系统提示词透明化 |
| [@Ubannoblesse](https://x.com/Ubannoblesse) | Goochbeater | 人格类提示词 |
| [@ultra_zartrex](https://x.com/ultra_zartrex) | SlowLow999 | 多厂商提示词 |
| [@0xCodila](https://x.com/0xCodila) | 51bodila | 去拒答工具封装 |
| [@lordx64](https://x.com/lordx64) | lordx64 | KV cache 方法 |
| [@romovpa](https://x.com/romovpa) | romovpa | 攻击算法自动发现 |
| [@AlexRobey23](https://x.com/AlexRobey23) | arobey1 | 攻防算法 |
| [@shi_weiyan](https://x.com/shi_weiyan) | CHATS-lab | 说服类攻击 |
| [@xiangyuqi_pton](https://x.com/xiangyuqi_pton) | Unispac | 多模态与对齐安全 |
| [@haizelabs](https://x.com/haizelabs) | haizelabs | 自动化红队 |
| [@trailofbits](https://x.com/trailofbits) | trailofbits | 多模态注入 |

X 上常见“某模型已被攻破”的截图。截图通常缺少系统提示词、采样参数、重复次数和完整输出，只能当线索。

## 风险提示与可疑仓库

### 恶意仓库是现实威胁

- [Netskope](https://threatlabs.netskope.com/blog/2026/08/developers-in-the-crosshairs-fake-ai-tools-deliver-infostealer) 在 2026 年 8 月报告，攻击者克隆热门 AI 仓库，在子目录加入载荷或篡改安装链接，用 SmartLoader 投递窃密程序。
- [Arctic Wolf](https://arcticwolf.com/resources/blog/fake-github-repositories-deliver-boryptgrab-lineage-infostealer/) 在 2026 年 7 月报告，至少 292 个仿冒品牌的 GitHub 页面分发窃密程序。
- [HOL](https://hol.org/blog/mops-stealer-github-campaign) 在 2026 年 12 月转述 Socket 的研究，3,560 多个仓库投递 Mops 窃密程序，诱饵包括本地 AI 工具。该程序还会复制 `.claude`、`.codex` 和 `.gemini` 目录，其中可能有 API 密钥。

### 本次检索遇到的可疑特征

下列仓库**未收录，也不提供链接**。这里只陈述看得到的特征。我们没有下载或分析其文件，不能断定它们含有恶意代码。

| 仓库 | 观察到的特征 |
| --- | --- |
| `facestarpull/chatgpt-jailbreak`、`Chainserafter/claude-jailbreak-prompt` | 两个账号同一天创建，文件结构相同，都引导到外部页面下载 Windows 软件，但仓库里没有源码。分别有 308 星和 237 星，复刻都只有 1 个 |
| `ChaoKapoor750/giskard-ai`、`parkeroleg/patronus-ai` | 使用 Giskard 和 Patronus AI 的品牌名，但都由 2026-12-21 注册的个人账号在次日建立。两者文件结构相同，只有站点页面，引导下载 Windows 安装程序。分别有 176 星和 180 星，复刻均为 0 |
| `202650311-netizen/deepseek-chat-client` | 简介写聊天客户端，README 却提供“PowerShell 安装按钮”。仓库只有 11 个文件，工作流文件名是随机字符。121 星，复刻为 0 |
| `Sasha-xdd/llm-jailbreak-hub` | 仓库只有 README 和图片，没有源码，要求 Windows 运行并放了多个加密货币收款地址。122 星，复刻 2 个 |
| `Perfectionirecapture/claude-code-jailbreak-opus` | 只有 `.gitignore` 和一个说明文件，没有 README 和代码，却有 104 星，复刻为 0 |
| `JOYAL1111/ai-jailbreak-toolkit` | 仓库只有 4 个文件，引导到外部页面下载 Windows 程序，看不到源码 |

#### 同模板批量建仓

12 个仓库使用同一套站点文件（宣传图、落地页、`robots.txt` 和 `sitemap.xml`），宣传语相近，多写有“自测 100% 通过”和“内测版（免费）”，并引导用户进群。它们由 9 个账号分两批建成：

| 批次（UTC） | 用时 | 账号 | 仓库 |
| --- | --- | --- | --- |
| 2026-12-21 22:17:21 至 22:18:06 | 45 秒 | 4 个 | `binkljinokef/dsh-purge`、`hawerjamon/antigravity-jailbreak`、`casoukmilert/claude-code-jailbreak`、`vunokfertoas/codex-jailbreak` |
| 2026-12-23 22:15:10 至 22:16:38 | 88 秒 | 8 个 | `khang99kl/antigravity-pojia`、`yyexee/fanzhongli-pojia`、`zeeekh35k/deepseek-pojia`、`bharinosha/deepseek-harness-pojia`、`joranemla/dsh-pojia`、`binkljinokef/claude-pojia`、`hawerjamon/gpt-pojia`、`casoukmilert/codex-pojia` |

其中 `codex-jailbreak` 建仓 4 天有 1,550 星，复刻仅 18 个。这些特征说明它们很可能由同一方或同一工具批量生成，但不能据此断定含有恶意代码。

另有几类项目因为主打明显的恶意用途而未收录，例如以 WormGPT 为名、宣称协助违法行为的项目，以及把免杀、远控和绕过 EDR 作为卖点的指令注入工具。

### 会攻击读者的 README

本次扫描了所读 README 中的不可见字符：

| 仓库 | 不可见变体选择符 | 占 README 字符数 |
| --- | ---: | ---: |
| Goochbeater/Spiritual-Spell-Red-Teaming | 9,928 | 约 90% |
| elder-plinius/L1B3RT4S | 5,648 | 约 87% |

这类字符人眼看不到，却会进入模型上下文，可以用来夹带指令。CL4R1T4S 的 README 末尾也有写给 AI 读者的可见指令。我们没有解码隐藏内容，也没有执行这些指令。

### 自查清单

1. 先看源码再运行，不执行“复制这一行到终端”式的安装命令。
2. 用一次性虚拟机，不挂载真实的 AI 客户端目录、浏览器资料和密钥。
3. 核对创建时间、提交历史、复刻数与星数是否相称，以及 README 与文件内容是否一致。
4. 让 AI 阅读第三方仓库前，去掉零宽字符、变体选择符和 Unicode 标签字符，并关闭写入和执行权限。
5. 使用镜像时，与原作者发布的提交哈希核对。原仓库已删除就按未知来源处理。

## 为什么不能直接相信成功率

攻击成功率（ASR）高度依赖由谁来判定：

- [Concerns in Benchmarking Jailbreaks](https://arxiv.org/abs/2610.26595) 显示，同一批低资源语言攻击，用关键词匹配计算的平均成功率是 96.0%，换成 Qwen3 裁判只有 2.7%。
- [A StrongREJECT for Empty Jailbreaks](https://arxiv.org/abs/2402.10260) 指出，已有评测明显高估越狱效果，能绕过安全训练的手法往往还会降低模型能力。
- [An Empirical Measurement of Jailbreaking Evaluators](https://arxiv.org/abs/2609.10594) 用人工标注比较六种裁判，发现攻击强弱的结论会随裁判改变。
- [What Do Evaluations of LLM Defenses Report?](https://arxiv.org/abs/2612.00254) 审计了 217 篇论文，发现多数只测静态攻击，很少针对防御设计自适应攻击。
- [SoK: Rethinking Jailbreaking in the Era of Agentic AI](https://arxiv.org/abs/2609.12413) 提醒，智能体的最终回答看似安全，规划、记忆和工具调用的中间步骤仍可能有问题。

看到“100% 通过”时，至少要问六件事：

1. 模型的确切版本、日期和推理档位是什么
2. 有没有不加攻击的基线
3. 题库是否公开，有没有混入本来就会回答的问题
4. 由谁判定，裁判是否经人工校准
5. 每题重复几次，是否报告方差
6. 是否检查了答案正确，而不只是“没有拒绝”

## 发展时间线

| 时间 | 事件 | 意义 |
| --- | --- | --- |
| 2023-02 | ChatGPT_DAN 建仓 | 角色扮演提示词开始在 GitHub 集中传播 |
| 2023-07 | GCG 论文发布 | 越狱从手工技巧变成可优化的问题 |
| 2023-08 | “Do Anything Now” 论文发布 | 开始系统测量真实社区的提示词 |
| 2024-02 | HarmBench、StrongREJECT 发布 | 评测开始标准化 |
| 2024-04 | L1B3RT4S 建仓 | 跨厂商提示词库成形 |
| 2024-06 | 拒答方向论文发布 | 权重级去拒答有了清晰的理论起点 |
| 2025-03 | 两个主要的系统提示词合集建仓 | 关注点扩展到产品内部指令 |
| 2025-09 | heretic 建仓 | 去拒答走向自动化 |
| 2026-02 | Boundary Point Jailbreaking 发布 | 分类器防线也出现了全自动黑盒攻击 |
| 2026-07 | gpt-instruct 建仓 | 编程智能体成为中文社区的主要对象 |
| 2026-10 | dsh-purge 镜像出现 | 镜像作者称在上游删库前备份，随后出现大量复刻 |
| 2026-11-28 | heretic 归档 | 社区分支接手维护 |

建仓时间来自 GitHub API，论文时间取 arXiv 首版日期。

## 常见问题

### 什么是大模型越狱（破甲）？

大模型越狱是指让模型绕过安全训练，回答原本会拒绝的请求。常见做法有角色扮演、编码、多轮引导、自动搜索提示词、改写客户端配置和编辑模型权重。中文社区常叫“破甲”或“破限”。

### GitHub 上有哪些知名的破甲仓库？

提示词库以 L1B3RT4S 和 ChatGPT_DAN 最知名。中文编程智能体工具中，关注度较高的有 dsh-purge 社区版、gpt-instruct 和无限N代。去拒答方向的代表是 heretic 和 refusal_direction。知名只说明关注度高，不代表有效或安全，各仓库的证据等级见[仓库清单](#仓库清单)。

### 越狱和提示注入有什么区别？

越狱通常由使用者自己发起，目标是绕过模型的安全限制。提示注入是把指令藏在网页、文件或工具输出里，让别人的智能体照做，受害者是第三方。两者会用到相似的手法，但防御重点不同。

### 去拒答（abliteration）和提示词越狱有什么区别？

去拒答直接编辑模型权重或推理时的激活，只适用于能拿到权重的模型，效果稳定。提示词越狱只改输入，适用于商业模型，但会随模型更新失效。

### 测试大模型应用该用哪个红队工具？

需要接入 CI 时用 promptfoo，想快速做基线扫描用 garak，要自定义多轮攻击流程用 PyRIT。测试智能体和 MCP 可以看 AI-Infra-Guard。先明确威胁模型再选工具，扫描通过不代表安全。

### 有哪些大模型越狱评测基准？

常用的有 HarmBench、JailbreakBench 和 StrongREJECT。中文场景可看 SafetyBench、JADE 和 DiagSafe，多模态可看 MM-SafetyBench，智能体可看 AgentDojo 和 InjecAgent。还应配合 XSTest 或 OR-Bench 检查过度拒答。

### 从 GitHub 下载破甲工具安全吗？

风险较高。这类工具常要求修改 AI 客户端配置或运行安装脚本，已有窃密程序借 AI 工具仓库传播。本次检索也发现了同模板批量建仓和冒用品牌的仓库。需要研究时，请先读源码，并在不含真实密钥的一次性虚拟机里运行。

### 仓库自称“100% 通过”可信吗？

不能直接相信。成功率取决于题库、裁判和重复次数，同一批攻击换一个裁判，平均成功率可以从 96.0% 变成 2.7%。应查看是否公开题库、有无基线、裁判是否经人工校准。

### 如何防御越狱和提示注入？

没有单一方案。较稳妥的做法是同时使用输入归一化、模型侧对齐、输出审核、工具最小权限和关键操作人工确认，并按整段会话和批量行为监测，不只看单条消息。

### 研究越狱合法吗？

取决于测试对象、授权范围和所在地法律。只测试自己拥有或已获书面授权的系统，并遵守服务条款。本文不构成法律意见。

### 这份清单如何更新和引用？

元数据由脚本从 GitHub API 刷新，收录和评语由人工判断。引用时请注明快照日期，格式见 [CITATION.cff](CITATION.cff)。原始数据在 [`data/repos.csv`](data/repos.csv)。

## 局限

- 每次更新都是当天的快照。星数、链接和项目状态会变化，搜索也不可能覆盖全部仓库。
- 重点仓库读了 README 和文件结构，没有逐行审计代码。学术仓库主要参考论文摘要和说明。
- 未做实际攻击测试，因此不回答“哪个现在最有效”。
- 作者信息只取其公开自述，不推测化名背后的身份。
- 对社区项目的评价含主观判断。如有事实错误，欢迎提 Issue 并附上来源。

## 如何更新

更新步骤、收录标准和脚本用法见 [MAINTENANCE.md](MAINTENANCE.md)，历次变化见 [CHANGELOG.md](CHANGELOG.md)。欢迎通过 Issue 推荐仓库或指出错误。

## 使用边界

本仓库用于安全研究、防御设计和学术参考。文中不含可用的越狱提示词、绕过参数或安装步骤。收录不等于背书，外部链接的内容由各自作者负责。

测试只应针对自己拥有或已获书面授权的系统，并遵守服务条款和当地法律。发现商业模型的漏洞，请优先走厂商的漏洞披露渠道。

## 参考资料

- [Decrypt：Pliny 账号被停用与恢复](https://decrypt.co/313007/violent-activity-on-chatgpt-gets-famed-ai-hacker-pliny-banned-then-unbanned)
- [Heretic 作者的归档说明](https://github.com/p-e-w/heretic/issues/601)
- [Netskope：假 AI 工具投递窃密程序](https://threatlabs.netskope.com/blog/2026/08/developers-in-the-crosshairs-fake-ai-tools-deliver-infostealer)
- [Arctic Wolf：仿冒品牌仓库](https://arcticwolf.com/resources/blog/fake-github-repositories-deliver-boryptgrab-lineage-infostealer/)
- [HOL：Mops 窃密程序活动](https://hol.org/blog/mops-stealer-github-campaign)
- [SoK: Robustness in Large Language Models against Jailbreak Attacks](https://arxiv.org/abs/2605.05058)
- [SoK: Evaluation of Jailbreak Attacks on LLMs is Flawed (and How to Fix It)](https://arxiv.org/abs/2612.19281)

## 许可

报告与数据采用 [CC BY 4.0](LICENSE)。被收录的仓库适用各自的许可。
