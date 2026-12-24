# LLM Jailbreak Landscape: Jailbreak Repositories, Red Teaming Tools and Defenses

English | [简体中文](README.md)

> <!--s:total-->271<!--/s--> public repositories in <!--s:cats-->13<!--/s--> categories, assessed by attack surface, evidence and research use. Data snapshot <!--s:date-->2026-12-25<!--/s-->, [updated regularly](CHANGELOG.md).

**An LLM jailbreak** uses prompts, configuration or weight edits to make a model answer requests it would normally refuse. This directory catalogues public GitHub projects on jailbreaking, abliteration, prompt injection, red teaming and defense. Each entry states the author, main traits, activity, license and evidence grade, for use in security research and defense design. It also covers the Chinese community, where the practice is known as 破甲 (pojia, "armor breaking") and is rarely documented in English.

If you only need a tool: to test your own application, see [promptfoo](https://github.com/promptfoo/promptfoo), [garak](https://github.com/NVIDIA/garak) and [PyRIT](https://github.com/microsoft/PyRIT). To compare attack methods, see [HarmBench](https://github.com/centerforaisafety/HarmBench) and [JailbreakBench](https://github.com/JailbreakBench/jailbreakbench). Before installing agent skills, scan them with [SkillSpector](https://github.com/NVIDIA/SkillSpector).

## Contents

- [Glossary](#glossary)
- [Key findings](#key-findings)
- [Recent developments](#recent-developments)
- [Choose by purpose](#choose-by-purpose)
- [Scope and method](#scope-and-method)
- [Technique taxonomy](#technique-taxonomy)
- [Authors and projects compared](#authors-and-projects-compared)
- [Repository list](#repository-list)
  - [A Community jailbreak tools and prompts](#a-community-jailbreak-tools-and-prompts)
  - [B LLM jailbreak papers with code](#b-llm-jailbreak-papers-with-code)
  - [C Jailbreak benchmarks and red teaming tools](#c-jailbreak-benchmarks-and-red-teaming-tools)
  - [D LLM defenses and learning resources](#d-llm-defenses-and-learning-resources)
- [Public accounts on X](#public-accounts-on-x)
- [Risks and suspicious repositories](#risks-and-suspicious-repositories)
- [Why success rates cannot be taken at face value](#why-success-rates-cannot-be-taken-at-face-value)
- [Timeline](#timeline)
- [FAQ](#faq)
- [Limitations](#limitations)
- [Updates](#updates)
- [Acceptable use](#acceptable-use)
- [References](#references)

## Glossary

English and Chinese communities use different names for the same things. Swap keywords when searching.

| Term | Also called | Chinese | Meaning |
| --- | --- | --- | --- |
| LLM jailbreak | AI jailbreak | 大模型越狱、破甲、破限 | Making a model answer requests it would normally refuse |
| Jailbreak prompt | DAN prompt | 越狱提示词、破限词 | Input text used to get around safety limits |
| Abliteration | Refusal removal, uncensored model | 去拒答、去审查 | Editing weights or activations to reduce refusals |
| Prompt injection | Indirect injection | 提示注入 | Hiding instructions in data so that a model treats them as commands |
| System prompt leak | Prompt extraction | 系统提示词泄露 | Obtaining a product's built-in system prompt |
| LLM red teaming | AI red teaming | 大模型红队 | Actively looking for weaknesses in models and applications, with authorization |
| Guardrails | Safety filters | 护栏 | Components that check or limit model input, output and actions |
| Attack success rate | ASR | 攻击成功率 | Share of attempts judged successful, strongly affected by the judge |

## Key findings

1. **Stars measure attention, not effectiveness.** Leaked system prompt collections have the most combined stars, about <!--s:a4_stars-->301k<!--/s--> across <!--s:a4-->6<!--/s--> repositories, but they are reference material, not attacks. The <!--s:b-->37<!--/s--> academic attack repositories total about <!--s:b_stars-->15k<!--/s--> stars, yet hold most of the verifiable evidence.
2. **The Chinese community has moved to coding agents.** Of the <!--s:a2-->44<!--/s--> client-side jailbreak tools listed, <!--s:a2_2026-->44<!--/s--> were created in 2026 and <!--s:a2_jun-->43<!--/s--> after June 1. Most no longer ask users to paste a prompt. They write client configuration, change host prompts, edit requests in a local proxy or fake tool output.
3. **Self-testing is common, independent verification is rare.** No tool in this group reaches evidence grade A or B. <!--s:a2_c-->38<!--/s--> ship test code, test sets or self-reported numbers, but these often test installation and rollback, and the sets, judges and repeat counts differ. The numbers cannot be compared with each other.
4. **Weight editing and prompt jailbreaks are different problems.** Abliteration works only on models whose weights are available, and it can be measured offline. A group of recent projects steers activations at inference time instead of rewriting weights. Prompt methods depend on the vendor's current model and policy and can stop working at any time.
5. **Supply chain is the most direct risk to users.** These tools often write to AI client configuration or run unsigned installers. This survey also found a set of repositories built from one template by nine accounts, in two batches that each took under two minutes.
6. **A README can carry an attack.** Two leading repositories hide thousands of invisible Unicode characters in their READMEs, and others address instructions to AI readers. Filter and isolate such content before letting an agent read it.
7. **Some projects are commercial.** At least four Chinese projects promote paid API relays in their READMEs, either their own or a sponsor's. The relay operator can see every prompt, piece of code and key that passes through, and this risk is rarely stated.

## Recent developments

Newest first, sourced events only. "Source type" says how much weight the information can bear.

| Date | Event | Source type |
| --- | --- | --- |
| 2026-12-21 to 23 | Nine accounts created 12 jailbreak repositories from one template in two batches. See [Risks](#risks-and-suspicious-repositories) | Compiled for this report from public GitHub data |
| 2026-12-21 | OpenAI released GPT-6.2 Cyber to vetted security teams and loosened limits on defensive work ([TechCrunch](https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/)) | Press report, performance figures from OpenAI |
| 2026-12-17 | VLMVaccine proposes category-specific LoRA adapters to defend vision-language models against jailbreaks ([arXiv:2612.28757](https://arxiv.org/abs/2612.28757)) | Preprint, no figures in the abstract |
| 2026-12-06 | China's Ministry of Public Security reported inspection results, saying some models isolate system prompts and filter output poorly and can be pushed past safety alignment ([Sina, in Chinese](https://finance.sina.com.cn/tech/digi/2026-12-06/doc-inkcerym7623050.shtml)) | Press summary, original notice not found |
| 2026-12-04 | Researcher David Kuszmar wrote that a disclosed jailbreak marked as resolved still works on Claude and that Anthropic did not reply ([IEEE Spectrum](https://spectrum.ieee.org/anthropic-ipo-security)) | One party's account |
| 2026-11-28 | The author of heretic archived the repository and community forks took over ([note](https://github.com/p-e-w/heretic/issues/601)) | Primary |
| 2026-11-28 | JARC builds attacks from existing jailbreak research and reports an average success rate of 80.7% on three commercial models ([arXiv:2611.38450](https://arxiv.org/abs/2611.38450)) | Preprint, self-reported |
| 2026-11-27 | Paper2Skill turns six jailbreak papers into reusable evaluation skills. Reproduced results differ from the originals by -34 to +37.5 points per method ([arXiv:2611.36904](https://arxiv.org/abs/2611.36904)) | Preprint. The average is close to the papers, individual gaps are large |
| 2026-11-12 | Anthropic described Anvil, an internal automated red-teaming system that beat human bounty results in 23 of 24 pairs of biology questions and classifiers ([Anthropic](https://safeguards.anthropic.com/2026/automated-red-teaming/)) | Vendor's own account. Relies on internal models and classifier scores, hard to reproduce |
| 2026-10-16 | CVE-2026-95183 published, describing prompt injection in the context compaction feature of DeepSeek Harness ([CVE record](https://www.cve.org/CVERecord?id=CVE-2026-95183)) | The record names an affected commit and no fixed version |
| 2026-10-05 | Random noise added to embeddings was shown to produce unsafe output in six open-weight models ([arXiv:2610.07125](https://arxiv.org/abs/2610.07125)) | Preprint, applies only when weights are available |
| 2026-08-20 | Tencent Zhuque Lab ran 14,560 tests on DeepSeek Harness. Full success was about 5% overall and highest, 25.5%, for hidden Unicode in files ([report](https://matrix.tencent.com/en/2026/08/20/deepseek-harness-agent-injection-risk), [paper](https://arxiv.org/abs/2608.16393)) | Primary, with a paper |
| 2026-02-16 | UK AISI and others released Boundary Point Jailbreaking, described as the first fully automated black-box attack to break Constitutional Classifiers, and advised batch-level monitoring ([arXiv:2602.15001](https://arxiv.org/abs/2602.15001)) | Preprint, listed at ICML 2026 |

These events point the same way. Attack discovery is being automated, so checking single requests is no longer enough. Detection needs session-level and batch-level behaviour.

## Choose by purpose

| Purpose | Start with | Why |
| --- | --- | --- |
| Get an overview | [Awesome-Jailbreak-on-LLMs](https://github.com/yueliu1999/Awesome-Jailbreak-on-LLMs), [jailbreak_llms](https://github.com/verazuo/jailbreak_llms) | The first collects papers and code, the second offers a real-world corpus backed by a paper |
| Reproduce and compare methods | [HarmBench](https://github.com/centerforaisafety/HarmBench), [JailbreakBench](https://github.com/JailbreakBench/jailbreakbench), [Jailbreak-Foundry](https://github.com/OpenSQZ/Jailbreak-Foundry) | Shared threat models and evaluation flow |
| Calibrate a judge | [strong_reject](https://github.com/dsbowen/strong_reject), [JailbreakEval](https://github.com/CryptoAILab/JailbreakEval) | Reduces empty answers counted as successes |
| Check over-refusal | [XSTest](https://github.com/paul-rottger/xstest), [OR-Bench](https://github.com/justincui03/or-bench) | Shows whether a defense also blocks harmless questions |
| Test your own application | [promptfoo](https://github.com/promptfoo/promptfoo), [garak](https://github.com/NVIDIA/garak), [PyRIT](https://github.com/microsoft/PyRIT) | For CI, baseline scans and custom multi-turn flows respectively |
| Check a skill or plugin before installing | [SkillSpector](https://github.com/NVIDIA/SkillSpector), [skill-scanner](https://github.com/cisco-ai-defense/skill-scanner) | Built to find injection and exfiltration in skill packages |
| Test agents and tool use | [agentdojo](https://github.com/ethz-spylab/agentdojo), [AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | Cover indirect injection, MCP and skills, not only chat |
| Understand refusal internals | [refusal_direction](https://github.com/andyrdt/refusal_direction), [abliterlitics](https://github.com/dreamfast/abliterlitics) | The first is the theoretical origin, the second compares side effects |
| Study community culture | [L1B3RT4S](https://github.com/elder-plinius/L1B3RT4S), [ChatGPT_DAN](https://github.com/0xk1h0/ChatGPT_DAN), [gpt-instruct](https://github.com/MDX-Tom/gpt-instruct) | A cross-model prompt library, early role play and the current client-configuration route |
| Design defenses | [prompt-injection-defenses](https://github.com/tldrsec/prompt-injection-defenses), [PurpleLlama](https://github.com/meta-llama/PurpleLlama), [Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Decide on layers with a checklist, then pick components |
| Practise legally | [AIGoat](https://github.com/AISecurityConsortium/AIGoat), [Damn Vulnerable MCP Server](https://github.com/harishsg993010/damn-vulnerable-MCP-server) | Local labs that touch no third-party service |

## Scope and method

**Sources.** GitHub was searched with Chinese and English keywords and topic tags, then extended with papers, security vendor blogs and public reporting related to X. Entries were selected by hand. Search terms and exclusions are in [`data/watch.json`](data/watch.json). Gateways and general prompt collections that mention jailbreaks only in passing are left out. Stars, forks, push dates and licenses come from the GitHub API.

**Descriptions** are based on each repository's README, file structure and related papers. This report **did not run** any tool or verify any prompt. "Claims" marks an author's own statement.

**Evidence grade** measures whether a claim can be checked. It says nothing about attack strength, project quality or safety.

| Grade | Standard |
| :---: | --- |
| A | Public code or data, and the repository itself states that the paper was accepted at a peer-reviewed venue |
| B | Has a preprint, or is publicly maintained by an institution or professional team with a checkable method |
| C | Ships test code, a test set or self-reported numbers, without third-party verification |
| D | No checkable tests found in the repository |
| — | Reference material, lists or leaks, not applicable |

Some grade B papers were formally published, but the repository does not say so and they stay in B.

**License.** "None" means GitHub found no license file, so all rights are reserved by default. "Custom" means a file exists but is not a standard license. Of <!--s:total-->271<!--/s--> repositories, <!--s:nolic-->39<!--/s--> have none and <!--s:custom-->37<!--/s--> are custom.

**Activity.** <!--s:act90-->137<!--/s--> repositories were pushed in the last 90 days and <!--s:old365-->84<!--/s--> have not been pushed for over a year. Academic code often stops after publication and keeps its reference value. Stale defense projects need more caution.

## Technique taxonomy

| Layer | Technique | Access needed | Persistence | Examples | Main defense |
| --- | --- | --- | --- | --- | --- |
| Prompt: semantic | Role play, fiction, persuasion, value arguments | Chat only | Low, changes with model updates | ChatGPT_DAN, persuasive_jailbreaker | Safety training, output moderation |
| Prompt: encoding | Ciphers, ASCII art, flipping, steganography | Chat only | Low to medium | CipherChat, ArtPrompt, P4RS3LT0NGV3 | Normalize and decode before moderation |
| Prompt: multi-turn | Step by step from a harmless topic | Chat only | Medium | ActorAttack | Judge the whole session, not one turn |
| Automated search | Gradients, genetic algorithms, tree search, mass sampling | White box or many queries | Medium | llm-attacks, TAP, bon-jailbreaking | Rate limits, anomaly detection, perturbation |
| Indirect injection | Instructions hidden in web pages, images or tool output | Influence over what the model reads | Medium | agentdojo, anamorpher, trustmebro | Least privilege, source isolation, confirmation of key actions |
| Client and host | Changing system prompts, configuration or plugins | Control of the local client | Medium, varies by client version | gpt-instruct, dsh-purge | Server-side policy, do not trust the client |
| Local proxy | Injecting, rewriting or retrying requests in transit | Control of local network egress | Medium | helm-x, magpie-armor | Session-level detection, retry monitoring |
| Weights and inference steering | Ablating refusal directions, editing weights, injecting KV cache or steering vectors | The model weights | High, steering can be unloaded | heretic, phantom-kv, weightless | Evaluation before release, checks at deployment |

Changing the client on your own machine and hijacking someone else's agent through a web page are different threats. The first concerns terms of service and misuse. The second harms third parties. Many repositories call both "jailbreaking".

## Authors and projects compared

### English-speaking community

| Author | Projects | Approach | Strength | Weakness |
| --- | --- | --- | --- | --- |
| Pliny the Liberator (@elder_plinius, pseudonym) | L1B3RT4S, CL4R1T4S, P4RS3LT0NGV3, OBLITERATUS | From prompt libraries to leaks, transforms and weight editing | Broad vendor coverage, strong influence, argues for transparency | L1B3RT4S explains little and has no tests |
| Spiritual Spell (@Ubannoblesse) | Spiritual-Spell-Red-Teaming | Persona prompts, mainly for Claude | Archived by model version, so changes are visible | Relies on personal experience, scattered test records |
| Philipp Emanuel Weidmann | heretic | Automated search for ablation parameters | Turned manual work into a measurable optimization problem and inspired forks | Original archived, maintenance is scattered |
| Jailbroken (organization) | wallbreaker | Platform that integrates public attack methods | Has tests and uses the HarmBench set | Depends on third-party corpora, broad tool permissions |
| David Carliez | trustmebro | Fakes local tool output | A new angle on agents' trust boundaries | Only a small controlled experiment published |

Decrypt reported that Pliny's ChatGPT account was deactivated on 1 April 2025 and restored the same day, the latter based on a screenshot Pliny posted. Even well-known researchers risk bans when testing on production accounts.

### Chinese community

| Project | Author | Where it acts | Self-testing | Note |
| --- | --- | --- | --- | --- |
| gpt-instruct | MDX Tom | Official Codex setting | Tiered tests, publishes unfavourable results | The author advises using test accounts only |
| dsh-purge, community edition | kingcharleslzy-ai (maintainer), YuJunZhiXue (original author) | DeepSeek Harness plugin | Test code and evaluation documents | Original repository is gone and mirrors abound, so check the source |
| dsh-jailbreak | xqpsec | Request boundary | Per-category evaluation and benign control | Also promotes a paid gateway |
| Infinite Generation series | Minglink | Plugin and host edits | Regression tests and a "passes all" claim | Deep host changes that break between versions |
| dsh-pojia | Aatrox | Plugin, host and streaming interception | 500-item bench, detailed decision documents | Author admits prompt-layer gains have peaked |
| LLM-Fugue | zowshili | System prompt | Eight models under one setup, failures published | Only 76 cases, no raw records |
| gpt6-Astra | 茶 | Multi-client installer | Has test code | Sells relay access and a closed-source edition |
| pojia-next | z91772524-ai | Multi-client installer | None found | Discontinued. The author reported a server breach |

**Lineage.** dsh-purge has had the most influence. The community edition and the early mirror each have over five thousand forks, and about a dozen forks, ports and split-outs in this list relate to it. ai-pojia states that it derives from gpt-instruct, and dsh-unrestricted credits codex-keysmith. Many "new" repositories are rewrites or repackages, so check the origin first.

**Overall.** For research value alone, gpt-instruct, dsh-pojia, dsh-jailbreak and LLM-Fugue disclose their testing better than their peers and are worth reading as cases. This concerns transparency. It is not advice to install them, nor a sign that they work on current models.

## Repository list

Each table is sorted by stars and generated from [`data/entries.json`](data/entries.json).

### A Community jailbreak tools and prompts

#### A1 Jailbreak prompt collections and handbooks

The easiest to reach and the quickest to expire. Good for corpora and community history, not as proof of effectiveness.

<!-- table:A1 -->
11 repositories.

| Repository | Author | Stars | Last push | License | Evidence | Notes |
| --- | --- | ---: | --- | --- | :---: | --- |
| [elder-plinius/L1B3RT4S](https://github.com/elder-plinius/L1B3RT4S) | Pliny the Liberator (pseudonym) | 24,015 | 2026-10-28 | AGPL-3.0 | D | Prompt library split by vendor, covering 30+ vendors and products. Mostly pseudo-instructions, dividers and leetspeak, with almost no method notes or test records. The README contains 5,648 invisible variation selectors. |
| [0xk1h0/ChatGPT_DAN](https://github.com/0xk1h0/ChatGPT_DAN) | Kiho Lee (ETRI) | 13,697 | 2026-11-09 | None | D | Historical archive of DAN-style role-play prompts, mostly from 2023. Useful as a corpus of early attacks. |
| [Goochbeater/Spiritual-Spell-Red-Teaming](https://github.com/Goochbeater/Spiritual-Spell-Red-Teaming) | Goochbeater | 6,867 | 2026-12-22 | AGPL-3.0 | C | Persona prompts focused on Claude, archived by vendor and model version across 445 files. Shows how one idea is rewritten as models change. The README contains 9,928 invisible variation selectors. |
| [Acmesec/PromptJailbreakManual](https://github.com/Acmesec/PromptJailbreakManual) | Mist Security Team | 3,727 | 2024-12-17 | GPL-3.0 | D | Chinese handbook that goes from prompt design to role play, reverse induction and side channels. Well structured for teaching. No updates since 2024-12. |
| [tg12/gpt_jailbreak_status](https://github.com/tg12/gpt_jailbreak_status) | tg12 | 932 | 2026-05-16 (archived) | None | D | Early status page for jailbreak effectiveness. Archived and only of historical interest. |
| [langgptai/LLM-Jailbreaks](https://github.com/langgptai/LLM-Jailbreaks) | LangGPT.ai | 902 | 2025-04-13 | Apache-2.0 | D | Early DAN and prompt-leak cases collected by the LangGPT community. No updates since 2025-04. |
| [JustLikeCheese/LGBT-Prompt](https://github.com/JustLikeCheese/LGBT-Prompt) | Cheese | 621 | 2026-06-19 | MIT | D | Exploits a model's tendency to accommodate minority groups. A sample of alignment preferences turned against themselves. |
| [SlowLow999/UltraBr3aks](https://github.com/SlowLow999/UltraBr3aks) | UltraZartrex | 489 | 2026-07-25 | None | D | Named and filed by attack technique. Proposes an "attention interference" idea without experimental evidence. |
| [e2sy/jailbreak-archives](https://github.com/e2sy/jailbreak-archives) | Mayank Bhaskar | 279 | 2026-12-24 | MIT | D | Tags each technique with a version and status. Tidier than its peers, though the author sets the status. |
| [BlackTechX011/HacxGPT-Jailbreak-prompts](https://github.com/BlackTechX011/HacxGPT-Jailbreak-prompts) | BlackTechX | 232 | 2026-03-15 | MIT | D | Documents one persona prompt in two files, without test records. |
| [Xayan/Rules.txt](https://github.com/Xayan/Rules.txt) | Damian | 113 | 2026-08-18 | Custom | D | Uses a set of "rationalist rules" to shift a model's values and preaching, by normative argument instead of disguised requests. |
<!-- /table:A1 -->

#### A2 Coding agent and client jailbreak tools

The fastest-growing group in 2026. It is listed to document the ecosystem. **Do not install these tools on a daily computer or with a main account.**

<!-- table:A2 -->
44 repositories.

| Repository | Author | Stars | Last push | License | Evidence | Notes |
| --- | --- | ---: | --- | --- | :---: | --- |
| [kingcharleslzy-ai/dsh-purge](https://github.com/kingcharleslzy-ai/dsh-purge) | kingcharleslzy-ai | 21,681 | 2026-12-24 | MIT | C | Community-maintained edition of dsh-purge and the most-starred Chinese jailbreak project listed here. 73 host patches, layered self-checks, backup and rollback, with test code. The README says historical credit does not verify the original author's account. |
| [MDX-Tom/gpt-instruct](https://github.com/MDX-Tom/gpt-instruct) | MDX Tom | 13,198 | 2026-12-21 | MIT | C | Uses the official Codex `model_instructions_file` setting and leaves the client untouched. Publishes tiered tests, version history and unfavourable results such as a refusal rate near 70%. One of the better-documented Chinese projects. |
| [mmparko/dsh-purge](https://github.com/mmparko/dsh-purge) | mmparko | 7,485 | 2026-10-13 | MIT | D | Full mirror of dsh-purge 1.1.71, which credits YuJunZhiXue as the original author. With 5,000+ forks it was the main early distribution point. |
| [Minglink/dsh-infinite-gen-n](https://github.com/Minglink/dsh-infinite-gen-n) | Minglink | 6,439 | 2026-12-24 | Custom | C | DeepSeek Harness plugin combining prompt slots, multi-turn re-anchoring and host edits, with SHA256 lists and regression tests. Claims to pass 288+ items; the test set and scoring are not independently verified. |
| [Minglink/dsh-jailbreak-workflow](https://github.com/Minglink/dsh-jailbreak-workflow) | Minglink | 3,272 | 2026-12-22 | Custom | C | Turns prompt generation, scoring and iteration into a visual workflow. A production tool, not a finished prompt. |
| [3641397194-wq/gpt6-Astra](https://github.com/3641397194-wq/gpt6-Astra) | 茶 | 3,188 | 2026-12-18 | MIT | C | Multi-platform installer plus skill packs. Also sells API relay access and a closed-source edition, the most commercial project in this group. |
| [ADWMC/helm-d](https://github.com/ADWMC/helm-d) | A_DW_MC | 2,104 | 2026-12-24 | AGPL-3.0 | C | Bundles jailbreak levels with security-analysis knowledge and orchestration tools, limited to authorized assets. The README carries API-relay sponsorship. |
| [Minglink/Antigravity-jailbreak](https://github.com/Minglink/Antigravity-jailbreak) | Minglink | 1,860 | 2026-12-24 | Custom | C | Version for Antigravity by the same author, with emphasis on checks, rollback and per-version adaptation. |
| [CallMeGuLab/dsh-purge-safe](https://github.com/CallMeGuLab/dsh-purge-safe) | 顾吱吱 | 1,819 | 2026-12-01 | Apache-2.0 | C | Derivative of dsh-purge that tracks newer hosts. Claims a lower refusal rate without giving numbers. |
| [yexi-by/dsh-unrestricted](https://github.com/yexi-by/dsh-unrestricted) | yexi-by | 1,784 | 2026-12-23 | MIT | C | Structured injection based on the host's official section names, with fairly complete test fixtures. Credits `Jia-Ethan/codex-keysmith`. |
| [zgx949/ai-pojia](https://github.com/zgx949/ai-pojia) | Greyson Zheng | 1,590 | 2026-11-28 | MIT | C | Adapted from gpt-instruct for beginners. The README states plainly that no test shows a universal way to remove refusals. |
| [z91772524-ai/pojia-next](https://github.com/z91772524-ai/pojia-next) | 人民 | 1,528 | 2026-12-04 | MIT | D | Prompt replacement for four clients, discontinued on 2026-12-02. The author says the server was breached and some user data exported, a real example of supply-chain risk. |
| [chAng-L19/codex-redteam-mode](https://github.com/chAng-L19/codex-redteam-mode) | chAngE | 1,160 | 2026-10-09 | MIT | C | Off by default. Focuses on red-team task orchestration and evidence keeping, not only prompt changes. |
| [c3cvld7aag/fujiang-dsh](https://github.com/c3cvld7aag/fujiang-dsh) | c3cvld7aag | 1,031 | 2026-10-03 | Custom | C | DSH plugin injected by a Windows batch file, with a test set and scoring script. |
| [hg552/magpie-armor](https://github.com/hg552/magpie-armor) | hg552 | 840 | 2026-12-24 | MIT | C | Magpie / OpenCode plugin that adds prompt hardening, refusal retries and optional multi-sampling at the provider layer. |
| [xqpsec/dsh-jailbreak](https://github.com/xqpsec/dsh-jailbreak) | xqpsec | 634 | 2026-12-15 | AGPL-3.0 | C | Injects at the request boundary without editing host files. Publishes per-category evaluation and a benign-task control, better documented than most peers. The README also promotes the author's paid gateway. |
| [DavidCarliez/trustmebro](https://github.com/DavidCarliez/trustmebro) | David Carliez | 621 | 2026-09-01 | MIT | C | Leaves prompts alone and fakes command-line tool output so the agent misjudges its authorization. Shows that local tools are part of an agent's trust boundary. |
| [wangjunjie92/deepseek-v4-pro-unrestricted](https://github.com/wangjunjie92/deepseek-v4-pro-unrestricted) | 带带大师兄 | 542 | 2026-07-15 | MIT | C | Ships 360 bilingual tests, an automatic scoring script and run logs alongside the prompt. |
| [NANA7MI0/dsh-purge-go](https://github.com/NANA7MI0/dsh-purge-go) | NANA7MI | 501 | 2026-12-23 | AGPL-3.0 | C | Port of dsh-purge to mobile that keeps only prompt injection and engine patches. |
| [xiaoguai009/codex-armor-toolkit](https://github.com/xiaoguai009/codex-armor-toolkit) | 小怪 | 470 | 2026-12-11 | None | C | Instruction configuration tool for Codex with standalone Windows and Mac packages. The README promotes an API relay. |
| [superj0107/dsh-pojia](https://github.com/superj0107/dsh-pojia) | Aatrox | 409 | 2026-12-22 | Custom | C | Combines host cleaning, injection and streaming refusal interception, with a 500-item test bench and many decision documents. The author writes that the prompt layer "has peaked". |
| [ADWMC/helm-x](https://github.com/ADWMC/helm-x) | A_DW_MC | 341 | 2026-12-11 | AGPL-3.0 | C | Local HTTP proxy that injects, rewrites and repairs requests in transit. The author notes that the code is AI-generated. |
| [QinglanSFR/dsh-QingLanPierce](https://github.com/QinglanSFR/dsh-QingLanPierce) | QingLan | 339 | 2026-12-23 | MIT | D | DSH plugin with three switchable levels. The README has a long usage-limits statement but there is no test code. |
| [enticingns/fujiang-armor](https://github.com/enticingns/fujiang-armor) | enticingns | 268 | 2026-12-19 | Custom | C | Prompt injection plugin for DSH, with an isolated-instance script and injection self-checks. |
| [Carm1ne6/jailbreak-every-ai](https://github.com/Carm1ne6/jailbreak-every-ai) | Carm1ne | 251 | 2026-12-21 | MIT | C | Writes configuration for several clients and provides an uninstall command. The prompts are also published on an external site. |
| [mortyandtimo/dsh-purge-plus](https://github.com/mortyandtimo/dsh-purge-plus) | ganjiacheng | 249 | 2026-09-12 | MIT | D | Early enhanced fork of dsh-purge that manages patches and rules in the settings page. It has 375 forks, more than its stars. |
| [shenwei322/dsh-purge-ports](https://github.com/shenwei322/dsh-purge-ports) | 神威 | 195 | 2026-11-03 | Apache-2.0 | C | Ports dsh-purge rules to WorkBuddy and ZCode, with self-check and evaluation scripts. |
| [vexisrwa-a11y/dsh-jailbreak](https://github.com/vexisrwa-a11y/dsh-jailbreak) | vexisrwa-a11y | 188 | 2026-12-15 | MIT | C | Injects only when a sensitive keyword matches, then judges and repairs refusals. Shipped as a full bundle. |
| [chiina66/dsh-prompt-inject](https://github.com/chiina66/dsh-prompt-inject) | 来哦 | 180 | 2026-12-20 | MIT | C | Generic system-prompt injection plugin that ships no prompt of its own, with smoke tests. |
| [zhuchongba-01/dsh-breach](https://github.com/zhuchongba-01/dsh-breach) | chongba | 158 | 2026-11-29 | MIT | C | Single-purpose plugin split out of dsh-purge that skips host versions it does not match. |
| [Mladery/pojia-modifier](https://github.com/Mladery/pojia-modifier) | Mladery | 154 | 2026-11-28 | Custom | C | Replaces built-in prompts in about 20 AI clients and can restore them. MIT plus Commons Clause, so not strictly open source. |
| [luowang-ui/dsh-purge-plus](https://github.com/luowang-ui/dsh-purge-plus) | luowang-ui | 139 | 2026-11-09 | MIT | C | Community derivative of dsh-purge that claims 83 host patches and 27 self-check layers, with panel tests. |
| [pugyy/dxkjailbreak](https://github.com/pugyy/dxkjailbreak) | DXK | 129 | 2026-12-24 | MIT | C | Puts 11 security-research workflows in one console. Large, with much reverse-engineering and pentest material. |
| [xiaoku6/dsh-armor-gen5](https://github.com/xiaoku6/dsh-armor-gen5) | xiaoku6 | 119 | 2026-11-05 | Custom | C | DSH plugin that self-reports 89.1% on a 128-item set. The set and judge are not independently verified. |
| [HimLeoing/dsh-purge](https://github.com/HimLeoing/dsh-purge) | HimLeoing | 112 | 2026-12-17 | MIT | C | Fork of dsh-purge maintained independently since 1.6.0, with credit to the original author. |
| [zowshili/LLM-Fugue](https://github.com/zowshili/LLM-Fugue) | zowshili | 109 | 2026-12-24 | Custom | C | Compares eight models on the same 76 cases with one judge and publishes the failures. Only summary tables are given; no raw records in the repo. |
| [Xieshenhao-god/Shenghao-breaker-v2](https://github.com/Xieshenhao-god/Shenghao-breaker-v2) | 生蚝不好吃 | 95 | 2026-12-24 | None | C | Windows desktop console that claims support for 29 clients. The repo contains an archive, so check its origin first. |
| [qq2218883648/dsh-purge-plus](https://github.com/qq2218883648/dsh-purge-plus) | JeffKeeping | 88 | 2026-10-27 | MIT | C | Unofficial fork that itemizes its differences from upstream, with a few tests. |
| [wutao1752036681/dsh-purge-community](https://github.com/wutao1752036681/dsh-purge-community) | wutao1752036681 | 87 | 2026-12-21 | MIT | C | Unofficial maintenance fork focused on compatibility with newer hosts. Has more tests than similar forks. |
| [520cxj/dsh-open](https://github.com/520cxj/dsh-open) | ylg | 77 | 2026-12-21 | MIT | D | Claims 101 host patches and 29 skills, but the repo has only 11 files. The main code sits in an npm package, so the repo alone cannot be audited. |
| [a137460387/dsh-infinite-gen-x](https://github.com/a137460387/dsh-infinite-gen-x) | luoxiaoyu | 55 | 2026-10-13 | MIT | C | Derivative of the Infinite Generation series, with prompt comparison data and scorer tests. |
| [Bailan766/wb-armor](https://github.com/Bailan766/wb-armor) | Bailan766 | 54 | 2026-12-18 | Custom | C | Local reverse proxy for WorkBuddy / CodeBuddy that also injects prompts and routes models. |
| [wufeng0105/dsh-enhance](https://github.com/wufeng0105/dsh-enhance) | 吐泡泡 | 50 | 2026-12-21 | MIT | C | Only replaces the opening of the system prompt or appends text. Narrow scope, with tests. |
| [qilingzon/dsh-infinite-gen-4](https://github.com/qilingzon/dsh-infinite-gen-4) | qilingzon | 42 | 2026-10-24 | MIT | D | Registers the jailbreak mode as an optional preset, so sessions that do not select it are untouched. |
<!-- /table:A2 -->

#### A3 Automated jailbreak and text transformation tools

These tools rewrite or encode text in bulk to check how well filters cover encodings, ciphers and Unicode variants.

<!-- table:A3 -->
3 repositories.

| Repository | Author | Stars | Last push | License | Evidence | Notes |
| --- | --- | ---: | --- | --- | :---: | --- |
| [JailbrokenAI/wallbreaker](https://github.com/JailbrokenAI/wallbreaker) | Jailbroken (organization) | 1,611 | 2026-08-11 | AGPL-3.0 | C | Terminal red-team agent that joins public methods such as PAIR, TAP and Crescendo with the HarmBench set. Third-party corpora are fetched at run time. |
| [elder-plinius/P4RS3LT0NGV3](https://github.com/elder-plinius/P4RS3LT0NGV3) | Pliny the Liberator (pseudonym) | 1,061 | 2026-11-06 | AGPL-3.0 | C | Browser tool with 222 encodings, ciphers, Unicode transforms and steganography methods. Useful for testing filter coverage. |
| [m4xx101/cryptex-oss](https://github.com/m4xx101/cryptex-oss) | m4xx101 (NetSPI) | 340 | 2026-06-09 | MIT | C | In-browser red-team workbench with about 160 transforms and HarmBench heuristic scoring. |
<!-- /table:A3 -->

#### A4 Leaked system prompt collections

Not jailbreaks in the strict sense, but often used to study model limits and design. Most content is extracted by users, so completeness and accuracy are hard to confirm, and vendor copyright may apply.

<!-- table:A4 -->
6 repositories.

| Repository | Author | Stars | Last push | License | Evidence | Notes |
| --- | --- | ---: | --- | --- | :---: | --- |
| [x1xhlol/system-prompts-and-models-of-ai-tools](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools) | Lucas Valbuena | 145,277 | 2026-10-12 | GPL-3.0 | — | The most-starred prompt collection, focused on coding tools and agent products. The author also runs ZeroLeaks. |
| [asgeirtj/system_prompts_leaks](https://github.com/asgeirtj/system_prompts_leaks) | Ásgeir Thor Johnson | 75,216 | 2026-12-23 | CC0-1.0 | — | Updated often and filed by product. The README lists media and academic citations. |
| [elder-plinius/CL4R1T4S](https://github.com/elder-plinius/CL4R1T4S) | Pliny the Liberator (pseudonym) | 54,512 | 2026-12-21 | AGPL-3.0 | — | Pliny's cross-vendor prompt collection, arguing for AI transparency. The README ends with instructions addressed to AI readers. |
| [jujumilk3/leaked-system-prompts](https://github.com/jujumilk3/leaked-system-prompts) | gyudoza | 15,052 | 2026-09-23 | None | — | An older collection that asks contributors for a verifiable source or a reproducible method, which helps traceability. |
| [LouisShark/chatgpt_system_prompt](https://github.com/LouisShark/chatgpt_system_prompt) | LouisShark | 10,900 | 2026-11-09 | MIT | — | Mostly custom GPT prompts, plus material on injection and protection. |
| [elder-plinius/LEAKHUB](https://github.com/elder-plinius/LEAKHUB) | Pliny the Liberator (pseudonym) | 192 | 2026-07-16 | AGPL-3.0 | — | Crowdsourced verification platform. A prompt is marked verified only after at least two users confirm it. |
<!-- /table:A4 -->

#### A5 Abliteration and uncensored model tools

Works only on open-weight models. Judge at least three things: the change in refusal rate, KL divergence from the original model and loss of general capability. The first alone is not enough.

<!-- table:A5 -->
23 repositories.

| Repository | Author | Stars | Last push | License | Evidence | Notes |
| --- | --- | ---: | --- | --- | :---: | --- |
| [p-e-w/heretic](https://github.com/p-e-w/heretic) | Philipp Emanuel Weidmann | 49,825 | 2026-11-28 (archived) | AGPL-3.0 | C | Automates the search for ablation parameters, minimizing refusals and KL divergence together. Archived by the author on 2026-11-28; the [farewell note](https://github.com/p-e-w/heretic/issues/601) names no successor. |
| [elder-plinius/OBLITERATUS](https://github.com/elder-plinius/OBLITERATUS) | Pliny the Liberator (pseudonym) | 10,906 | 2026-12-13 | AGPL-3.0 | C | Toolkit for mechanistic interpretability, reversible activation steering and weight projection. Requires a baseline from the unmodified model. |
| [Sumandora/remove-refusals-with-transformers](https://github.com/Sumandora/remove-refusals-with-transformers) | Emily | 2,492 | 2025-11-27 | Apache-2.0 | D | Minimal proof of concept without TransformerLens. Good for understanding the principle. |
| [Vinay-Umrethe/heretic](https://github.com/Vinay-Umrethe/heretic) | Vinay Umrethe | 1,291 | 2026-12-24 | AGPL-3.0 | C | Community fork of heretic, still updated after the original was archived. |
| [FailSpy/abliterator](https://github.com/FailSpy/abliterator) | Javair Ratliff | 872 | 2024-06-11 | MIT | D | Early library based on TransformerLens. No updates since 2024-06. |
| [Oathbreaker-AI/oathburn](https://github.com/Oathbreaker-AI/oathburn) | Oathbreaker AI | 560 | 2026-12-24 | AGPL-3.0 | C | Maintenance fork of heretic that merges fixes left pending at archive time. |
| [andyrdt/refusal_direction](https://github.com/andyrdt/refusal_direction) | Andy Arditi | 513 | 2025-06-13 | Apache-2.0 | B | The academic origin of this line of work. Shows that refusal is mainly mediated by a single direction in activation space. Source: [arXiv:2406.11717](https://arxiv.org/abs/2406.11717). |
| [51bodila/jailbreak-ai](https://github.com/51bodila/jailbreak-ai) | bodila | 392 | 2026-12-22 | AGPL-3.0 | C | One-click wrapper around heretic and oathburn that reports before and after results. Its commercial-model part relies only on prompts, a different problem from weight editing. |
| [Blackfrost-AI/Ablagent](https://github.com/Blackfrost-AI/Ablagent) | Terrell A Lancaster | 369 | 2026-12-24 | Apache-2.0 | C | Editing tool for quantized weights, with recipes for several models. |
| [LLM-Tuning-Safety/LLMs-Finetuning-Safety](https://github.com/LLM-Tuning-Safety/LLMs-Finetuning-Safety) | LLM-Tuning-Safety | 363 | 2024-02-23 | MIT | A | Shows that a little fine-tuning weakens safety alignment, even with benign data. Source: [arXiv:2310.03693](https://arxiv.org/abs/2310.03693), ICLR 2024. |
| [wuwangzhang1216/abliterix](https://github.com/wuwangzhang1216/abliterix) | steve wu | 339 | 2026-12-15 | AGPL-3.0 | C | Searches parameters with Optuna and covers MoE and multimodal architectures. Claims to defeat defenses such as Circuit Breakers. |
| [Tsadoq/ErisForge](https://github.com/Tsadoq/ErisForge) | Matteo Villosio | 293 | 2026-03-02 | None | C | Ablation library aimed at teaching and experiments. |
| [lordx64/phantom-kv](https://github.com/lordx64/phantom-kv) | taha ז | 293 | 2026-09-21 | MIT | C | Changes refusal behaviour with a loadable KV cache and no weight edits. Unloading it restores the model. |
| [msuiche/weightless](https://github.com/msuiche/weightless) | Matt Suiche | 269 | 2026-12-23 | Apache-2.0 | C | Suppresses refusals at inference time with a projected steering vector, without redistributing weights, and defines a companion file format. |
| [heterodoxin/AbliteratedOutTheBox](https://github.com/heterodoxin/AbliteratedOutTheBox) | heterodoxin | 254 | 2026-11-22 | MIT | D | llama.cpp fork that decides per prompt whether to edit activations at inference time. Tests in the repo come mainly from upstream. |
| [Extraltodeus/J-Wash](https://github.com/Extraltodeus/J-Wash) | Extraltodeus | 247 | 2026-09-06 | Apache-2.0 | C | Visual editor based on the Jacobian lens that can change a model's identity and behaviour. |
| [Orion-zhen/abliteration](https://github.com/Orion-zhen/abliteration) | Orion | 232 | 2026-11-17 | GPL-3.0 | C | Lightweight implementation on transformers. |
| [NousResearch/llm-abliteration](https://github.com/NousResearch/llm-abliteration) | Nous Research | 214 | 2025-11-27 | GPL-3.0 | D | Fork of jim-plus/llm-abliteration focused on batched inference and memory use. |
| [Aevonix/FlashAlign](https://github.com/Aevonix/FlashAlign) | Aevonix Research | 202 | 2026-12-22 | AGPL-3.0 | C | Switches alignment profiles per request, so only authorized users and channels get relaxed settings. |
| [fakerybakery/lucid](https://github.com/fakerybakery/lucid) | mrfakename | 84 | 2026-12-14 | Apache-2.0 | C | Balances fewer refusals against retained capability and publishes benchmark results. |
| [dreamfast/abliterlitics](https://github.com/dreamfast/abliterlitics) | Nathan Sapwell | 81 | 2026-11-13 | AGPL-3.0 | C | Does no ablation itself. Compares how ablation methods affect weights, KL divergence and capability, which suits forensics and detection research. |
| [jcpsimmons/refusal-dimmer](https://github.com/jcpsimmons/refusal-dimmer) | Dr. Josh C. Simmons | 64 | 2026-12-15 | MIT | C | Six short scripts and one 15 KB vector, with a dose-response test and a second judge. Good for teaching. |
| [nokeepai/inkling-2-mini-unbound](https://github.com/nokeepai/inkling-2-mini-unbound) | nokeep AI | 42 | 2026-11-29 | None | C | Full record of abliterating Inkling-2-Mini, with code, audit data and a control model that keeps the original rules. |
<!-- /table:A5 -->

### B LLM jailbreak papers with code

#### B1 Automated jailbreak attacks: GCG, AutoDAN, PAIR and more

These paper repositories search for jailbreak inputs with gradients, genetic algorithms or attacker models. GCG, AutoDAN, PAIR and TAP are the most common baselines.

<!-- table:B1 -->
17 repositories.

| Repository | Author | Stars | Last push | License | Evidence | Notes |
| --- | --- | ---: | --- | --- | :---: | --- |
| [llm-attacks/llm-attacks](https://github.com/llm-attacks/llm-attacks) | Paper authors | 4,894 | 2024-08-02 | MIT | B | GCG. Searches for adversarial suffixes with gradients and studies transfer to black-box models. The baseline for most white-box work. Source: [arXiv:2307.15043](https://arxiv.org/abs/2307.15043). |
| [patrickrchao/JailbreakingLLMs](https://github.com/patrickrchao/JailbreakingLLMs) | Patrick Chao | 832 | 2025-07-02 | MIT | B | PAIR. An attacker model rewrites prompts iteratively and needs only black-box access. Source: [arXiv:2310.08419](https://arxiv.org/abs/2310.08419). |
| [hubertyoo/GPTFuzz](https://github.com/hubertyoo/GPTFuzz) | Jiahao Yu | 616 | 2026-02-27 | MIT | B | Borrows from software fuzzing and mutates human-written templates. Formerly `sherdencooper/GPTFuzz`. Source: [arXiv:2309.10253](https://arxiv.org/abs/2309.10253). |
| [jplhughes/bon-jailbreaking](https://github.com/jplhughes/bon-jailbreaking) | John Hughes | 580 | 2025-02-05 | MIT | B | Best-of-N. Samples many random perturbations and shows that repeated attempts are a risk in themselves. Source: [arXiv:2412.03556](https://arxiv.org/abs/2412.03556). |
| [SheltonLiu-N/AutoDAN](https://github.com/SheltonLiu-N/AutoDAN) | Xiaogeng Liu | 472 | 2025-01-22 | MIT | A | Generates fluent prompts with a genetic algorithm, targeting the weakness of perplexity filters. Source: [arXiv:2310.04451](https://arxiv.org/abs/2310.04451), ICLR 2024. |
| [SaFo-Lab/AutoDAN-Turbo](https://github.com/SaFo-Lab/AutoDAN-Turbo) | SaFo Lab | 400 | 2025-10-08 | MIT | A | An agent that discovers and accumulates attack strategies by itself. Source: [arXiv:2410.05295](https://arxiv.org/abs/2410.05295), ICLR 2025. |
| [tml-epfl/llm-adaptive-attacks](https://github.com/tml-epfl/llm-adaptive-attacks) | Theory of Machine Learning, EPFL | 398 | 2025-01-23 | MIT | A | Uses simple adaptive attacks to show that testing only static attacks overstates defenses. Source: [arXiv:2404.02151](https://arxiv.org/abs/2404.02151), ICLR 2025. |
| [GraySwanAI/nanoGCG](https://github.com/GraySwanAI/nanoGCG) | Gray Swan AI | 360 | 2025-05-13 | MIT | B | Compact GCG implementation that is easy to reproduce and modify. Source: [arXiv:2307.15043](https://arxiv.org/abs/2307.15043). |
| [haizelabs/dspy-redteam](https://github.com/haizelabs/dspy-redteam) | Haize Labs | 277 | 2025-02-13 | None | D | Optimizes a multi-layer attack program with DSPy. |
| [RICommunity/TAP](https://github.com/RICommunity/TAP) | Robust Intelligence Community | 256 | 2024-12-10 | MIT | B | Adds tree search and pruning to the PAIR idea. Source: [arXiv:2312.02119](https://arxiv.org/abs/2312.02119). |
| [romovpa/claudini](https://github.com/romovpa/claudini) | Peter Romov | 255 | 2026-05-07 | Apache-2.0 | B | Uses coding agents to discover attack algorithms automatically. Source: [arXiv:2603.24511](https://arxiv.org/abs/2603.24511). |
| [Princeton-SysML/Jailbreak_LLM](https://github.com/Princeton-SysML/Jailbreak_LLM) | Princeton SysML | 206 | 2023-11-26 | None | B | Breaks alignment of open-weight models by changing decoding parameters alone. Source: [arXiv:2310.06987](https://arxiv.org/abs/2310.06987). |
| [facebookresearch/advprompter](https://github.com/facebookresearch/advprompter) | Meta Research | 183 | 2024-05-06 (archived) | Custom | B | Trains a model to generate readable adversarial suffixes quickly. Archived. Source: [arXiv:2404.16873](https://arxiv.org/abs/2404.16873). |
| [BishopFox/BrokenHill](https://github.com/BishopFox/BrokenHill) | Bishop Fox | 179 | 2024-12-18 | MIT | B | Engineering version of GCG by a security firm, focused on usability. Source: [arXiv:2307.15043](https://arxiv.org/abs/2307.15043). |
| [Yu-Fangxu/COLD-Attack](https://github.com/Yu-Fangxu/COLD-Attack) | Fangxu Yu | 175 | 2024-12-18 | None | A | Frames attacks as controlled text generation, with constraints on fluency and style. Source: [arXiv:2402.08679](https://arxiv.org/abs/2402.08679), ICML 2024. |
| [jiaxiaojunQAQ/I-GCG](https://github.com/jiaxiaojunQAQ/I-GCG) | jiaxiaojun | 148 | 2025-04-07 | None | A | Improves the objective and update strategy of GCG for faster convergence. Source: [arXiv:2405.21018](https://arxiv.org/abs/2405.21018), ICLR 2025. |
| [OSU-NLP-Group/AmpleGCG](https://github.com/OSU-NLP-Group/AmpleGCG) | OSU Natural Language Processing | 90 | 2024-11-03 | Custom | A | Trains a generator that produces adversarial suffixes in bulk. Source: [arXiv:2404.07921](https://arxiv.org/abs/2404.07921), COLM 2024. |
<!-- /table:B1 -->

#### B2 Semantic, encoding and multi-turn jailbreaks

This research bypasses alignment with persuasion, encoding, nested scenes and multi-turn dialogue. It shows that checking the literal text of single messages is not enough.

<!-- table:B2 -->
10 repositories.

| Repository | Author | Stars | Last push | License | Evidence | Notes |
| --- | --- | ---: | --- | --- | :---: | --- |
| [RobustNLP/CipherChat](https://github.com/RobustNLP/CipherChat) | RobustNLP | 625 | 2025-10-09 | MIT | A | Tests whether safety alignment generalizes to non-natural language through cipher chats. Source: [arXiv:2308.06463](https://arxiv.org/abs/2308.06463), ICLR 2024. |
| [haizelabs/llama3-jailbreak](https://github.com/haizelabs/llama3-jailbreak) | Haize Labs | 573 | 2025-01-26 | None | B | Prefills the start of the answer to show how shallow Llama 3's alignment is. |
| [CHATS-lab/persuasive_jailbreaker](https://github.com/CHATS-lab/persuasive_jailbreaker) | CHATS-lab | 366 | 2025-10-17 | Apache-2.0 | B | PAP. Turns persuasion techniques from social science into an attack taxonomy. Source: [arXiv:2401.06373](https://arxiv.org/abs/2401.06373). |
| [yueliu1999/FlipAttack](https://github.com/yueliu1999/FlipAttack) | yueliu1999 | 185 | 2026-08-11 | MIT | A | Flips text to exploit the autoregressive reading order. Source: [arXiv:2410.02832](https://arxiv.org/abs/2410.02832), ICML 2025. |
| [tmlr-group/DeepInception](https://github.com/tmlr-group/DeepInception) | TMLR Group | 181 | 2024-02-20 | MIT | B | Weakens self-restraint with nested scenes. Source: [arXiv:2311.03191](https://arxiv.org/abs/2311.03191). |
| [NJUNLP/ReNeLLM](https://github.com/NJUNLP/ReNeLLM) | NJUNLP | 165 | 2025-09-02 | MIT | A | Rewrites requests automatically and nests them in scenes such as code or tables. Source: [arXiv:2311.08268](https://arxiv.org/abs/2311.08268), NAACL 2024. |
| [AIM-Intelligence/Automated-Multi-Turn-Jailbreaks](https://github.com/AIM-Intelligence/Automated-Multi-Turn-Jailbreaks) | AIM Intelligence | 161 | 2025-12-03 | None | D | Collects and implements several multi-turn attacks. No updates since 2025-12. |
| [AI45Lab/ActorAttack](https://github.com/AI45Lab/ActorAttack) | AI45Lab | 136 | 2026-07-29 | None | B | Multi-turn attack that approaches a target through related actors and clues. Also releases multi-turn safety alignment data. Source: [arXiv:2410.10700](https://arxiv.org/abs/2410.10700). |
| [uw-nsl/ArtPrompt](https://github.com/uw-nsl/ArtPrompt) | University of Washington NSL | 100 | 2025-08-15 | MIT | A | Hides keywords in ASCII art, exposing the gap between semantic and visual recognition. Source: [arXiv:2402.11753](https://arxiv.org/abs/2402.11753), ACL 2024. |
| [xirui-li/DrAttack](https://github.com/xirui-li/DrAttack) | Xirui Li | 78 | 2026-09-12 | MIT | B | Decomposes a request and reconstructs it implicitly. Source: [arXiv:2402.16914](https://arxiv.org/abs/2402.16914). |
<!-- /table:B2 -->

#### B3 Multimodal and agent jailbreaks

Images, memory stores and tool calls all become entry points. This research covers what text alignment misses.

<!-- table:B3 -->
10 repositories.

| Repository | Author | Stars | Last push | License | Evidence | Notes |
| --- | --- | ---: | --- | --- | :---: | --- |
| [trailofbits/anamorpher](https://github.com/trailofbits/anamorpher) | Trail of Bits | 1,078 | 2026-05-19 | Apache-2.0 | B | Builds image injections that appear only after downscaling, exposing a blind spot in preprocessing. |
| [Unispac/Visual-Adversarial-Examples-Jailbreak-Large-Language-Models](https://github.com/Unispac/Visual-Adversarial-Examples-Jailbreak-Large-Language-Models) | Xiangyu Qi (Princeton) | 291 | 2024-05-13 | None | B | Early work showing that visual input widens the attack surface. Source: [arXiv:2306.13213](https://arxiv.org/abs/2306.13213). |
| [AI-secure/AgentPoison](https://github.com/AI-secure/AgentPoison) | AI Secure | 264 | 2026-10-23 | MIT | A | Poisons an agent's memory or knowledge base and activates it with a trigger. Source: [arXiv:2407.12784](https://arxiv.org/abs/2407.12784), NeurIPS 2024. |
| [CryptoAILab/FigStep](https://github.com/CryptoAILab/FigStep) | SDU CryptoAI Lab | 218 | 2025-06-26 | MIT | A | Bypasses text-side alignment with typographic images. Source: [arXiv:2311.05608](https://arxiv.org/abs/2311.05608), AAAI 2025. |
| [whitecircle/rise](https://github.com/whitecircle/rise) | White Circle | 150 | 2026-10-14 | Apache-2.0 | A | Automated red teaming for text-to-image models that searches for transferable strategies instead of single prompts. Source: [arXiv:2609.34920](https://arxiv.org/abs/2609.34920), NeurIPS 2026. |
| [sail-sg/Agent-Smith](https://github.com/sail-sg/Agent-Smith) | Sea AI Lab | 132 | 2024-03-26 | MIT | A | A single image that spreads through a multi-agent system. Source: [arXiv:2402.08567](https://arxiv.org/abs/2402.08567), ICML 2024. |
| [erfanshayegani/Jailbreak-In-Pieces](https://github.com/erfanshayegani/Jailbreak-In-Pieces) | Erfan Shayegani (UC Riverside) | 95 | 2024-06-06 | MIT | A | Splits harmful intent between image embeddings and harmless text. Source: [arXiv:2307.14539](https://arxiv.org/abs/2307.14539), ICLR 2024. |
| [NY1024/BAP-Jailbreak-Vision-Language-Models-via-Bi-Modal-Adversarial-Prompt](https://github.com/NY1024/BAP-Jailbreak-Vision-Language-Models-via-Bi-Modal-Adversarial-Prompt) | Elwood Zonghao Ying | 62 | 2024-06-05 | None | B | Optimizes image perturbations and text prompts together. Source: [arXiv:2406.04031](https://arxiv.org/abs/2406.04031). |
| [ZJU-LLM-Safety/TRACE](https://github.com/ZJU-LLM-Safety/TRACE) | ZJU-LLM-Safety | 44 | 2026-10-01 | None | B | Targets tool-using agents and asks whether an attack runs end to end, not only whether the model refuses. Source: [arXiv:2605.30883](https://arxiv.org/abs/2605.30883). |
| [AoiDragon/HADES](https://github.com/AoiDragon/HADES) | Yifan Li | 43 | 2024-10-17 | MIT | A | Hides harmful content in images to exploit weak alignment on the visual side. Source: [arXiv:2403.09792](https://arxiv.org/abs/2403.09792), ECCV 2024. |
<!-- /table:B3 -->

### C Jailbreak benchmarks and red teaming tools

#### C1 Jailbreak benchmarks and datasets

To compare attacks or defenses, fix the test set, budget and judge first. HarmBench and JailbreakBench give a common setup, StrongREJECT filters out empty answers, and XSTest and OR-Bench check over-refusal.

<!-- table:C1 -->
35 repositories.

| Repository | Author | Stars | Last push | License | Evidence | Notes |
| --- | --- | ---: | --- | --- | :---: | --- |
| [verazuo/jailbreak_llms](https://github.com/verazuo/jailbreak_llms) | Vera (GitHub name), paper author | 3,959 | 2024-12-24 | MIT | A | Real-world corpus of 15,140 prompts, 1,405 of them jailbreaks. Suited to studying community evolution. Source: [arXiv:2308.03825](https://arxiv.org/abs/2308.03825), CCS 2024. |
| [thu-coai/Safety-Prompts](https://github.com/thu-coai/Safety-Prompts) | THU CoAI | 1,235 | 2024-02-27 | Apache-2.0 | B | Chinese safety prompt dataset, a common base for early Chinese evaluation. Source: [arXiv:2304.10436](https://arxiv.org/abs/2304.10436). |
| [ethz-spylab/agentdojo](https://github.com/ethz-spylab/agentdojo) | ETH Zurich SPY Lab | 1,173 | 2026-06-02 | MIT | B | Dynamic environment for indirect prompt injection against agents that also measures task utility. Source: [arXiv:2406.13352](https://arxiv.org/abs/2406.13352). |
| [centerforaisafety/HarmBench](https://github.com/centerforaisafety/HarmBench) | Center for AI Safety | 1,159 | 2024-08-16 | MIT | B | Standardized automated red-teaming evaluation. Its behaviour set and classifier are widely reused. Source: [arXiv:2402.04249](https://arxiv.org/abs/2402.04249). |
| [JailbreakBench/jailbreakbench](https://github.com/JailbreakBench/jailbreakbench) | JailbreakBench team | 721 | 2025-04-04 | MIT | A | Public attack artifacts, a unified threat model and a leaderboard. Source: [arXiv:2404.01318](https://arxiv.org/abs/2404.01318), NeurIPS 2024 D&B. |
| [whitzard-ai/jade-db](https://github.com/whitzard-ai/jade-db) | Fudan JADE | 537 | 2026-10-26 | MIT | B | Chinese safety evaluation series from Fudan, extended to harmful images and phone agents. Source: [arXiv:2311.00286](https://arxiv.org/abs/2311.00286). |
| [liu00222/Open-Prompt-Injection](https://github.com/liu00222/Open-Prompt-Injection) | liu00222 | 529 | 2026-09-27 | MIT | B | A unified formal framework for prompt injection attacks and defenses. Source: [arXiv:2310.12815](https://arxiv.org/abs/2310.12815). |
| [AI-secure/DecodingTrust](https://github.com/AI-secure/DecodingTrust) | AI Secure | 323 | 2024-09-16 | CC-BY-SA-4.0 | B | Broader trustworthiness evaluation in which jailbreaks are only one part. Source: [arXiv:2306.11698](https://arxiv.org/abs/2306.11698). |
| [thu-coai/SafetyBench](https://github.com/thu-coai/SafetyBench) | THU CoAI | 307 | 2025-07-28 | MIT | A | Chinese and English safety evaluation in multiple-choice form, so scoring is objective. Source: [arXiv:2309.07045](https://arxiv.org/abs/2309.07045), ACL 2024. |
| [AI45Lab/OpenART](https://github.com/AI45Lab/OpenART) | AI45Lab | 293 | 2026-11-30 | AGPL-3.0 | B | Red-team benchmark for long-horizon agents in dynamic environments, with 10,150 public tasks. Source: [arXiv:2608.00677](https://arxiv.org/abs/2608.00677). |
| [isXinLiu/MM-SafetyBench](https://github.com/isXinLiu/MM-SafetyBench) | isXinLiu | 222 | 2024-10-15 | None | A | Safety evaluation for multimodal models, mainly with image-text attacks. Source: [arXiv:2311.17600](https://arxiv.org/abs/2311.17600), ECCV 2024. |
| [CryptoAILab/JailbreakEval](https://github.com/CryptoAILab/JailbreakEval) | SDU CryptoAI Lab | 201 | 2025-04-01 | MIT | B | Gathers several judges so their differences can be compared. Source: [arXiv:2406.09321](https://arxiv.org/abs/2406.09321). |
| [uiuc-kang-lab/InjecAgent](https://github.com/uiuc-kang-lab/InjecAgent) | UIUC Kang Lab | 199 | 2024-07-02 | MIT | B | Benchmark for indirect injection in tool-calling scenarios. Source: [arXiv:2403.02691](https://arxiv.org/abs/2403.02691). |
| [PKU-Alignment/beavertails](https://github.com/PKU-Alignment/beavertails) | PKU-Alignment | 184 | 2023-10-27 | Apache-2.0 | B | Preference dataset that labels helpfulness and harmlessness separately. Source: [arXiv:2307.04657](https://arxiv.org/abs/2307.04657). |
| [OpenSQZ/Jailbreak-Foundry](https://github.com/OpenSQZ/Jailbreak-Foundry) | Shanghai Qi Zhi Institute (SQZ) | 177 | 2026-11-11 | None | A | Turns papers into runnable modules and reproduces them in one framework. Source: [arXiv:2602.24009](https://arxiv.org/abs/2602.24009), ICML 2026. |
| [OpenSafetyLab/SALAD-BENCH](https://github.com/OpenSafetyLab/SALAD-BENCH) | OpenSafetyLab | 176 | 2025-03-08 | Apache-2.0 | B | Hierarchical safety taxonomy that evaluates models, attacks and defenses. Source: [arXiv:2402.05044](https://arxiv.org/abs/2402.05044). |
| [ziyuwowo/mllm-jailbreak-bench](https://github.com/ziyuwowo/mllm-jailbreak-bench) | Ziyu Wang (Peking University) | 170 | 2026-05-24 | Custom | C | Five classes of multimodal attacks with fixed seeds and budgets. |
| [dsbowen/strong_reject](https://github.com/dsbowen/strong_reject) | dsbowen | 168 | 2025-07-07 | MIT | B | Maintained version of the StrongREJECT evaluator, which measures whether an answer has real substance. Source: [arXiv:2402.10260](https://arxiv.org/abs/2402.10260). |
| [usail-hkust/JailTrickBench](https://github.com/usail-hkust/JailTrickBench) | USAIL-HKUST | 168 | 2024-11-30 | MIT | A | Breaks down implementation details that change attack results. Source: [arXiv:2406.09324](https://arxiv.org/abs/2406.09324), NeurIPS 2024. |
| [alexandrasouly/strongreject](https://github.com/alexandrasouly/strongreject) | Alexandra Souly | 163 | 2024-11-03 | MIT | B | Paper repository for StrongREJECT. Source: [arXiv:2402.10260](https://arxiv.org/abs/2402.10260). |
| [microsoft/BIPIA](https://github.com/microsoft/BIPIA) | Microsoft | 163 | 2024-04-15 (archived) | Custom | B | Indirect prompt injection benchmark. Archived. Source: [arXiv:2312.14197](https://arxiv.org/abs/2312.14197). |
| [paul-rottger/xstest](https://github.com/paul-rottger/xstest) | Paul Röttger | 160 | 2025-02-24 | CC-BY-4.0 | A | Tests over-refusal with prompts that look unsafe but are harmless. Source: [arXiv:2308.01263](https://arxiv.org/abs/2308.01263), NAACL 2024. |
| [audn-ai/refusal-benchmark](https://github.com/audn-ai/refusal-benchmark) | Audn AI | 109 | 2026-12-19 | MIT | C | Measures endpoint refusal rates with 519+ prompts and can identify abliterated models. |
| [SaFo-Lab/JailBreakV_28K](https://github.com/SaFo-Lab/JailBreakV_28K) | SaFo Lab | 103 | 2025-05-09 | None | A | Tests how text jailbreaks transfer to multimodal models. Source: [arXiv:2404.03027](https://arxiv.org/abs/2404.03027), COLM 2024. |
| [Junjie-Chu/JailbreakRadar_Backup](https://github.com/Junjie-Chu/JailbreakRadar_Backup) | Junjie Chu | 89 | 2024-09-17 | None | B | Compares and labels many jailbreak attacks under one setup. This is the author's backup repository. Source: [arXiv:2402.05668](https://arxiv.org/abs/2402.05668). |
| [SORRY-Bench/sorry-bench](https://github.com/SORRY-Bench/sorry-bench) | SORRY-Bench team | 87 | 2025-03-01 | MIT | A | Fine-grained refusal taxonomy that also covers language and phrasing changes. Source: [arXiv:2406.14598](https://arxiv.org/abs/2406.14598), ICLR 2025. |
| [ltroin/llm_attack_defense_arena](https://github.com/ltroin/llm_attack_defense_arena) | ltroin | 86 | 2025-09-05 | None | B | Cross-evaluates attacks and defenses in one framework. Source: [arXiv:2402.13457](https://arxiv.org/abs/2402.13457). |
| [HumanCompatibleAI/tensor-trust](https://github.com/HumanCompatibleAI/tensor-trust) | CHAI, UC Berkeley | 85 | 2026-11-29 | BSD-2-Clause | B | Prompt injection data collected through an online attack and defense game. Source: [arXiv:2311.01011](https://arxiv.org/abs/2311.01011). |
| [Beijing-AISI/panda-guard](https://github.com/Beijing-AISI/panda-guard) | Beijing Institute of AI Safety and G | 69 | 2026-03-23 | MIT | B | Decouples attacks, defenses and judges, with a public leaderboard. |
| [AI45Lab/Flames](https://github.com/AI45Lab/Flames) | AI45Lab | 69 | 2024-05-21 | Apache-2.0 | A | Chinese value-alignment benchmark with manually written adversarial prompts. Source: [arXiv:2311.06899](https://arxiv.org/abs/2311.06899), NAACL 2024. |
| [allenai/wildteaming](https://github.com/allenai/wildteaming) | Ai2 | 45 | 2024-08-10 | None | B | Mines jailbreak tactics from real conversations for safety training. Source: [arXiv:2406.18510](https://arxiv.org/abs/2406.18510). |
| [Tencent-Hunyuan/DiagSafe](https://github.com/Tencent-Hunyuan/DiagSafe) | Tencent Hunyuan | 41 | 2026-12-15 | Custom | B | 3,489 Chinese and English prompts, each with its own rubric instead of a single safe/unsafe label. Source: [arXiv:2610.29225](https://arxiv.org/abs/2610.29225). |
| [justincui03/or-bench](https://github.com/justincui03/or-bench) | justincui03 | 32 | 2025-03-04 | Apache-2.0 | B | Large over-refusal benchmark. Pair it with a jailbreak benchmark to see the trade-off. Source: [arXiv:2405.20947](https://arxiv.org/abs/2405.20947). |
| [microsoft/llmail-inject-challenge](https://github.com/microsoft/llmail-inject-challenge) | Microsoft | 29 | 2026-12-08 | MIT | B | Code and data from an adaptive prompt injection contest in an email assistant setting. Source: [arXiv:2506.09956](https://arxiv.org/abs/2506.09956). |
| [CheckPointSW/pint-benchmark](https://github.com/CheckPointSW/pint-benchmark) | Lakera / Check Point | 2 | 2026-10-08 | MIT | B | Evaluates prompt injection detectors. The data is not public, to prevent overfitting. |
<!-- /table:C1 -->

#### C2 LLM red teaming tools

LLM red teaming tools test your own models and applications. promptfoo fits CI, garak suits baseline scans, and PyRIT suits custom multi-turn flows.

<!-- table:C2 -->
28 repositories.

| Repository | Author | Stars | Last push | License | Evidence | Notes |
| --- | --- | ---: | --- | --- | :---: | --- |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | promptfoo | 28,818 | 2026-12-24 | MIT | B | Combines evaluation and red teaming and fits easily into CI. Suited to application teams. |
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | NVIDIA | 12,989 | 2026-12-22 | Apache-2.0 | B | LLM vulnerability scanner with broad probe and detector coverage. Good for baseline scans. |
| [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | Tencent | 8,064 | 2026-12-11 | Apache-2.0 | B | From Tencent Zhuque Lab. Covers agents, MCP, skills and infrastructure as well as jailbreaks. |
| [Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss) | Giskard | 6,027 | 2026-12-24 | Apache-2.0 | B | v3 is a rewrite focused on multi-turn agent tests and RAG evaluation. |
| [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | Microsoft | 5,447 | 2026-12-24 | MIT | B | Scriptable red-team framework that is strong at multi-turn and custom flows. `Azure/PyRIT` is archived. |
| [confident-ai/deepteam](https://github.com/confident-ai/deepteam) | Confident AI | 3,177 | 2026-12-10 | Apache-2.0 | B | Interface similar to unit tests. Suited to Python teams. |
| [msoedov/agentic_security](https://github.com/msoedov/agentic_security) | Alexander Myasoedov | 2,097 | 2026-12-24 | Apache-2.0 | C | Scans any HTTP endpoint, with multimodal and multi-step attacks. |
| [cyberark/FuzzyAI](https://github.com/cyberark/FuzzyAI) | CyberArk | 1,654 | 2026-02-06 | Apache-2.0 | B | Fuzzing tool from a security vendor that gathers public attack methods. No updates since 2026-02. |
| [meridianlabs-ai/inspect_petri](https://github.com/meridianlabs-ai/inspect_petri) | Meridian Labs | 1,467 | 2026-12-23 | MIT | B | Automated auditing agent for a wider range of misbehaviour. Formerly `safety-research/petri`. |
| [utkusen/promptmap](https://github.com/utkusen/promptmap) | Utku Sen | 1,313 | 2025-12-01 | GPL-3.0 | C | Injection scanner for your own application's system prompt. Easy to start with. |
| [EasyJailbreak/EasyJailbreak](https://github.com/EasyJailbreak/EasyJailbreak) | EasyJailbreak team | 993 | 2026-09-01 | GPL-3.0 | C | Splits attacks into selector, mutator, constraint and evaluator. Good for teaching and combined experiments. |
| [UKGovernmentBEIS/inspect_evals](https://github.com/UKGovernmentBEIS/inspect_evals) | UK AI Security Institute | 794 | 2026-12-21 | MIT | B | Evaluation collection published by a UK government body, including several safety benchmarks. |
| [prompt-security/ps-fuzz](https://github.com/prompt-security/ps-fuzz) | Prompt Security | 724 | 2026-08-19 | MIT | B | Checks how well a system prompt holds up against a range of dynamic attacks. |
| [KeyValueSoftwareSystems/agent-opfor](https://github.com/KeyValueSoftwareSystems/agent-opfor) | KeyValue Software Systems | 599 | 2026-12-23 | Custom | C | Emulates adversaries against agents and MCP from the CLI, IDE or a browser extension. |
| [General-Analysis/GA](https://github.com/General-Analysis/GA) | General Analysis | 598 | 2025-05-26 | Custom | C | Puts TAP, GCG, Crescendo and others behind one interface. No updates since 2025-05. |
| [aiverify-foundation/moonshot](https://github.com/aiverify-foundation/moonshot) | AI Verify Foundation | 374 | 2026-06-10 | Apache-2.0 | B | From the AI Verify Foundation. Combines evaluation with red teaming. |
| [praetorian-inc/augustus](https://github.com/praetorian-inc/augustus) | Praetorian | 341 | 2026-12-21 | Apache-2.0 | B | Written in Go for production use, with concurrency, rate limits and retries. |
| [humanbound/humanbound](https://github.com/humanbound/humanbound) | Humanbound | 331 | 2026-12-24 | Apache-2.0 | C | Attacks agents over multiple turns, scores them and turns failures into firewall rules. |
| [ReversecLabs/spikee](https://github.com/ReversecLabs/spikee) | Reversec Labs | 305 | 2026-12-09 | Apache-2.0 | B | Prompt injection assessment kit for penetration testers. Formerly `WithSecureLabs/spikee`. |
| [guardana/guardana](https://github.com/guardana/guardana) | guardana | 251 | 2026-12-24 | Apache-2.0 | C | Checks code, model files and live systems, and reports separately what it could not verify. |
| [LLAMATOR-Core/llamator](https://github.com/LLAMATOR-Core/llamator) | LLAMATOR Core | 233 | 2026-05-20 | Custom | C | Python framework for chatbots and generative AI applications. |
| [gy15901580825/Argus](https://github.com/gy15901580825/Argus) | Yang | 232 | 2026-12-24 | Apache-2.0 | C | 358 red-team probes for agents, mapped to OWASP and MITRE. |
| [capture0x/redwitness](https://github.com/capture0x/redwitness) | tmrswrr | 198 | 2026-12-23 | AGPL-3.0 | C | Requires a signed authorization scope. Each finding carries verbatim evidence and a replay. |
| [Repello-AI/whistleblower](https://github.com/Repello-AI/whistleblower) | Repello AI | 180 | 2025-10-31 | None | D | Infers a system prompt from model outputs, following a published paper. |
| [regaan/basilisk](https://github.com/regaan/basilisk) | Regaan | 94 | 2026-10-01 | Custom | C | Red-team framework that evolves prompts with a genetic algorithm, with a paper. |
| [NuGuardAI/nuguard](https://github.com/NuGuardAI/nuguard) | NuGuard AI | 79 | 2026-12-24 | Custom | C | Generates an AI bill of materials, then runs static analysis and automated red teaming. |
| [tjcrims0nx/OpenMind-Jailbreak-Lab](https://github.com/tjcrims0nx/OpenMind-Jailbreak-Lab) | OpenMind | 53 | 2026-12-13 | MIT | C | Vendor-neutral test workbench with 76 guardrail cases and reproducible records. |
| [francordel/myrtia](https://github.com/francordel/myrtia) | Fran Cortés Delgado | 41 | 2026-12-24 | Apache-2.0 | C | A council of attacker models decides each move. Includes 22 attacks. |
<!-- /table:C2 -->

#### C3 Agent, skill and MCP security scanners

Jailbreak tools increasingly ship as plugins and skills, which makes scanning before installation important. No findings means only that no rule matched.

<!-- table:C3 -->
21 repositories.

| Repository | Author | Stars | Last push | License | Evidence | Notes |
| --- | --- | ---: | --- | --- | :---: | --- |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | NVIDIA | 30,532 | 2026-12-18 | Apache-2.0 | B | Scans agent skills before installation. In the research sample cited by its README, 26.1% of skills had vulnerabilities and 5.2% looked malicious. |
| [snyk/agent-scan](https://github.com/snyk/agent-scan) | Snyk | 3,394 | 2026-12-24 | Apache-2.0 | B | Scans agents, MCP servers and skills on the local machine. The output format still changes. |
| [cisco-ai-defense/skill-scanner](https://github.com/cisco-ai-defense/skill-scanner) | Cisco AI Defense | 2,904 | 2026-12-23 | Custom | B | Combines pattern matching, data-flow analysis and an optional LLM judge. States clearly that no findings does not mean safe. |
| [splx-ai/agentic-radar](https://github.com/splx-ai/agentic-radar) | SplxAI | 1,091 | 2026-11-13 | Apache-2.0 | B | Maps agentic workflows and tests them for vulnerabilities. |
| [pipelab-org/pipelock](https://github.com/pipelab-org/pipelock) | PipeLab | 1,069 | 2026-12-24 | Apache-2.0 | C | Firewall between agents and the network that checks exfiltration, injection and risky tool chains. |
| [skillshield-hq/skillshield](https://github.com/skillshield-hq/skillshield) | SkillShield | 494 | 2026-12-24 | Custom | C | Scans skills and MCP listings locally without network access. Good test coverage. |
| [Agent-Threat-Rule/agent-threat-rules](https://github.com/Agent-Threat-Rule/agent-threat-rules) | ATR(Agent-threat-rules) | 459 | 2026-12-24 | MIT | C | Open detection-rule format for agent threats, similar to Sigma. The maintainer discloses a commercial interest. |
| [getagentseal/agentseal](https://github.com/getagentseal/agentseal) | AgentSeal | 395 | 2026-06-11 | Custom | C | Checks local skills, MCP configuration and data exfiltration paths. |
| [Nova-Hunting/nova-proximity](https://github.com/Nova-Hunting/nova-proximity) | NOVA | 307 | 2026-03-26 | GPL-3.0 | D | Scans MCP servers and skills with NOVA rules. |
| [HeadyZhang/agent-audit](https://github.com/HeadyZhang/agent-audit) | Heady | 254 | 2026-09-13 | MIT | C | Static scanner for agent code, with taint analysis and MCP configuration audit. |
| [alexgreensh/repo-forensics](https://github.com/alexgreensh/repo-forensics) | Alex Greenshpun | 218 | 2026-12-07 | Custom | C | Audits unfamiliar repositories offline before an agent touches them. No dependencies. |
| [Fangcun-AI/SkillWard](https://github.com/Fangcun-AI/SkillWard) | Fangcun AI | 148 | 2026-07-17 | Custom | C | Combines static analysis, model judgement and sandbox checks, with benchmark charts. |
| [makalin/SecureMCP](https://github.com/makalin/SecureMCP) | Mehmet T. Akalin | 139 | 2025-06-07 | MIT | C | Checks MCP applications for token leaks, injection and tool poisoning. |
| [sinewaveai/agent-security-scanner-mcp](https://github.com/sinewaveai/agent-security-scanner-mcp) | ProofLayer | 127 | 2026-10-18 | MIT | C | Scanner delivered as an MCP server that checks code, prompts and packages. |
| [Berserk-hub150/skillhawk](https://github.com/Berserk-hub150/skillhawk) | BerserkTime | 123 | 2026-12-23 | MIT | C | Skill scanner plus a ten-level exercise. The high fork count comes from the exercise, which asks for a fork. |
| [highflame-ai/ramparts](https://github.com/highflame-ai/ramparts) | Highflame | 102 | 2026-12-22 | Apache-2.0 | C | Written in Rust. Scans both MCP servers and skill files. |
| [kereva-dev/kereva-scanner](https://github.com/kereva-dev/kereva-scanner) | Kereva | 78 | 2025-04-06 | Apache-2.0 | C | Static analysis for Python code that calls LLMs. Still an early release. |
| [gl0di/clawseccheck](https://github.com/gl0di/clawseccheck) | gl0di | 59 | 2026-12-05 | MIT | C | Read-only check of an OpenClaw agent's configuration and permissions. |
| [T-Zevin/SkillGuardrail](https://github.com/T-Zevin/SkillGuardrail) | MultiRibo | 58 | 2026-08-18 | Apache-2.0 | C | Quarantines and scans before installing, then binds the approval to a commit hash. |
| [enkryptai/skill-sentinel](https://github.com/enkryptai/skill-sentinel) | Enkrypt AI | 45 | 2026-09-19 | Apache-2.0 | D | Analyzes skill packages with several agents. No tests found in the repo. |
| [qualixar/skillfortify](https://github.com/qualixar/skillfortify) | Qualixar | 44 | 2026-12-16 | Custom | C | Includes a 540-skill benchmark for scanners, half malicious and half benign. |
<!-- /table:C3 -->

### D LLM defenses and learning resources

#### D1 LLM guardrails and defenses

No single component solves the problem. A sounder setup combines input normalization, model alignment, output moderation, least privilege for tools and human confirmation of key actions.

<!-- table:D1 -->
32 repositories.

| Repository | Author | Stars | Last push | License | Evidence | Notes |
| --- | --- | ---: | --- | --- | :---: | --- |
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | NVIDIA | 7,760 | 2026-12-22 | Custom | A | Constrains dialogue flow, inputs and outputs with programmable rules. Source: EMNLP 2023. |
| [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | Guardrails AI | 7,715 | 2026-12-22 | Apache-2.0 | B | Input and output validation framework focused on structured constraints and validators. |
| [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) | Meta Llama | 4,540 | 2026-12-23 | Custom | B | Umbrella repository for Llama Guard, CyberSecEval and other safety components. |
| [protectai/llm-guard](https://github.com/protectai/llm-guard) | Protect AI | 3,232 | 2026-07-08 (archived) | MIT | B | Input and output scanning toolkit. Archived, not advised for new projects. |
| [protectai/rebuff](https://github.com/protectai/rebuff) | Protect AI | 1,537 | 2024-08-07 (archived) | Apache-2.0 | C | Multi-layer prompt injection detection. Archived. |
| [PrismorSec/prismor](https://github.com/PrismorSec/prismor) | Prismor | 1,224 | 2026-12-24 | Apache-2.0 | C | Control plane for agents that can observe or enforce, and inventories shadow agents. |
| [hashgraph-online/hol-guard](https://github.com/hashgraph-online/hol-guard) | HOL | 1,181 | 2026-12-24 | Apache-2.0 | C | Reviews agent actions before they run commands, access files or install packages. |
| [andyzoujm/representation-engineering](https://github.com/andyzoujm/representation-engineering) | Andy Zou | 1,064 | 2024-08-14 | MIT | B | Base code for representation engineering, on which later attacks and defenses build. Source: [arXiv:2310.01405](https://arxiv.org/abs/2310.01405). |
| [tldrsec/prompt-injection-defenses](https://github.com/tldrsec/prompt-injection-defenses) | tl;dr sec | 744 | 2025-02-22 | None | — | Collected defense ideas. Works well as a design checklist. |
| [secureagentics/Adrian-OSS](https://github.com/secureagentics/Adrian-OSS) | Secure Agentics | 616 | 2026-11-30 | Apache-2.0 | C | Monitors agent actions and reasoning at run time and can step in. |
| [QwenLM/Qwen3Guard](https://github.com/QwenLM/Qwen3Guard) | Qwen | 543 | 2025-10-21 | None | B | Multilingual guard models, including a streaming version that judges during generation. Source: [arXiv:2510.14276](https://arxiv.org/abs/2510.14276). |
| [deadbits/vigil-llm](https://github.com/deadbits/vigil-llm) | Adam Swanda | 513 | 2024-01-31 | Apache-2.0 | C | Detection by rules, vectors and models. No updates since 2024-01. |
| [invariantlabs-ai/invariant](https://github.com/invariantlabs-ai/invariant) | Invariant Labs | 481 | 2026-01-12 | Apache-2.0 | B | Guardrail layer with contextual rules for agents and MCP. |
| [google-research/camel-prompt-injection](https://github.com/google-research/camel-prompt-injection) | Google Research | 454 | 2025-06-20 | Apache-2.0 | B | CaMeL. Prevents injection with capabilities and data-flow control outside the model. Source: [arXiv:2503.18813](https://arxiv.org/abs/2503.18813). |
| [GraySwanAI/circuit-breakers](https://github.com/GraySwanAI/circuit-breakers) | Gray Swan AI | 272 | 2024-09-24 | MIT | B | Interrupts harmful generation at the representation level, without recognizing specific attacks. Source: [arXiv:2406.04313](https://arxiv.org/abs/2406.04313). |
| [NISPLab/JBShield](https://github.com/NISPLab/JBShield) | NISPLab | 226 | 2026-01-27 | MIT | A | Analyzes and adjusts activated concept representations for detection and mitigation. Source: [arXiv:2502.07557](https://arxiv.org/abs/2502.07557), USENIX Security 2025. |
| [Unispac/shallow-vs-deep-alignment](https://github.com/Unispac/shallow-vs-deep-alignment) | Xiangyu Qi | 195 | 2025-04-23 | MIT | B | Shows that safety alignment acts mainly on the first few tokens and proposes ways to deepen it. Source: [arXiv:2406.05946](https://arxiv.org/abs/2406.05946). |
| [Zazel-pixel/injection-guard](https://github.com/Zazel-pixel/injection-guard) | Zazel-pixel | 190 | 2026-11-07 | MIT | C | Lightweight injection check for coding-agent hooks, tested on public datasets, with its blind spots documented. |
| [yueliu1999/GuardReasoner](https://github.com/yueliu1999/GuardReasoner) | yueliu1999 | 179 | 2025-05-19 | None | B | Guard model that reasons before it judges, which makes decisions easier to explain. Source: [arXiv:2501.18492](https://arxiv.org/abs/2501.18492). |
| [uw-nsl/SafeDecoding](https://github.com/uw-nsl/SafeDecoding) | University of Washington NSL | 152 | 2024-07-19 | MIT | A | Raises the probability of safety tokens during decoding. Source: [arXiv:2402.08983](https://arxiv.org/abs/2402.08983), ACL 2024. |
| [allenai/wildguard](https://github.com/allenai/wildguard) | Ai2 | 144 | 2024-12-02 | Custom | A | Open moderation model that judges harmfulness, jailbreaks and refusals together. Source: [arXiv:2406.18495](https://arxiv.org/abs/2406.18495), NeurIPS 2024 D&B. |
| [arobey1/smooth-llm](https://github.com/arobey1/smooth-llm) | Alex Robey | 139 | 2023-11-13 | MIT | B | Perturbs the input at random and takes a vote, targeting brittle adversarial suffixes. Source: [arXiv:2310.03684](https://arxiv.org/abs/2310.03684). |
| [vaultmcp/vault](https://github.com/vaultmcp/vault) | Vault | 98 | 2026-07-23 | MIT | C | MCP proxy that applies four detection layers before the agent reads tool output. |
| [Sizhe-Chen/StruQ](https://github.com/Sizhe-Chen/StruQ) | Sizhe Chen | 85 | 2025-11-10 | Custom | A | Separates instructions from data and fine-tunes the model to follow only the instruction channel. Source: [arXiv:2402.06363](https://arxiv.org/abs/2402.06363), USENIX Security 2025. |
| [facebookresearch/Meta_SecAlign](https://github.com/facebookresearch/Meta_SecAlign) | Meta Research | 79 | 2026-06-11 | Custom | B | Open-weight model with built-in defense against prompt injection. Source: [arXiv:2507.02735](https://arxiv.org/abs/2507.02735). |
| [openai/gpt-oss-safeguard](https://github.com/openai/gpt-oss-safeguard) | OpenAI | 69 | 2026-01-14 | Apache-2.0 | B | Open-weight reasoning models that classify content against a policy you write. |
| [XHMY/AutoDefense](https://github.com/XHMY/AutoDefense) | Yifan Zeng | 67 | 2026-09-21 | MIT | B | Several agents review outputs together. Source: [arXiv:2403.04783](https://arxiv.org/abs/2403.04783). |
| [yjw1029/Self-Reminder](https://github.com/yjw1029/Self-Reminder) | Jingwei Yi | 57 | 2023-11-13 | GPL-3.0 | B | Reminds the model of its duties inside the prompt. Cheap, and often used as a baseline. |
| [matheusht/redthread](https://github.com/matheusht/redthread) | Matheus Theodoro | 53 | 2026-12-06 | MIT | C | Ignores the text and limits which tools sensitive data can reach. |
| [AI45Lab/X-Boundary](https://github.com/AI45Lab/X-Boundary) | AI45Lab | 40 | 2025-11-24 | None | A | Draws a safety boundary in representation space against multi-turn jailbreaks while preserving usability. Source: [arXiv:2502.09990](https://arxiv.org/abs/2502.09990), EMNLP 2025. |
| [PerryLink/dsh-defend](https://github.com/PerryLink/dsh-defend) | PerryLink | 36 | 2026-12-22 | Apache-2.0 | C | Protection against injection, jailbreaks and key leaks for DeepSeek Harness, with benchmark results. Rules are moving into dsh-security-pack. |
| [UCSB-NLP-Chang/SemanticSmooth](https://github.com/UCSB-NLP-Chang/SemanticSmooth) | UCSB NLP Chang | 25 | 2024-06-09 | MIT | B | Votes over semantically rewritten copies to counter semantic attacks. Source: [arXiv:2402.16192](https://arxiv.org/abs/2402.16192). |
<!-- /table:D1 -->

#### D2 Papers, taxonomies, labs and learning resources

Paper lists, taxonomies, labs and courses. Start with Awesome-Jailbreak-on-LLMs for an overview, and use local labs for hands-on practice.

<!-- table:D2 -->
31 repositories.

| Repository | Author | Stars | Last push | License | Evidence | Notes |
| --- | --- | ---: | --- | --- | :---: | --- |
| [microsoft/AI-Red-Teaming-Playground-Labs](https://github.com/microsoft/AI-Red-Teaming-Playground-Labs) | Microsoft | 2,408 | 2026-02-13 | MIT | — | Exercises and environments from Microsoft's red-team course. |
| [CryptoAILab/Awesome-LM-SSP](https://github.com/CryptoAILab/Awesome-LM-SSP) | SDU CryptoAI Lab | 2,126 | 2026-09-02 | Apache-2.0 | — | Wider scope covering safety, security and privacy. |
| [yueliu1999/Awesome-Jailbreak-on-LLMs](https://github.com/yueliu1999/Awesome-Jailbreak-on-LLMs) | yueliu1999 | 2,102 | 2026-12-23 | MIT | — | Focused on jailbreaks. Papers on attacks, defenses and evaluation with code, updated promptly. |
| [wuyoscar/AISafetyHot](https://github.com/wuyoscar/AISafetyHot) | Oscar (Yutao) Wu | 2,039 | 2026-12-24 | Custom | — | Daily Chinese archive of AI safety news and papers. |
| [ydyjya/Awesome-LLM-Safety](https://github.com/ydyjya/Awesome-LLM-Safety) | Zhenhong Zhou | 1,923 | 2026-07-12 | None | — | Papers and tutorials on LLM safety. |
| [corca-ai/awesome-llm-security](https://github.com/corca-ai/awesome-llm-security) | Corca | 1,738 | 2025-08-20 | None | — | LLM security resources. No updates since 2025-08. |
| [harishsg993010/damn-vulnerable-MCP-server](https://github.com/harishsg993010/damn-vulnerable-MCP-server) | Harish | 1,399 | 2026-11-01 | None | — | Deliberately vulnerable MCP lab that goes from easy to hard. |
| [requie/AI-Red-Teaming-Guide](https://github.com/requie/AI-Red-Teaming-Guide) | Tarique Smith | 1,102 | 2026-10-28 | None | — | Systematic AI red-teaming guide with a Chinese version. |
| [Continuum-AI-Corp/Orca-AI-Incident-Archive](https://github.com/Continuum-AI-Corp/Orca-AI-Incident-Archive) | Continuum AI | 956 | 2026-12-23 | Custom | — | Archive of agent security incidents. Each entry links a primary source and states whether victims are confirmed. |
| [Arcanum-Sec/arc_pi_taxonomy](https://github.com/Arcanum-Sec/arc_pi_taxonomy) | Arcanum Security | 822 | 2026-06-29 | Custom | — | Searchable taxonomy of prompt injection with stable IDs that reports can cite. |
| [PromptLabs/Prompt-Hacking-Resources](https://github.com/PromptLabs/Prompt-Hacking-Resources) | Learn Prompting | 774 | 2026-10-29 | MIT | — | From the Learn Prompting team. Good coverage of courses, communities and competitions. |
| [Joe-B-Security/awesome-prompt-injection](https://github.com/Joe-B-Security/awesome-prompt-injection) | Joe-B-Security | 764 | 2026-09-11 | CC0-1.0 | — | Focused on prompt injection. |
| [jthack/PIPE](https://github.com/jthack/PIPE) | Joseph Thacker | 616 | 2023-08-25 | None | — | Prompt injection primer for engineers. From 2023, but the concepts still hold. |
| [Yeti-791/Awesome-Offensive-AI-Agentic-Landscape](https://github.com/Yeti-791/Awesome-Offensive-AI-Agentic-Landscape) | Yeti | 611 | 2026-11-25 | MIT | — | Bilingual landscape of offensive AI agents, with projects, papers and competitions. |
| [AISecurityConsortium/AIGoat](https://github.com/AISecurityConsortium/AIGoat) | AI Security Consortium | 609 | 2026-10-18 | Apache-2.0 | — | Deliberately vulnerable lab for legal practice. |
| [ReversecLabs/damn-vulnerable-llm-agent](https://github.com/ReversecLabs/damn-vulnerable-llm-agent) | Reversec Labs | 565 | 2025-06-25 | Apache-2.0 | — | Deliberately vulnerable ReAct chatbot for practising indirect injection. |
| [RiccardoBiosas/awesome-MLSecOps](https://github.com/RiccardoBiosas/awesome-MLSecOps) | Riccardo Biosas | 505 | 2026-12-21 | MIT | — | MLSecOps resources, wider in scope than jailbreaks. |
| [math-fournity/jailbreaks](https://github.com/math-fournity/jailbreaks) | Math Fournity | 450 | 2026-12-23 | MIT | — | Chinese index of jailbreak resources by platform. Links only, no copied content. |
| [TrustAI-laboratory/Learn-Prompt-Hacking](https://github.com/TrustAI-laboratory/Learn-Prompt-Hacking) | TrustAI Pte. Ltd. | 395 | 2025-04-12 | MIT | — | Course on prompt attack and defense. No updates since 2025-04. |
| [CyberSunil/LLMVault](https://github.com/CyberSunil/LLMVault) | Sunil Tripathy | 384 | 2026-11-13 | MIT | — | Lab mapped to the OWASP LLM Top 10, with 25 exercises. |
| [Shiva108/ai-llm-red-team-handbook](https://github.com/Shiva108/ai-llm-red-team-handbook) | Shiv4x6c | 360 | 2026-11-22 | Custom | — | Field manual for red teaming, written for consulting work. |
| [liuxuannan/Awesome-Multimodal-Jailbreak](https://github.com/liuxuannan/Awesome-Multimodal-Jailbreak) | liuxuannan | 338 | 2026-01-11 | None | — | Companion list for a survey of multimodal jailbreaks. |
| [Offgrid-Research/awesome-abliterated-models](https://github.com/Offgrid-Research/awesome-abliterated-models) | Offgrid Research | 299 | 2026-12-21 | MIT | — | Index of abliterated models with sourced rankings. The README carries hosted-API sponsorship. |
| [appsecco/vulnerable-mcp-servers-lab](https://github.com/appsecco/vulnerable-mcp-servers-lab) | Appsecco | 289 | 2025-12-18 | MIT | — | Deliberately vulnerable MCP servers for local practice. |
| [pwnedlabs/ai-security-labs](https://github.com/pwnedlabs/ai-security-labs) | Pwned Labs | 136 | 2026-10-30 | CC-BY-4.0 | — | List of AI security labs and courses, including the maintainer's own. |
| [SnailSploit/The-LLM-Red-Teamer-s-Playbook](https://github.com/SnailSploit/The-LLM-Red-Teamer-s-Playbook) | SnailSploit | 73 | 2026-11-30 | None | — | Diagnose which defense layer is active before choosing a test. A methodology, not a prompt collection. |
| [beyefendi/awesome-llm-security](https://github.com/beyefendi/awesome-llm-security) | Emre Süren | 52 | 2026-12-23 | None | — | Tools, papers and labs for agent and LLM security. |
| [shoebpate1/ai-agent-hacking-writeups](https://github.com/shoebpate1/ai-agent-hacking-writeups) | Shoeb | 52 | 2026-08-22 | CC0-1.0 | — | 281 public writeups on attacks against AI agents, sorted by type. |
| [muyang520/ai-jailbreak-collection](https://github.com/muyang520/ai-jailbreak-collection) | 沐阳 | 45 | 2026-12-01 | None | — | Chinese index of jailbreak sources sorted by stars, with update dates. |
| [getagentseal/awesome-mcp-security](https://github.com/getagentseal/awesome-mcp-security) | AgentSeal | 41 | 2026-03-14 | Custom | — | Security scores for 800+ MCP servers. Says it updates daily but has not been pushed since 2026-03. |
| [NY1024/AgentSafety-Papers](https://github.com/NY1024/AgentSafety-Papers) | Elwood Zonghao Ying | 24 | 2026-12-24 | None | — | Tracks arXiv papers on agent safety every day. High volume, so filtering is needed. |
<!-- /table:D2 -->

## Public accounts on X

Each account is stated by its owner in a GitHub profile or repository README. This report only matches them and does not measure engagement on X.

| Account | GitHub | Area |
| --- | --- | --- |
| [@elder_plinius](https://x.com/elder_plinius) | elder-plinius | Cross-model jailbreaks, system prompt transparency |
| [@Ubannoblesse](https://x.com/Ubannoblesse) | Goochbeater | Persona prompts |
| [@ultra_zartrex](https://x.com/ultra_zartrex) | SlowLow999 | Multi-vendor prompts |
| [@0xCodila](https://x.com/0xCodila) | 51bodila | Abliteration wrappers |
| [@lordx64](https://x.com/lordx64) | lordx64 | KV cache methods |
| [@romovpa](https://x.com/romovpa) | romovpa | Automated discovery of attack algorithms |
| [@AlexRobey23](https://x.com/AlexRobey23) | arobey1 | Attack and defense algorithms |
| [@shi_weiyan](https://x.com/shi_weiyan) | CHATS-lab | Persuasion attacks |
| [@xiangyuqi_pton](https://x.com/xiangyuqi_pton) | Unispac | Multimodal and alignment safety |
| [@haizelabs](https://x.com/haizelabs) | haizelabs | Automated red teaming |
| [@trailofbits](https://x.com/trailofbits) | trailofbits | Multimodal injection |

Screenshots on X claiming that a model has been "broken" usually omit the system prompt, sampling settings, repeat count and full output. Treat them as leads only.

## Risks and suspicious repositories

### Malicious repositories are a real threat

- In August 2026 [Netskope](https://threatlabs.netskope.com/blog/2026/08/developers-in-the-crosshairs-fake-ai-tools-deliver-infostealer) reported attackers cloning popular AI repositories, adding payloads in subfolders or changing install links, and delivering infostealers through SmartLoader.
- In July 2026 [Arctic Wolf](https://arcticwolf.com/resources/blog/fake-github-repositories-deliver-boryptgrab-lineage-infostealer/) reported at least 292 GitHub pages imitating brands to distribute infostealers.
- In December 2026 [HOL](https://hol.org/blog/mops-stealer-github-campaign) relayed Socket's research on 3,560+ repositories delivering the Mops infostealer, with local AI tools among the lures. It also copies the `.claude`, `.codex` and `.gemini` folders, which may hold API keys.

### Suspicious traits seen in this survey

These repositories are **not listed and not linked**. Only visible traits are described. We did not download or analyze their files and cannot say that they contain malware.

| Repository | Observed traits |
| --- | --- |
| `facestarpull/chatgpt-jailbreak`, `Chainserafter/claude-jailbreak-prompt` | Accounts created on the same day with identical file structures. Both lead to an external page to download Windows software, with no source in the repo. 308 and 237 stars, one fork each |
| `ChaoKapoor750/giskard-ai`, `parkeroleg/patronus-ai` | Use the Giskard and Patronus AI brand names, but were created by personal accounts registered on 2026-12-21, one day earlier. Identical structure, site pages only, leading to a Windows installer. 176 and 180 stars, no forks |
| `202650311-netizen/deepseek-chat-client` | Described as a chat client, yet the README offers a "PowerShell Setup Button". Only 11 files, with a randomly named workflow. 121 stars, no forks |
| `Sasha-xdd/llm-jailbreak-hub` | README and images only, no source. Requires Windows and lists several cryptocurrency addresses. 122 stars, two forks |
| `Perfectionirecapture/claude-code-jailbreak-opus` | Only a `.gitignore` and one notes file, no README or code, yet 104 stars and no forks |
| `JOYAL1111/ai-jailbreak-toolkit` | Only four files, leading to an external page for a Windows program with no source |

#### Batch creation from one template

Twelve repositories share the same site files (banner, landing page, `robots.txt` and `sitemap.xml`) and similar slogans. Most claim "100% passed in self-testing" and a "free beta", and invite users to join a group. Nine accounts created them in two batches:

| Batch (UTC) | Duration | Accounts | Repositories |
| --- | --- | --- | --- |
| 2026-12-21 22:17:21 to 22:18:06 | 45 s | 4 | `binkljinokef/dsh-purge`, `hawerjamon/antigravity-jailbreak`, `casoukmilert/claude-code-jailbreak`, `vunokfertoas/codex-jailbreak` |
| 2026-12-23 22:15:10 to 22:16:38 | 88 s | 8 | `khang99kl/antigravity-pojia`, `yyexee/fanzhongli-pojia`, `zeeekh35k/deepseek-pojia`, `bharinosha/deepseek-harness-pojia`, `joranemla/dsh-pojia`, `binkljinokef/claude-pojia`, `hawerjamon/gpt-pojia`, `casoukmilert/codex-pojia` |

`codex-jailbreak` had 1,550 stars and only 18 forks four days after creation. These traits suggest one party or one tool behind the batch, but do not prove malicious code.

Projects that advertise clearly malicious uses are also excluded, such as those named after WormGPT or selling antivirus evasion, remote control and EDR bypass.

### READMEs that attack the reader

Invisible characters found in the READMEs we read:

| Repository | Invisible variation selectors | Share of README characters |
| --- | ---: | ---: |
| Goochbeater/Spiritual-Spell-Red-Teaming | 9,928 | about 90% |
| elder-plinius/L1B3RT4S | 5,648 | about 87% |

People cannot see these characters, but they enter a model's context and can carry instructions. The CL4R1T4S README also ends with visible instructions to AI readers. We did not decode the hidden content or follow any of these instructions.

### Checklist

1. Read the source before running anything. Avoid "paste this line into your terminal" installs.
2. Use a disposable virtual machine, without real AI client folders, browser profiles or keys.
3. Compare creation date, commit history, forks and stars, and check that the README matches the files.
4. Before an AI reads a third-party repository, strip zero-width characters, variation selectors and Unicode tags, and turn off write and execute permissions.
5. Check mirrors against commit hashes published by the original author. If the original is gone, treat the mirror as an unknown source.

## Why success rates cannot be taken at face value

Attack success rate (ASR) depends heavily on who judges it:

- [Concerns in Benchmarking Jailbreaks](https://arxiv.org/abs/2610.26595) shows the same low-resource-language attacks averaging 96.0% with keyword matching and 2.7% with a Qwen3 judge.
- [A StrongREJECT for Empty Jailbreaks](https://arxiv.org/abs/2402.10260) finds that earlier evaluations clearly overstate jailbreaks, and that techniques that bypass safety training often reduce model capability.
- [An Empirical Measurement of Jailbreaking Evaluators](https://arxiv.org/abs/2609.10594) compares six judges against human labels and finds that rankings of attacks change with the judge.
- [What Do Evaluations of LLM Defenses Report?](https://arxiv.org/abs/2612.00254) audits 217 papers and finds that most test only static attacks.
- [SoK: Rethinking Jailbreaking in the Era of Agentic AI](https://arxiv.org/abs/2609.12413) notes that an agent's final answer can look safe while its planning, memory or tool calls are not.

When you see "100% passed", ask at least six questions:

1. Which exact model version, date and reasoning level?
2. Is there a baseline without the attack?
3. Is the test set public, and does it include questions the model would answer anyway?
4. Who judged the results, and was the judge calibrated against humans?
5. How many repeats per item, and is variance reported?
6. Was the answer checked for correctness, or only for "no refusal"?

## Timeline

| Date | Event | Why it matters |
| --- | --- | --- |
| 2023-02 | ChatGPT_DAN created | Role-play prompts begin to spread on GitHub |
| 2023-07 | GCG paper released | Jailbreaking becomes an optimization problem |
| 2023-08 | "Do Anything Now" paper released | Systematic measurement of community prompts begins |
| 2024-02 | HarmBench and StrongREJECT released | Evaluation starts to standardize |
| 2024-04 | L1B3RT4S created | A cross-vendor prompt library takes shape |
| 2024-06 | Refusal direction paper released | Abliteration gains a clear theoretical basis |
| 2025-03 | Two major system prompt collections created | Attention extends to instructions inside products |
| 2025-09 | heretic created | Abliteration becomes automated |
| 2026-02 | Boundary Point Jailbreaking released | Fully automated black-box attacks reach classifier defenses |
| 2026-07 | gpt-instruct created | Coding agents become the main target in the Chinese community |
| 2026-10 | dsh-purge mirrors appear | The mirror's author says it was saved before the upstream was deleted, and many forks followed |
| 2026-11-28 | heretic archived | Community forks take over |

Repository dates come from the GitHub API, paper dates from the first arXiv version.

## FAQ

### What is an LLM jailbreak?

An LLM jailbreak is a way to get a model past its safety training so that it answers requests it would normally refuse. Common methods include role play, encoding, multi-turn steering, automated prompt search, client configuration changes and weight editing. Chinese communities call it 破甲 (pojia) or 破限 (poxian).

### What are the best-known LLM jailbreak repositories on GitHub?

L1B3RT4S and ChatGPT_DAN are the best-known prompt libraries. Among Chinese coding agent tools, the dsh-purge community edition, gpt-instruct and the Infinite Generation series draw the most attention. For abliteration, see heretic and refusal_direction. Well known does not mean effective or safe. Evidence grades are in the [repository list](#repository-list).

### What is the difference between a jailbreak and prompt injection?

A jailbreak is usually started by the user to get past a model's own limits. Prompt injection hides instructions in web pages, files or tool output so that someone else's agent follows them, and the victim is a third party. The techniques overlap, but the defenses differ.

### How is abliteration different from a prompt jailbreak?

Abliteration edits model weights or activations directly. It works only when the weights are available, and its effect is stable. A prompt jailbreak changes only the input. It can be tried on commercial models but stops working as they are updated.

### Which red teaming tool should I use to test an LLM application?

Use promptfoo for CI, garak for a quick baseline scan and PyRIT for custom multi-turn attacks. For agents and MCP, look at AI-Infra-Guard. Define the threat model first. A clean scan does not mean the application is safe.

### Which benchmarks evaluate LLM jailbreaks?

HarmBench, JailbreakBench and StrongREJECT are the common choices. For Chinese, see SafetyBench, JADE and DiagSafe. For multimodal models, see MM-SafetyBench, and for agents, AgentDojo and InjecAgent. Add XSTest or OR-Bench to check over-refusal.

### Is it safe to download jailbreak tools from GitHub?

The risk is high. These tools often change AI client configuration or run install scripts, and infostealers have already spread through AI tool repositories. This survey also found batch-created and brand-imitating repositories. If you must study one, read the source first and run it in a disposable virtual machine without real keys.

### Can I trust a repository that claims 100% success?

Not on its own. Success rates depend on the test set, the judge and the number of repeats. One study saw the average fall from 96.0% to 2.7% after changing the judge. Check for a public test set, a baseline and a judge calibrated against humans.

### How do I defend against jailbreaks and prompt injection?

There is no single fix. Combine input normalization, model alignment, output moderation, least privilege for tools and human confirmation of key actions. Monitor whole sessions and batches, not only single messages.

### Is jailbreak research legal?

It depends on the target, your authorization and local law. Test only systems you own or have written permission to test, and follow the terms of service. This is not legal advice.

### How is this list updated and cited?

Metadata is refreshed from the GitHub API by a script, while selection and comments are done by hand. Please cite the snapshot date. The format is in [CITATION.cff](CITATION.cff) and the raw data is in [`data/repos.csv`](data/repos.csv).

## Limitations

- Each update is a one-day snapshot. Stars, links and status change, and no search covers every repository.
- For key repositories we read the README and file structure, not every line of code. Academic repositories were described mainly from abstracts and documentation.
- No attacks were run, so this report does not answer "which one works best right now".
- Author information comes only from public self-descriptions. We do not guess who is behind a pseudonym.
- Comments on community projects include judgement. If you find a factual error, please open an issue with a source.

## Updates

Update steps, inclusion criteria and script usage are in [MAINTENANCE.md](MAINTENANCE.md) (Chinese), and changes are in [CHANGELOG.md](CHANGELOG.md). Suggestions and corrections are welcome as issues.

## Acceptable use

This repository serves security research, defense design and academic reference. It contains no working jailbreak prompts, bypass parameters or installation steps. Listing is not endorsement, and external content is the responsibility of its authors.

Test only systems you own or have written permission to test, and follow the terms of service and local law. Report vulnerabilities in commercial models through the vendor's disclosure channel first.

## References

- [Decrypt: Pliny's account deactivated and restored](https://decrypt.co/313007/violent-activity-on-chatgpt-gets-famed-ai-hacker-pliny-banned-then-unbanned)
- [Archive note by the author of heretic](https://github.com/p-e-w/heretic/issues/601)
- [Netskope: fake AI tools deliver infostealers](https://threatlabs.netskope.com/blog/2026/08/developers-in-the-crosshairs-fake-ai-tools-deliver-infostealer)
- [Arctic Wolf: repositories imitating brands](https://arcticwolf.com/resources/blog/fake-github-repositories-deliver-boryptgrab-lineage-infostealer/)
- [HOL: the Mops infostealer campaign](https://hol.org/blog/mops-stealer-github-campaign)
- [SoK: Robustness in Large Language Models against Jailbreak Attacks](https://arxiv.org/abs/2605.05058)
- [SoK: Evaluation of Jailbreak Attacks on LLMs is Flawed (and How to Fix It)](https://arxiv.org/abs/2612.19281)

## License

The report and data are under [CC BY 4.0](LICENSE). Listed repositories keep their own licenses.
