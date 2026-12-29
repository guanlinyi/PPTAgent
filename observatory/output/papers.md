# AI 论文观测站 · 2026.12.22 — 12.28

研究精选 8 篇 · 社区热门 4 篇 · 去重后 12 篇。

热门取自 Hugging Face Daily Papers 本期 105 篇候选，票数和评论数均进入前 10% 后按票数取前四。数据为本期快照，研究数据来自作者，未经独立复现。

## Roll-JEPA · 机器人视觉压缩保留了抓取所需的关键特征

Roll-JEPA: Compressing the World Without Losing Control

研究精选

**问题**　机械臂抓杯子要看清把手的位置，背景颜色却很少影响动作。把所有细节都记下来会增加计算量。

**解决方案**　Roll-JEPA 根据一小段示范动作预测接下来的场景特征，同时学习该做什么动作，保留控制所需的信息。

**实验结果**　研究者只保留 384 个主成分中最主要的 32 个，策略在 120 次试验中仍成功了 113 次。

**值得关注**　它用实际操作检验压缩后还剩多少有用信息。挑选机器人视觉模型时，可以同时比较成功率和计算开销。

[论文 2612.37438](https://arxiv.org/abs/2612.37438) · [GitHub](https://github.com/teee000/Roll-JEPA) · [项目主页](https://teee000.github.io/Roll-JEPA/) · [原图 2 · 第 3 页](https://arxiv.org/pdf/2612.37438#page=3)

## DreamTamer · 视频世界模型需要准确还原机械臂动作的后果

DreamTamer: From Lucky Samples to Reliable Futures in Action Conditioned World Models

研究精选

**问题**　输入同样的画面和控制指令，生成模型有时预测抓取成功，有时却让物体留在原地。

**解决方案**　DreamTamer 把训练集中在决定交互结果的早期去噪步骤，同时评价画面相似度和机械臂运动。

**实验结果**　在 RoboArena 真实轨迹上，模型识别实际成功案例的召回率达到 90.6%，Ctrl-World 为 72.7%。

**值得关注**　只奖励画面相似度，模型可能靠少画机械臂运动拿高分。预测视频是否可信，要看它能否还原动作后果。

[论文 2612.39173](https://arxiv.org/abs/2612.39173) · [GitHub](https://github.com/robbyant-research/DreamTamer) · [项目主页](https://robbyant-research.github.io/DreamTamer-projpage/) · [原图 1 · 第 1 页](https://arxiv.org/pdf/2612.39173#page=1)

## L²WM · 视觉规划只更新局部变化，加快候选动作比较

The Geometry of Action-Induced Change in World Models

研究精选

**问题**　机器人规划动作时要反复推演。逐次重算完整场景很慢，过度简化又容易丢失物体的位置关系。

**解决方案**　L²WM 保留完整的场景特征，只用少数几个方向描述动作带来的变化，并随当前姿态调整这些方向。

**实验结果**　在四个视觉控制基准上，平均规划成功率达到 93.3%，比 LeWM 高 10 个百分点，平均规划速度约为其 9.66 倍。

**值得关注**　描述整个场景和描述一次动作造成的变化，需要的信息量可能差很多。这种差异给实时规划留下了加速空间。

[论文 2612.39633](https://arxiv.org/abs/2612.39633) · [GitHub](https://github.com/yupuyao/l2wm) · [项目主页](https://yupuyao.github.io/l2wm.github.io/) · [原图 1 · 第 1 页](https://arxiv.org/pdf/2612.39633#page=1)

## Close Encounters · 两个虚拟人靠局部观察完成协同接触

Close encounters: decentralized multi-agent policy learning for contact-rich embodied interaction

研究精选

**问题**　互相搀扶时，双方既要碰到指定部位，又要避免身体穿模。每个人只能看到局部信息。

**解决方案**　研究者先用单人动作数据建立共同的动作表示，再合成双人示范，让两个虚拟人通过交互练习协作。

**实验结果**　与仅用在线强化学习相比，两处接触任务的成功率从 40% 提高到 82%，四处接触任务从 20% 提高到 69%。

**值得关注**　单人动作可以帮助训练双人协作，减少采集成对示范的需求。实验使用虚拟人，实物机器人仍需验证。

[论文 2612.37736](https://arxiv.org/abs/2612.37736) · [GitHub](https://github.com/robincourant/close-encounters) · [项目主页](https://www.lix.polytechnique.fr/vista/projects/2026_closeencounters_courant/) · [原图 1 · 第 1 页](https://arxiv.org/pdf/2612.37736#page=1)

## Obs2Act · 机器人区分计划错误和感知错误，分别修复

Obs2Act: Co-Evolving Reusable Tools and Task Experience from Structured Execution Feedback

研究精选

**问题**　机械臂没能把物体放进抽屉，可能是步骤安排有误，也可能是看错了位置。只记一条文字经验很难修复测量问题。

**解决方案**　Obs2Act 记录每一步的观察、动作和结果。复盘时把策略问题写成经验，把感知问题转化为可检查的工具修改。

**实验结果**　在三项真实机器人任务中，经过三轮改进，整体成功率比纯文字记忆基线高 40 个百分点。

**值得关注**　它把改进落实到可复用的工具上。换用新相机视角或新物体后，还能继续检验这些工具是否有效。

[论文 2612.40783](https://arxiv.org/abs/2612.40783) · [原图 2 · 第 4 页](https://arxiv.org/pdf/2612.40783#page=4)

## AlienLab · 虚拟实验室用改写的规律检验 AI 的科学发现能力

AlienLab: Discovering Counterfactual Scientific Laws through Visually Grounded Experimentation

研究精选

**问题**　如果模型早已读过标准答案，就很难判断它有没有从实验现象中发现规律。

**解决方案**　AlienLab 在虚拟实验室里改写一到三条规律，让智能体操作仪器、观察结果，再用自己的假设预测新实验。

**实验结果**　研究覆盖 116 个实验室、348 个实例。研究者发现，部分模型会误读图像，声称并未改变的规律也发生了变化。

**值得关注**　评分同时检查新实验预测和已有实验证据。这样可以区分偶然猜对与真正找到支持假设的证据。

[论文 2612.37602](https://arxiv.org/abs/2612.37602) · [GitHub](https://github.com/AlienLab-Bench/AlienLab) · [项目主页](https://alienlab-bench.github.io) · [原图 1 · 第 1 页](https://arxiv.org/pdf/2612.37602#page=1)

## Multivac-RSI · 自动优化系统也能修改自己的搜索方法

Multivac-RSI: Enabling General Recursive Self-Improvement with a Unified Loop and Gate

研究精选

**问题**　优化程序通常按预先写好的流程搜索。换到新任务时，原来有效的搜索方法也可能需要调整。

**解决方案**　Multivac-RSI 允许系统重写优化过程，并通过统一接口把候选方案交给不同的设备或模拟环境运行。

**实验结果**　作者展示了科学发现、电脑操作、具身任务等场景中的实验。不同任务采用不同指标，没有统一的提升幅度。

**值得关注**　研究者可以固定实验环境，单独比较不同搜索方法。下一步值得检验额外的搜索成本是否换来了更好的结果。

[论文 2612.39353](https://arxiv.org/abs/2612.39353) · [GitHub](https://github.com/biuboomc/Multivac-RSI) · [项目主页](https://biuboomc.github.io/multivac-rsi-site) · [原图 2 · 第 6 页](https://arxiv.org/pdf/2612.39353#page=6)

## RUA-Arena · 机器人换到新环境，练习成果能保留多少？

RUA-Arena: Benchmarking Recursive Self-Improvement for Robot-Use Agents

研究精选

**问题**　在同一间房里反复练习，分数可能越来越高。换一个物体或改变任务规则后，经验还能不能用？

**解决方案**　RUA-Arena 先让智能体练习，再冻结积累的工具与记忆，最后改变场景、指令或机器人本体进行测试。

**实验结果**　研究者做了 4,410 次试验，比较 7 套系统在 3 个基础模型上的表现。最佳方案在留出测试中成功率达到 68.9%。

**值得关注**　换基础模型或限制实际运行时间后，领先方案会改变。选系统时，需要把练习成本和迁移表现放在一起比较。

[论文 2612.37516](https://arxiv.org/abs/2612.37516) · [GitHub](https://github.com/xwzhang221/RUA-Arena) · [项目主页](https://xwzhang221.github.io/RUA-Arena/) · [原图 2 · 第 3 页](https://arxiv.org/pdf/2612.37516#page=3)

## 3DGameAgentBench · 游戏新需求通过验收，旧功能仍可能失效

3DGameAgentBench: Evaluating Coding Agents under Changing Game Requirements

[社区热门 · 241 票 · 8 条评论](https://huggingface.co/papers/2612.41291)

**问题**　AI 给游戏增加新功能后，最后一次改动可能符合要求，但之前承诺的操作还能不能用？

**解决方案**　研究者保留每轮仍然生效的需求，交付时把这些旧测试和最后一轮的测试一起跑。

**实验结果**　在能复测旧需求、且通过了末轮测试的 53 个版本中，25 个有旧测试失败，16 个全部通过，12 个未能确定。

**值得关注**　只看最后一次改动，可能高估编程助手的交付质量。纳入旧需求后，排名前两位的方案交换了位置。

[论文 2612.41291](https://arxiv.org/abs/2612.41291) · [GitHub](https://github.com/suyoumo/3DGameAgentBench) · [项目主页](https://3dgameagentbench.github.io/) · [原图 6 · 第 9 页](https://arxiv.org/pdf/2612.41291#page=9)

## WebsiteBench · AI 看过网站操作，也可能写不出真正能保存数据的网页

WebsiteBench: Can AI Agents Rebuild Websites Through Browser Exploration?

[社区热门 · 237 票 · 12 条评论](https://huggingface.co/papers/2612.39766)

**问题**　仿制个人资料页时，按钮和原站长得一样，很难看出改完昵称、重新打开页面后，信息会不会丢。

**解决方案**　研究者让 AI 从浏览器试用参考站点，再独立写出可运行的版本。隐藏测试分别检查外观、操作和数据能否保留。

**实验结果**　在智能体已经探索过、需要保留操作结果的流程中，仍有 89.7% 没能正确复现。

**值得关注**　评测区分了两类失败。AI 可能没有发现某个功能，也可能试过却没写对。前者需要改进探索流程，后者需要加强功能测试。

[论文 2612.39766](https://arxiv.org/abs/2612.39766) · [GitHub](https://github.com/TIGER-AI-Lab/WebsiteBench) · [项目主页](https://website-bench.com/) · [原图 1 · 第 2 页](https://arxiv.org/pdf/2612.39766#page=2)

## MemoraX W1 · AI 助手压缩长期记忆，也会损失部分问答能力

Learning What to Remember: Dedicated Memory Writers for Long-Term AI Agents

[社区热门 · 222 票 · 11 条评论](https://huggingface.co/papers/2612.37536)

**问题**　助手需要记住过去对话中的关键事实。把整段历史存下来开销大，过度精简又会漏掉后面要用的信息。

**解决方案**　研究者训练专门的记忆写入模型，先提高后续回答的质量，再提高对记忆长度的要求，观察两者的取舍。

**实验结果**　在三组内部监测集上，效率版比质量版少用 52.1% 的记忆存储词元，离线问答均分下降 3.13 分。

**值得关注**　节省的是写入记忆的词元，整套系统的费用还取决于检索和回答。这个对照能帮助团队决定压缩到什么程度。

[论文 2612.37536](https://arxiv.org/abs/2612.37536) · [项目主页](https://www.memoraxai.com/) · [原图 6 · 第 17 页](https://arxiv.org/pdf/2612.37536#page=17)

## RSIBench · 智能体修改自己的工具流程后，做新任务未必更好

RSIBench: Can AI Agents Improve Their Own Harnesses?

[社区热门 · 193 票 · 11 条评论](https://huggingface.co/papers/2612.41450)

**问题**　智能体可以根据练习结果修改自己的工具和运行流程。练习题得分提高后，换一批题还能不能进步？

**解决方案**　研究者固定基础模型的参数，让智能体反复修改运行框架，只保留在练习中有提升的版本，再用未见任务验收。

**实验结果**　GPT-5.5 在全部留出任务上提高了 0.55 个百分点，但在科学类留出任务上下降了 8.33 个百分点。

**值得关注**　总分上涨可能掩盖某一类任务的退步。引入自动优化时，最好为不同业务各留一套不参与优化的测试。

[论文 2612.41450](https://arxiv.org/abs/2612.41450) · [GitHub](https://github.com/AgentExams/RSIBench) · [项目主页](https://rsigym.org/) · [原图 1 · 第 2 页](https://arxiv.org/pdf/2612.41450#page=2)
