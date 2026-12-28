<div align="center">

# Yifan Yang

**Senior Researcher at Microsoft Research Asia**  
Vision Computing Group · Shanghai

[![Microsoft Research](https://img.shields.io/badge/Microsoft_Research-Profile-5E5E5E?style=flat-square&logo=microsoft&logoColor=white)](https://www.microsoft.com/en-us/research/people/yifanyang/) [![Google Scholar](https://img.shields.io/badge/Google_Scholar-Publications-4285F4?style=flat-square&logo=googlescholar&logoColor=white)](https://scholar.google.com/citations?hl=en&user=u6QK7AkAAAAJ) [![Email](https://img.shields.io/badge/Email-yifyang29%40gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:yifyang29@gmail.com)


<a href="https://www.credly.com/badges/d9fd6cd8-e310-4e9b-9f63-ed7a3383fc85"><img src="https://images.credly.com/images/c07b41b9-ecce-4abb-8c72-41577d63b537/twitter_thumb_201604_blob" width="76" alt="Microsoft Global Hackathon 2026 1st Place Executive Challenge Winner badge"></a>&nbsp;<a href="https://www.credly.com/badges/0d80e26a-55ac-4877-ac84-b300b035f39c"><img src="https://images.credly.com/images/887fc783-850a-4d85-b806-cd6b5a996779/twitter_thumb_201604_blob" width="76" alt="Microsoft Global Hackathon 2026 Award Winner badge"></a>

</div>

My research focuses on **self-evolving AI systems**, **general-purpose agents**, and **foundation model post-training**, with a particular emphasis on bridging research innovation, open-source development, and real-world deployment.

At MSRA I lead the **recursive self-improvement (RSI)** research direction, spanning agent harnesses, tasks and rewards, data pipelines, and model training, and extending toward **AI4AI**: using AI systems to improve AI research and development itself. I am also a long-term contributor to Microsoft's first-party multimodal models, including **Phi-3.5 Vision** and **Phi-4-mini**.

**40+ peer-reviewed papers** at CVPR, ICCV, ECCV, NeurIPS, ICLR, ICML, and AAAI · **10+ international patents** as primary inventor · Technology transferred into GitHub Copilot, Azure AI Foundry, and Office.

I serve as an Area Chair for NeurIPS, ICML, ICLR, and ACL Rolling Review, and as a Senior Program Committee Member for AAAI.

I received the **[AAAI 2026 Outstanding Paper Award](https://aaai.org/about-aaai/aaai-awards/aaai-conference-paper-awards-and-recognition/)** and the **[WAIC 2026 Youth Outstanding Paper Nomination Award](https://sast.gov.cn/content.html?id=2069603927069859842&cid=1369180671829999617)** for **[LLM2CLIP](https://github.com/microsoft/LLM2CLIP)**. I lead the open-source project **[SkillOpt](https://github.com/microsoft/SkillOpt)**, which has **20K+ GitHub stars** and won the **Executive Challenges Winner Award** at the **2026 Microsoft Global Hackathon**. My project **[Resource2Skill](https://github.com/microsoft/Resource2Skill)** received the **Greater China Region Outstanding Project Award** and the **Shanghai Outstanding Project Award** at the same event.

## Featured open-source work

### Self-evolving agents

- **[SkillOpt](https://github.com/microsoft/SkillOpt)** — Trains reusable natural-language skills for frozen LLM agents through trajectory-driven optimization and validation-gated updates. Best or tied-best across **all 52 evaluated settings**. [![Stars](assets/stars/microsoft__SkillOpt.svg)](https://github.com/microsoft/SkillOpt/stargazers)<br>
  **NeurIPS 2026.** **Award:** 2026 Microsoft Global Hackathon — Executive Challenges Winner Award ([Credly badge](https://www.credly.com/badges/d9fd6cd8-e310-4e9b-9f63-ed7a3383fc85)). Named one of [Turing Post’s Best AI Research Papers of 2026](https://www.turingpost.com/p/best-ai-research-papers-2026).
- **[Resource2Skill](https://github.com/microsoft/Resource2Skill)** — Distills tutorials, videos, code, and other human-created multimodal resources into reusable, executable agent skills. [![Stars](assets/stars/microsoft__Resource2Skill.svg)](https://github.com/microsoft/Resource2Skill/stargazers)<br>
  **Awards:** 2026 Microsoft Global Hackathon — Greater China Region Outstanding Project Award; Shanghai Outstanding Project Award ([Credly badge](https://www.credly.com/badges/0d80e26a-55ac-4877-ac84-b300b035f39c)).
- **[SkillLens](https://github.com/microsoft/SkillLens)** — A systematic study of how model-generated skills are produced, consumed, and reused across the skill lifecycle. **NeurIPS 2026.** [![Stars](assets/stars/microsoft__SkillLens.svg)](https://github.com/microsoft/SkillLens/stargazers)
- **[Freehand](https://github.com/microsoft/FreeHand)** — A minimal agent harness that leaves the decisions to the model; highest score at the lowest cost in all 11 settings against Codex, Claude Code, Gemini CLI, OpenCode, Pi, and DeepSeek Harness. Selected for [alphaXiv’s Top 100 AI Papers in 2026](https://www.alphaxiv.org/abs/2612.the-top-100-ai-papers-in-2026); featured by [QbitAI (量子位)](https://mp.weixin.qq.com/s/wjtjogvmqj-6THBsHZxp4g). [Paper](https://arxiv.org/abs/2612.02442) [![Stars](assets/stars/microsoft__FreeHand.svg)](https://github.com/microsoft/FreeHand/stargazers)
- **[EnvOpt](https://github.com/microsoft/EnvOpt)** — Builds targeted training environments from a policy's failures and trains it with online RL; +16.2 points on average for Qwen3-4B across τ²-Bench, BFCL-v4, and AppWorld. [Paper](https://arxiv.org/abs/2611.41901) [![Stars](assets/stars/microsoft__EnvOpt.svg)](https://github.com/microsoft/EnvOpt/stargazers)
- **[EvalOpt](https://github.com/microsoft/EvalOpt)** — Evolves evaluators for open-ended tasks from pairwise human preferences; raises held-out human agreement from 61.5% to 69.6% across 19 domains. [Paper](https://arxiv.org/abs/2612.02431) [![Stars](assets/stars/microsoft__EvalOpt.svg)](https://github.com/microsoft/EvalOpt/stargazers)

### Multimodal learning and generation

- **[AesCode](https://github.com/microsoft/AesCode)** — Generates editable, verifiable visual artifacts as code, using image guidance and decoupled cross-modal rewards. **arXiv preprint, 2026.** [Paper](https://arxiv.org/abs/2610.18860) [![Stars](assets/stars/microsoft__AesCode.svg)](https://github.com/microsoft/AesCode/stargazers)
- **[ReDeck](https://github.com/microsoft/ReDeck)** — Step-level, render-grounded refinement for document-to-slide generation: every atomic edit is followed by renderer feedback. **arXiv preprint, 2026.** [Paper](https://arxiv.org/abs/2609.00194) [![Stars](assets/stars/microsoft__ReDeck.svg)](https://github.com/microsoft/ReDeck/stargazers)
- **[LLM2CLIP](https://github.com/microsoft/LLM2CLIP)** — Uses large language models as textual teachers to improve vision-language representation learning. **[AAAI 2026 Outstanding Paper Award](https://aaai.org/about-aaai/aaai-awards/aaai-conference-paper-awards-and-recognition/)** and **[WAIC 2026 Youth Outstanding Paper Nomination Award](https://sast.gov.cn/content.html?id=2069603927069859842&cid=1369180671829999617)**; **[300K+ Hugging Face downloads](https://huggingface.co/collections/microsoft/llm2clip-672323a266173cfa40b32d4c)**, and the technique now serves as the visual-pretraining approach for Phi-4-mini. [![Stars](assets/stars/microsoft__LLM2CLIP.svg)](https://github.com/microsoft/LLM2CLIP/stargazers)
- **[World-R1](https://github.com/microsoft/World-R1)** — Reinforces 3D constraints in text-to-video generation with camera-aware initialization and 3D-aware rewards. **ICML 2026.** [![Stars](assets/stars/microsoft__World-R1.svg)](https://github.com/microsoft/World-R1/stargazers)
- **[Latent Spatial Memory](https://github.com/microsoft/LatentSpatialMemory)** — Persistent latent 3D scene memory for video world models: **10.57× faster generation** and **55× lower 3D-cache memory**. [![Stars](assets/stars/microsoft__LatentSpatialMemory.svg)](https://github.com/microsoft/LatentSpatialMemory/stargazers)
- **[RAS](https://github.com/microsoft/RAS)** — Region-adaptive, training-free sampling for efficient diffusion-transformer inference. **CVPR 2026.** [![Stars](assets/stars/microsoft__RAS.svg)](https://github.com/microsoft/RAS/stargazers)

### Benchmarks and evaluation

- **[BizGenEval](https://github.com/microsoft/BizGenEval)** — A systematic benchmark for commercial visual content generation, now used as a reward and evaluation system in Microsoft PowerPoint. [![Stars](assets/stars/microsoft__BizGenEval.svg)](https://github.com/microsoft/BizGenEval/stargazers)
- **[AVGen-Bench](https://github.com/microsoft/AVGen-Bench)** — Task-driven, multi-granular evaluation for text-to-audio-video generation. [![Stars](assets/stars/microsoft__AVGen-Bench.svg)](https://github.com/microsoft/AVGen-Bench/stargazers)

## News, talks & interviews

- **Dec 2026 · Paper acceptances:** 7 papers accepted to **ICLR 2027**.
- **Dec 2026 · Recognition:** [SkillOpt](https://github.com/microsoft/SkillOpt) named one of [Turing Post’s Best AI Research Papers of 2026](https://www.turingpost.com/p/best-ai-research-papers-2026); [Freehand](https://github.com/microsoft/FreeHand) selected for [alphaXiv’s Top 100 AI Papers in 2026](https://www.alphaxiv.org/abs/2612.the-top-100-ai-papers-in-2026).
- **Dec 2026 · Interview:** [Sinovum (新物种): “Without People, There Is No RSI”](https://mp.weixin.qq.com/s/ihwlSne37_8JP5CXKzAz0g).
- **Dec 2026 · Talks:** "Closed-Loop AI Self-Evolution: From Skills and Harnesses to Model Training and Evaluation" at [AICon Beijing 2026](https://aicon.infoq.cn/2026/beijing/speaker/10909) (Dec 18–19), and an invited talk at the [Coding Agent workshop of the 2026 China AI Agent Conference (AgenticAICon)](https://mp.weixin.qq.com/s/HCSaj2Zj5s4cOIi6OxjsXg) in Beijing (Dec 15).
- **Dec 2026 · Interview:** [Dingjiao One (定焦One) feature on recursive self-improvement (RSI)](https://mp.weixin.qq.com/s/zLq99rC_3mpLgwFUKOXgUw).
- **Dec 2026 · Open-source releases:** [Freehand](https://github.com/microsoft/FreeHand) ([QbitAI coverage](https://mp.weixin.qq.com/s/wjtjogvmqj-6THBsHZxp4g)), [EnvOpt](https://github.com/microsoft/EnvOpt), and [EvalOpt](https://github.com/microsoft/EvalOpt).
- **Nov 2026 · InfoQ interview:** ["From Executing Tasks to Finding Problems: Self-Evolving Agents Still Need Research Taste"](https://mp.weixin.qq.com/s/LO-kPlcVakcx7pwlx_ZBYQ), ahead of AICon Beijing 2026.
- **Nov 2026 · Paper acceptance:** [ReasonGen-R1](https://arxiv.org/abs/2505.24875) accepted to **TMLR 2026**.
- **Oct 2026 · Paper acceptances:** 4 papers accepted to **NeurIPS 2026**.
- **Aug 2026 · Paper acceptances:** 2 papers accepted to **EMNLP 2026**.
- **Jul 2026 · Paper acceptances:** 5 papers accepted to **ECCV 2026**.
- **Jul 2026 · Invited talk, "From Skill Understanding to Skill Optimization: Controllable Text-Space Training for Self-Evolving Agents":** presented at [CCF SPP](https://mp.weixin.qq.com/s?__biz=MjM5MTY5ODE4OQ==&mid=2651634476&idx=3&sn=5f7f21642eebc226d316059bf4959c74&chksm=bcf6f81b5e364578d58b8d270a881a6fde90e74fb5b0d614ee4b56f9e6ba99c09fa9defb53c5) and at [Zhiyuan College, Shanghai Jiao Tong University](https://mp.weixin.qq.com/s?__biz=MzUxNzE2NjUyMw==&mid=2247515373&idx=1&sn=8fa6090644f8b680d33350a747aff69d).
- **Jun 2026 · Microsoft Research Asia Live Talk:** [An In-Depth Look at SkillOpt](https://www.zhihu.com/pin/2050730898459571955).
- **Jun 2026 · China Agent Conference:** gave an invited talk and chaired the [technical workshop on Agent Skills](https://baijiahao.baidu.com/s?id=1868887428155963787).
- **Jun 2026 · Galaxy Workshop:** invited talk, ["How Do Agent Skills Self-Evolve?"](https://www.xiaohongshu.com/explore/6a1fdfa0000000002201a563).
- **Jun 2026 · Paper acceptances:** 6 papers accepted to **ICML 2026**.
- **Jan 2026 · LLM2CLIP:** received the [AAAI 2026 Outstanding Paper Award](https://aaai.org/about-aaai/aaai-awards/aaai-conference-paper-awards-and-recognition/) ([media coverage](https://zhuanlan.zhihu.com/p/1997722412821787490)), and presented in a [BAAI Community live talk](https://blog.csdn.net/BAAIBeijing/article/details/157454244) on the frontiers of multimodal representation.

## Academic service

- **Area Chair:** NeurIPS, ICML, ICLR, and ACL Rolling Review
- **Senior Program Committee Member:** AAAI
- **Program Committee / Reviewer:** CVPR, ICCV, ECCV, SIGGRAPH, WAICA, BMVC, NeurIPS, ICLR, ICML, IJCAI, ACL, EMNLP, AISTATS, and WACV
- **Journal Reviewer:** IJCV, IEEE TMM, TMLR, and Artificial Intelligence (AIJ)

## Collaboration

I maintain long-standing research collaborations with Tsinghua, Peking University, Fudan, Shanghai Jiao Tong, and Tongji, and have mentored **30+ master's and Ph.D. students** — many now pursuing Ph.D.s or faculty positions at top North American universities, or working at NVIDIA, Meta, Alibaba Qwen, and Tencent Hunyuan. Always open to conversations about self-evolving agents and multimodal generation — reach me at [yifyang29@gmail.com](mailto:yifyang29@gmail.com).
