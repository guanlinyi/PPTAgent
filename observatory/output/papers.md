# AI 论文观测站 · 2026.12.22 — 12.28

以下结果来自论文作者，未经独立复现。

## Roll-JEPA · 机器人视觉压缩保留了抓取所需的关键特征

Roll-JEPA: Compressing the World Without Losing Control

**问题**　机械臂抓杯子要看清把手的位置，背景颜色却很少影响动作。把所有细节都记下来会增加计算量。

**解决方案**　Roll-JEPA 根据一小段示范动作预测接下来的场景特征，同时学习该做什么动作，保留控制所需的信息。

**实验结果**　研究者只保留 384 个主成分中最主要的 32 个，策略在 120 次试验中仍成功了 113 次。

**值得关注**　它用实际操作检验压缩后还剩多少有用信息。挑选机器人视觉模型时，可以同时比较成功率和计算开销。

[论文 2612.37438](https://arxiv.org/abs/2612.37438) · [GitHub](https://github.com/teee000/Roll-JEPA) · [项目主页](https://teee000.github.io/Roll-JEPA/) · [原图 2 · 第 3 页](https://arxiv.org/pdf/2612.37438#page=3)

## DreamTamer · 视频世界模型需要准确还原机械臂动作的后果

DreamTamer: From Lucky Samples to Reliable Futures in Action Conditioned World Models

**问题**　输入同样的画面和控制指令，生成模型有时预测抓取成功，有时却让物体留在原地。

**解决方案**　DreamTamer 把训练集中在决定交互结果的早期去噪步骤，同时评价画面相似度和机械臂运动。

**实验结果**　在 RoboArena 真实轨迹上，模型识别实际成功案例的召回率达到 90.6%，Ctrl-World 为 72.7%。

**值得关注**　只奖励画面相似度，模型可能靠少画机械臂运动拿高分。预测视频是否可信，要看它能否还原动作后果。

[论文 2612.39173](https://arxiv.org/abs/2612.39173) · [GitHub](https://github.com/robbyant-research/DreamTamer) · [项目主页](https://robbyant-research.github.io/DreamTamer-projpage/) · [原图 1 · 第 1 页](https://arxiv.org/pdf/2612.39173#page=1)

## L²WM · 视觉规划只更新局部变化，加快候选动作比较

The Geometry of Action-Induced Change in World Models

**问题**　机器人规划动作时要反复推演。逐次重算完整场景很慢，过度简化又容易丢失物体的位置关系。

**解决方案**　L²WM 保留完整的场景特征，只用少数几个方向描述动作带来的变化，并随当前姿态调整这些方向。

**实验结果**　在四个视觉控制基准上，平均规划成功率达到 93.3%，比 LeWM 高 10 个百分点，平均规划速度约为其 9.66 倍。

**值得关注**　描述整个场景和描述一次动作造成的变化，需要的信息量可能差很多。这种差异给实时规划留下了加速空间。

[论文 2612.39633](https://arxiv.org/abs/2612.39633) · [GitHub](https://github.com/yupuyao/l2wm) · [项目主页](https://yupuyao.github.io/l2wm.github.io/) · [原图 1 · 第 1 页](https://arxiv.org/pdf/2612.39633#page=1)

## Close Encounters · 两个虚拟人靠局部观察完成协同接触

Close encounters: decentralized multi-agent policy learning for contact-rich embodied interaction

**问题**　互相搀扶时，双方既要碰到指定部位，又要避免身体穿模。每个人只能看到局部信息。

**解决方案**　研究者先用单人动作数据建立共同的动作表示，再合成双人示范，让两个虚拟人通过交互练习协作。

**实验结果**　与仅用在线强化学习相比，两处接触任务的成功率从 40% 提高到 82%，四处接触任务从 20% 提高到 69%。

**值得关注**　单人动作可以帮助训练双人协作，减少采集成对示范的需求。实验使用虚拟人，实物机器人仍需验证。

[论文 2612.37736](https://arxiv.org/abs/2612.37736) · [GitHub](https://github.com/robincourant/close-encounters) · [项目主页](https://www.lix.polytechnique.fr/vista/projects/2026_closeencounters_courant/) · [原图 1 · 第 1 页](https://arxiv.org/pdf/2612.37736#page=1)

## Obs2Act · 机器人区分计划错误和感知错误，分别修复

Obs2Act: Co-Evolving Reusable Tools and Task Experience from Structured Execution Feedback

**问题**　机械臂没能把物体放进抽屉，可能是步骤安排有误，也可能是看错了位置。只记一条文字经验很难修复测量问题。

**解决方案**　Obs2Act 记录每一步的观察、动作和结果。复盘时把策略问题写成经验，把感知问题转化为可检查的工具修改。

**实验结果**　在三项真实机器人任务中，经过三轮改进，整体成功率比纯文字记忆基线高 40 个百分点。

**值得关注**　它把改进落实到可复用的工具上。换用新相机视角或新物体后，还能继续检验这些工具是否有效。

[论文 2612.40783](https://arxiv.org/abs/2612.40783) · [原图 2 · 第 4 页](https://arxiv.org/pdf/2612.40783#page=4)

## AlienLab · 虚拟实验室用改写的规律检验 AI 的科学发现能力

AlienLab: Discovering Counterfactual Scientific Laws through Visually Grounded Experimentation

**问题**　如果模型早已读过标准答案，就很难判断它有没有从实验现象中发现规律。

**解决方案**　AlienLab 在虚拟实验室里改写一到三条规律，让智能体操作仪器、观察结果，再用自己的假设预测新实验。

**实验结果**　研究覆盖 116 个实验室、348 个实例。研究者发现，部分模型会误读图像，声称并未改变的规律也发生了变化。

**值得关注**　评分同时检查新实验预测和已有实验证据。这样可以区分偶然猜对与真正找到支持假设的证据。

[论文 2612.37602](https://arxiv.org/abs/2612.37602) · [GitHub](https://github.com/AlienLab-Bench/AlienLab) · [项目主页](https://alienlab-bench.github.io) · [原图 1 · 第 1 页](https://arxiv.org/pdf/2612.37602#page=1)

## Multivac-RSI · 自动优化系统也能修改自己的搜索方法

Multivac-RSI: Enabling General Recursive Self-Improvement with a Unified Loop and Gate

**问题**　优化程序通常按预先写好的流程搜索。换到新任务时，原来有效的搜索方法也可能需要调整。

**解决方案**　Multivac-RSI 允许系统重写优化过程，并通过统一接口把候选方案交给不同的设备或模拟环境运行。

**实验结果**　作者展示了科学发现、电脑操作、具身任务等场景中的实验。不同任务采用不同指标，没有统一的提升幅度。

**值得关注**　研究者可以固定实验环境，单独比较不同搜索方法。下一步值得检验额外的搜索成本是否换来了更好的结果。

[论文 2612.39353](https://arxiv.org/abs/2612.39353) · [GitHub](https://github.com/biuboomc/Multivac-RSI) · [项目主页](https://biuboomc.github.io/multivac-rsi-site) · [原图 2 · 第 6 页](https://arxiv.org/pdf/2612.39353#page=6)

## RUA-Arena · 机器人换到新环境，练习成果能保留多少？

RUA-Arena: Benchmarking Recursive Self-Improvement for Robot-Use Agents

**问题**　在同一间房里反复练习，分数可能越来越高。换一个物体或改变任务规则后，经验还能不能用？

**解决方案**　RUA-Arena 先让智能体练习，再冻结积累的工具与记忆，最后改变场景、指令或机器人本体进行测试。

**实验结果**　研究者做了 4,410 次试验，比较 7 套系统在 3 个基础模型上的表现。最佳方案在留出测试中成功率达到 68.9%。

**值得关注**　换基础模型或限制实际运行时间后，领先方案会改变。选系统时，需要把练习成本和迁移表现放在一起比较。

[论文 2612.37516](https://arxiv.org/abs/2612.37516) · [GitHub](https://github.com/xwzhang221/RUA-Arena) · [项目主页](https://xwzhang221.github.io/RUA-Arena/) · [原图 2 · 第 3 页](https://arxiv.org/pdf/2612.37516#page=3)
