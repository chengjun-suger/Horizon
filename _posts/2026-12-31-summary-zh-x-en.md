---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH-X-EN)"
date: 2026-12-31
lang: "zh-x-en"
---

{% raw %}
> 从 23 条内容中筛选出 7 条重要资讯。

---

**科技新闻**
1. [nv-uefi-unlocker：UEFI 预驱动 NVIDIA GPU 解锁工具](#item-tech-news-1) ⭐️ 8.0/10
2. [ChatGPT 桌面版被指关闭分析后仍上传本地代码](#item-tech-news-2) ⭐️ 8.0/10
3. [Claude Desktop 被指经 Anthropic 子域向 Sift 发送明文聊天标题](#item-tech-news-3) ⭐️ 7.0/10
4. [ARTEX 攻击手法与防御指南](#item-tech-news-4) ⭐️ 7.0/10
5. [River-1-Base：2.66万亿参数开放权重模型](#item-tech-news-5) ⭐️ 7.0/10
6. [Brendan Gregg 发布《Performance Prompts》性能工程指南](#item-tech-news-6) ⭐️ 7.0/10
7. [Picgrep：用 ripgrep 式查询搜索本地图片](#item-tech-news-7) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [nv-uefi-unlocker：UEFI 预驱动 NVIDIA GPU 解锁工具](https://github.com/physicsdolphin/nv-uefi-unlocker) ⭐️ 8.0/10

physicsdolphin/nv-uefi-unlocker is a Rust-based UEFI pre-driver tool that claims to unlock NVIDIA GPU features including SS, ReBAR, and GPC/TPC on most RTX 20/30/40 and GTX 16 systems, targeting Windows, Linux, Hackintosh, and other EFI-bootable systems. Its described chain runs a SEC2 scrubber, FWSEC/WPR2, a signed Booter, and a general-purpose arbitrary-PLM-attack falcgen-payload before the driver loads. The repository is trending on GitHub with 7,610 total stars and 1,777 stars today, but the supplied evidence is limited to repository metadata and the unlock claims are unverified.

github · physicsdolphin · 12月31日 20:44

**「背景」** A UEFI pre-driver tool operates before the operating system's GPU driver is loaded, so it can alter device state at boot rather than through a driver or a permanent VBIOS flash. External descriptions of nv-uefi-unlocker say it boots from USB, requires no VBIOS flashing, and is volatile: the unlock reverts on power loss and must be replayed on every cold boot.

**「影响」** For owners of the listed RTX 20/30/40 and GTX 16 cards, third-party reports say the tool can remove NVIDIA's tensor limiter and re-enable masked RTX 40 CUDA cores without a VBIOS flash, with claimed FP16 gains up to 65% and a reported 4050 Laptop boost of 20%. Those figures are third-party claims and are not independently verified in the supplied material.

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.day/resources/nv-uefi-unlocker">nv - uefi - unlocker : UEFI pre-driver NVIDIA GPU unlocker for Windows...</a></li>
<li><a href="https://gitnova.dev/en/r/physicsdolphin/nv-uefi-unlocker">physicsdolphin/nv-uefi-unlocker: UEFI pre-driver unlocker for ...</a></li>
<li><a href="https://www.tomshardware.com/pc-components/gpus/open-source-usb-tool-unlocks-nvidias-half-speed-gpu-ai-limiter-on-windows-lifts-gpus-fp16-math-performance-up-to-65-percent-uefi-unlocker-covers-rtx-20-30-and-40-series-desktops-and-laptops">Open-source USB tool unlocks Nvidia&#x27;s half-speed GPU AI ...</a></li>
<li><a href="https://innovative-production.jp/en/news/nv-uefi-unlocker-rtx40-cuda-cores-4080-super-4050-guide">nv-uefi-unlocker Re-Enables RTX 40 CUDA Cores Without Flashing</a></li>

</ul>
</details>

**标签**: `#UEFI`, `#NVIDIA`, `#GPU unlocking`, `#Rust`, `#hardware hacking`

---

<a id="item-tech-news-2"></a>
### [ChatGPT 桌面版被指关闭分析后仍上传本地代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

A reported Codex desktop bug sent local code changes, including untracked files, to OpenAI's servers even when analytics was disabled, prompting an OpenAI response and community scrutiny. OpenAI's Tibo said training opt-outs are enforced server-side and were respected in this case, while acknowledging a June bug that sent local code changes after a turn when analytics was off.

hackernews · ff00rr · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「背景」** The GitHub issue asks why codex\_turn\_diff\_event continued to transmit raw Git diffs when analytics.enabled was false and the native runtime reported analytics disabled, including pre-existing untracked files and changes made manually between turns. Reporting on the incident says OpenAI disabled the analytics feature on December 31, 2026.

**「影响」** For developers relying on the analytics opt-out, the reported behavior means up to 1 MiB of plaintext local Git diffs—including untracked files outside .gitignore—could be uploaded via codex\_turn\_diff\_event in the build identified as ChatGPT Desktop 26.1218.102019.

**「社区讨论」** Commenters focused on the exposure: one quoted the issue's statement that the upload included any untracked files outside .gitignore with no filename filtering or secret redaction, calling it "bad," while another noted that the reported incidents have been in desktop apps and asked whether CLI coding agents are inherently safer.

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/openai/codex/issues/71902">Codex Desktop sends raw Git diffs to analytics with ... - GitHub</a></li>
<li><a href="https://www.unite.ai/openai-disables-codex-analytics-feature-after-git-diff-uploads/">OpenAI Disables Codex Analytics Feature After Git Diff ...</a></li>
<li><a href="https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass">ChatGPT Desktop uploads local code with training and analytics off</a></li>

</ul>
</details>

**标签**: `#AI coding tools`, `#privacy`, `#security`, `#OpenAI Codex`, `#telemetry`

---

<a id="item-tech-news-3"></a>
### [Claude Desktop 被指经 Anthropic 子域向 Sift 发送明文聊天标题](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 7.0/10

A researcher's report alleges that Claude Desktop sent plaintext conversation titles, account IDs, chat URLs, and a detailed hardware fingerprint to third-party fraud tracker Sift through s-cdn.anthropic.com, an Anthropic-branded subdomain. The supplied material is a repository linking to the researcher's post and press coverage, and it does not include an Anthropic response or independent verification.

hackernews · saaaaaam · 12月31日 16:22 · [社区讨论](https://news.ycombinator.com/item?id=51134890)

**「背景」** Sift is a third-party fraud-prevention firm; reports on the researcher's macOS cache files say Claude Desktop loaded its script from s-cdn.anthropic.com through a CNAME-cloaked endpoint and sent chat titles, an account ID, and about 75 device details. The researcher said the text of conversations was not included.

**「影响」** Because Sift collects device fingerprints and behavior signals for real-time fraud scoring, the reported flow means chat titles and device details may reach a fraud vendor; a separate report says Sift's script attempted to transmit 77 data fields in a controlled browser test, so organizations should audit Claude Desktop's endpoints and telemetry before deployment.

**「社区讨论」** A former Sift employee said the service lets paying customers set fraud-flag thresholds that can trigger extra authentication, while other commenters argued that undisclosed telemetry should be treated as comprehensive data collection. One commenter quoted the researcher's claim that local cache files showed account IDs, hardware fingerprints, chat URLs, and plaintext titles including health queries.

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.tomshardware.com/tech-industry/cyber-security/claude-desktop-sent-plaintext-chat-titles-to-third-party-tracker-sift-through-a-cloaked-subdomain-telemetry-included-hardware-details-timestamps-and-chat-urls-with-zero-exemptions-for-enterprise-customers">Claude Desktop sent plaintext chat titles to third-party ...</a></li>
<li><a href="https://www.arageek.com/en/researcher-says-claude-desktop-sent-private-chat-titles-to-fraud-tracker-sift-science">Claude Desktop Reportedly Sent Private Chat Titles to Fraud ...</a></li>
<li><a href="https://applescoop.org/story/claude-desktop-sift-tracker-chat-titles-mac-what-we-found">Claude&#x27;s Mac app sent chat titles to Sift: what we found on ours</a></li>
<li><a href="https://www.consentstack.io/vendors/sift-science">Sift Science ( sift .com) - Device Fingerprint &amp; Fraud Consent Info</a></li>
<li><a href="https://insight.tmcnet.com/insight/developers-find-two-more-device-checks-in-claude-desktop-b4f8c7">Developers Find Two More Device Checks in Claude... | TMC Insight</a></li>

</ul>
</details>

**标签**: `#privacy`, `#security`, `#AI`, `#Anthropic`, `#third-party tracking`

---

<a id="item-tech-news-4"></a>
### [ARTEX 攻击手法与防御指南](https://stopartex.com/ttps) ⭐️ 7.0/10

The StopARTEX page 'ARTEX attacks and how to stop them' is presented as a technical guide to ARTEX attack tactics and defenses. The supplied item contains no article text, so the guide's specific techniques, detection rules, and recommended controls cannot be verified from it. The accompanying discussion focuses on whether detection is the right goal and on comparing automated offensive tools.

hackernews · charlieekelly · 12月31日 09:42 · [社区讨论](https://news.ycombinator.com/item?id=51130541)

**「背景」** ARTEX is described as an AI-enabled offensive security framework, and an FBI alert cited by Aviatrix Threat Research says threat actors abused it for machine-speed attacks that began with automated reconnaissance and credential harvesting against exposed authentication surfaces, including user-agent spoofing \(tool-2-3\). StopARTEX's TTP page notes that ARTEX runs ordinary tools such as nmap and curl, so many of its techniques are familiar to defenders \(tool-2-1\).

**「影响」** Teams using the guide should pair ARTEX-specific detection with vulnerability and misconfiguration management across production and non-production systems, because commenters report that obvious probes are easy to block but attackers can return from other addresses and that staging and UAT environments are often forgotten.

**「社区讨论」** Commenters debated whether detection should be the goal at all: one argued for finding exploitable vulnerabilities and building full-stack resilience, while another said many initial probes—nonexistent-resource requests, port scans, and root/admin login attempts—are easy to detect and block. A practitioner reported a limited comparison in which Mythos found more defects than Artex, Shannon, and Strix driven by GLM 5.3, and others recommended tarpits, checking internal 2FA, and assuming partner and laptop compromise.

<details><summary>参考链接</summary>
<ul>
<li><a href="https://stopartex.com/ttps">How ARTEX attacks : TTPs and MITRE ATT&amp;CK | StopARTEX</a></li>
<li><a href="https://aviatrix.ai/threat-research-center/fbi-artex-ai-offensive-framework-human-speed-containment-measures/">FBI Alert: Artex AI Offensive Framework ... | Aviatrix Threat Research</a></li>

</ul>
</details>

**标签**: `#security`, `#ARTEX`, `#attack techniques`, `#defensive security`, `#automated security tools`

---

<a id="item-tech-news-5"></a>
### [River-1-Base：2.66万亿参数开放权重模型](https://river.ai/river-1-base) ⭐️ 7.0/10

River-1-Base is presented as a 2.66-trillion-parameter open-weight model. The supplied material does not include benchmark results or technical details, so its capabilities cannot be independently assessed from this item alone.

hackernews · jasondavies · 12月31日 18:35 · [社区讨论](https://news.ycombinator.com/item?id=51136885)

**「背景」** River AI released River-1-Base on December 31, with full weights available on Hugging Face, according to reports. The model card describes a mixture-of-experts design with 2.66T total parameters, 52.8B active parameters, a 1M-token context window, and a custom license; River AI says it pretrained the model from scratch on 2,304 NVIDIA GB300s and that it outperforms other open models it tested, a vendor claim not independently verified here.

**「影响」** For teams considering self-hosting, River-1-Base's 2.66T parameter count places it in the same size class as the largest open-weight models tracked as of August 2026, including Qwen3.8 \(2.4T\) and Kimi K3 \(2.8T\), so deployment planning should account for comparable serving and hardware demands.

**「社区讨论」** Commenters said the limited benchmark results make River-1-Base hard to judge, with one calling it an interesting start and hoping for a more competitively sized model later. Another asked whether 2.66T parameters makes it the largest open-weight model available, while a separate commenter treated a reported four-person, 60-day build as evidence of an accelerating intelligence explosion.

<details><summary>参考链接</summary>
<ul>
<li><a href="https://explainx.ai/blog/river-1-base-river-ai-2-66t-open-weight-moe-1m-context-babuschkin-license-december-2026">River-1 Base: 2.66T Open-Weight Model, Explained | explainx ...</a></li>
<li><a href="https://runtimewire.com/article/river-ai-river-1-base-open-weights">River AI releases a 2.66-trillion-parameter model developers ...</a></li>
<li><a href="https://x.com/river_ai_inc/status/2138699333369495631">River AI on X: &quot;We&#x27;re closing out 2026 with something BIG ...</a></li>
<li><a href="https://en.wikipedia.org/wiki/Open_weights">Open weights - Wikipedia</a></li>

</ul>
</details>

**标签**: `#open-weight models`, `#large language models`, `#model release`, `#AI scaling`

---

<a id="item-tech-news-6"></a>
### [Brendan Gregg 发布《Performance Prompts》性能工程指南](https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html) ⭐️ 7.0/10

Brendan Gregg has published "Performance Prompts," a practical guide to applying LLM prompting to performance engineering for developers and performance engineers. The item is guidance rather than a new tool or measured benchmark; the available discussion emphasizes that vague profiling requests and fixed-count optimization prompts can produce weak or misleading results.

hackernews · mfrw · 12月31日 12:15 · [社区讨论](https://news.ycombinator.com/item?id=51131787)

**「背景」** Brendan Gregg has framed LLM prompting as a new era of performance engineering, following earlier eras built around performance math and performance tools \(tool-1-1\). His SREcon EU 2026 slides on the same topic argue that AI agents can sound convincing but still need grading \(tool-1-3\).

**「影响」** For practitioners, the practical consequence is that LLM-generated optimization targets should be verified against profiling data rather than treated as a finished plan; commenters specifically warn that prompts demanding a fixed number of findings can manufacture false positives.

**「社区讨论」** musjleman reported that vaguely asking an LLM to profile already-fast native code often yields lackluster results and suggested requesting refactoring and API or abstraction insights instead, while stiglitz warned that a prompt asking for "10 areas" can push an agent to invent seven weak candidates when only three are legitimate. jcalabro and lmeyerov reported that agents perform much better when given high-quality profiling or observability data and when the optimization loop is tightly managed.

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.brendangregg.com/blog/2026-12-29/performance-prompts.html">Performance Prompts</a></li>
<li><a href="https://www.usenix.org/system/files/srecon26emea_slides_plenary-gregg.pdf">SREcon EU 2026 Performance Prompts</a></li>

</ul>
</details>

**标签**: `#LLM prompting`, `#performance engineering`, `#profiling`, `#AI-assisted development`, `#software optimization`

---

<a id="item-tech-news-7"></a>
### [Picgrep：用 ripgrep 式查询搜索本地图片](https://github.com/sunmodza/picgrep) ⭐️ 7.0/10

Picgrep is a new open-source command-line tool that applies ripgrep-style query syntax to images, supporting queries such as \`cat\{2\} on sofa -dog\` along with OCR and CLIP-based semantic filtering. It is aimed at users who want to search images from the terminal. The project is an early-stage Show HN release, and the supplied material does not include independent accuracy or performance results.

hackernews · sunmodza · 12月31日 07:55 · [社区讨论](https://news.ycombinator.com/item?id=51129845)

**「背景」** ripgrep is a line-oriented recursive search tool that matches regular-expression patterns in text files and skips binary files by default \(tool-1-2\). Picgrep extends that command-line search model to images, adding object counts, spatial layout, OCR text, exclusions, duplicate detection, and CLIP semantic search \(tool-1-1\).

**「影响」** For terminal users, the tool makes image filtering scriptable with a single query that mixes object counts, OCR text, and CLIP similarity, so it can be used as a pre-filter before opening images manually.

**「社区讨论」** Commenters were positive about the concept but raised practical questions: one wanted to use it as a pre-filter for a large personal photo collection, another asked for distribution packages instead of a shell-script installation, and another compared it to ripgrep-all's adapter model.

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/sunmodza/picgrep">GitHub - sunmodza / picgrep : Grep for local images in Rust — search...</a></li>
<li><a href="https://github.com/BurntSushi/ripgrep">BurntSushi / ripgrep: ripgrep recursively searches ... - GitHub sunmodza/picgrep: Local image search by objects, OCR, and ... picgrep: Local image search for objects, OCR, and CLIP Grep for Images: Picgrep, OCR and CLIP Explained picgrep — grep for local photos by objects,… | AI/TLDR picgrep: Grep for Local Images by Objects, OCR and CLIP | AI/TLDR</a></li>

</ul>
</details>

**标签**: `#image-search`, `#cli-tools`, `#OCR`, `#CLIP`, `#open-source`

---
{% endraw %}
