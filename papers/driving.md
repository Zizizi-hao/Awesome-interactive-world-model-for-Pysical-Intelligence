<!-- 本文件由 scripts/generate_readme.py 从 data.yaml 自动生成，请勿手动编辑 -->

# 自动驾驶 Autonomous Driving

[返回首页](../README.md) · [English](driving.en.md)

📊 共收录 **160** 篇工作 ｜ 最后更新：2026-12-14

## 按研究问题浏览

| 主题 | 研究问题 | 篇数 |
| :--- | :--- | ---: |
| [可控驾驶场景生成](#可控驾驶场景生成) | 如何根据自车动作或场景条件预测交通变化？ | 21 |
| [闭环仿真](#闭环仿真) | 如何让仿真环境中的车辆和传感器响应驾驶策略？ | 20 |
| [驾驶规划与决策](#驾驶规划与决策) | 如何预测不同驾驶决策的后果并选择轨迹？ | 58 |
| [3D / 4D 场景建模](#3d--4d-场景建模) | 如何重建道路场景并预测物体将占据哪些空间？ | 21 |
| [数据生成与增强](#数据生成与增强) | 如何合成罕见路况和多传感器数据，补充训练与测试样本？ | 23 |
| [评测与安全验证](#评测与安全验证) | 如何检验驾驶预测的可靠性并找出策略失效的场景？ | 17 |

**交互能力图例**  🎮 动作条件生成 · ⚡ 实时推理 · 🔁 闭环支持 · ⏳ 长时序一致性

## 可控驾驶场景生成

| 论文 | 发表 | 机构 | 交互能力 | 链接 | 一句话点评 |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **TASC**: Trajectory-Aware Spatiotemporally Coherent Scene Evolution in Plan-Conditioned Driving World Models | arXiv (2026-12) | 哈尔滨工业大学 | 🎮 | [论文](https://arxiv.org/abs/2612.08782) \| [代码](https://github.com/Dovisya/TASC) | 将稀疏自车路点对齐到每帧，沿计划更新场景记忆。nuScenes 上改变横向计划时，相比 UniFuture，尺度对齐后的终点误差从 1.11 米降至 0.84 米，方向响应误差从 6.25° 降至 4.00°。仅统计双方均可评分的样本，未测试闭环驾驶。 |
| **DriveForge**: An Open Foundation for Multi-Camera Driving Video Synthesis and Real-Time Simulation | arXiv (2026-12) | 北京大学 / 华侨大学 | 🎮 ⚡ | [论文](https://arxiv.org/abs/2612.03708) \| [项目](https://linghaictl.github.io/DriveForge/) \| [代码](https://github.com/linghaiCTL/DriveForge) | 以自车运动和外部提供的交通框为条件，将双向模型蒸馏为自回归生成器。PAV 上，16 帧 FVD 为 21.324，Cosmos3-Sim 为 35.384。用 4 张 A800 同步生成五路 832×480 视频可达 10 FPS，每 12 帧延迟约 1 秒，未验证策略闭环。 |
| **ReactDrive**: Self-Reactive Driving World Model | arXiv (2026-11) | Stony Brook University / Bosch Research North America / Bosch Center for Artificial Intelligence | 🎮 | [论文](https://arxiv.org/abs/2611.27024) \| [项目](https://reactdrive.github.io/) | 自车轨迹条件下联合学习周车动态与视频生成，无需指定周车未来轨迹；用等量 500 段生成视频增强 TransFuser 时，NAVSIM PDMS 从真实数据或 Cosmos3 增强的 83.8 升至 85.1。反事实周车响应依赖人评，未验证反馈驾驶。 |
| **INTERACT**: Learning Interaction-Aware World Dynamics from Driving Videos for Autonomous Driving | arXiv (2026-11) | Nanyang Technological University / Tongji University | — | [论文](https://arxiv.org/abs/2611.02526) | 从无标注驾驶视频学习槽位和潜在自车动作条件动态，并将未来槽位监督迁移到轨迹规划；同设定消融的 NAVSIM PDMS 从 90.9 提升至 92.2。潜动作未验证外部指定控制接口，NAVSIM-v2 两阶段伪仿真也不建立观测反馈闭环驾驶。 |
| **SymRegFlow**: Symmetry-Regularized Flow Matching for Video World Models | arXiv (2026-10) | 清华大学 / 博世 / 中国科学院大学 | — | [论文](https://arxiv.org/abs/2610.02726) | 微调多视角驾驶视频世界模型。几何扭曲得到噪声锚，再用跨锚去噪一致性做对称正则，训练时没有新视角真值画面。nuScenes 30 个验证场景的中点视角上，联合生成 FVD 为 158.62，对照里最低的 DiST-4D 为 231.95。源条件推理的 FID 为 19.22，FreeVS 为 20.60。条件是相机位姿。 |
| **DriveCache**: Action-Aware Caching for Driving World Model Inference | arXiv (2026-8) | Jianchun Yang 团队 | 🎮 | [论文](https://arxiv.org/abs/2608.16354) | 针对扩散驾驶世界模型的动作感知 KV 缓存策略，在多步去噪中复用空间不变特征，显著提升生成吞吐量。 |
| **TrafficDiffuser**: Top-down Traffic Scenario Generation via Joint Initial-Goal Diffusion and Trajectory Infilling | arXiv (2026-8) | Sebastian Fischmeister 团队 | — | [论文](https://arxiv.org/abs/2608.11407) | 联合建模初始-目标状态对的高层场景生成，将轨迹生成降维为填充问题。 |
| **Long-term Traffic Scene Prediction via Polynomial Representations in Autonomous Driving** | arXiv (2026-8) | Yue Yao 团队 | ⏳ | [论文](https://arxiv.org/abs/2608.03330) | 多项式轨迹与地图表示 + 扩散生成，提升长期交通场景预测的泛化与运动学合理性。 |
| **Mitigating Compounding Error via Video Representation Regularization** | arXiv (2026-7) | Yisen Wang 团队 | ⏳ | [论文](https://arxiv.org/abs/2607.27036) | 揭示自回归视频世界模型误差累积与表示维度坍塌的关联，提出表示正则化稳定长程生成。 |
| **E2E-CDiff**: End-to-end Conditional Diffusion for Realistic and Controllable Visual Traffic Scenario Generation | arXiv (2026-7) | Philip S Yu 团队 | 🎮 | [论文](https://arxiv.org/abs/2607.18637) | 前视条件联合去噪运动状态与低层控制，支持碰撞规避/碰撞引导的交互场景生成。 |
| **FrozenDrive**: Zero-Shot Text-Guided Driving Scene Generation with Parameter-Free Frozen Diffusion | arXiv (2026-6) | Kuk-Jin Yoon 团队 | — | [论文](https://arxiv.org/abs/2606.20110) | 冻结扩散骨干 + 知识保持时空注意力，零样本生成多视角一致驾驶场景。 |
| **CausalDrive**: Real-time Causal World Models for Autonomous Driving | arXiv (2026-6) | Xiaomi | 🎮 ⚡ | [论文](https://arxiv.org/abs/2606.15341) | 仅用初始图像、自车轨迹和宏观社会学提示让模型自主生成周车反应的实时因果视频世界模型。 |
| **DrivePTS**: A Progressive Learning Framework for Driving Scene Generation | arXiv (2026-2) | Cheng Lu 团队 | — | [论文](https://arxiv.org/abs/2602.22549) | 渐进学习解耦几何条件依赖，VLM 多视角描述 + 频率结构损失提升场景生成保真度。 |
| **Omega**: Optimization-Guided Diffusion for Interactive Scene Generation | arXiv (2025-12) | Hongyang Li 团队 | — | [论文](https://arxiv.org/abs/2512.07661) | 用优化引导扩散生成可交互场景，强化交互约束下的场景生成质量。 |
| **RLGF**: Reinforcement Learning with Geometric Feedback for Autonomous Driving Video Generation | arXiv (2025-9) | Jianbing Shen 团队 | — | [论文](https://arxiv.org/abs/2509.16500) | 感知模型产生层级几何反馈对视频扩散模型进行强化学习优化，并提出 GeoScores 评价体系。 |
| **Nexus**: Decoupled Diffusion Sparks Adaptive Scene Generation | arXiv (2025-4) | Hongyang Li 团队 | — | [论文](https://arxiv.org/abs/2504.10485) | 解耦扩散实现自适应场景生成，用于行为层面的交互式场景建模。 |
| **GAIA-2**: A Controllable Multi-View Generative World Model for Autonomous Driving | arXiv (2025-3) | Wayve | 🎮 | [论文](https://arxiv.org/abs/2503.20523) | 多视角可控驾驶世界模型，支持对天气、地理、交通流等场景属性的细粒度控制，为 AV 系统提供神经仿真环境。 |
| **Vista**: A Generalizable Driving World Model with High Fidelity and Versatile Controllability | NeurIPS (2024-5) | OpenDriveLab / 上海人工智能实验室 | 🎮 ⏳ | [论文](https://arxiv.org/abs/2405.17398) | 高保真、可泛化的驾驶世界模型，同时支持动作级与高层语义级控制，并可直接预测奖励信号用于策略优化。 |
| **GenAD**: Generalized Predictive Model for Autonomous Driving | CVPR (2024-3, Highlight) | OpenDriveLab / 上海人工智能实验室 | — | [论文](https://arxiv.org/abs/2403.09630) \| [代码](https://github.com/OpenDriveLab/GenAD) | 面向自动驾驶的大规模视频预测模型，通过未来帧预测任务学习驾驶场景中的世界知识。 |
| **GAIA-1**: A Generative World Model for Autonomous Driving | arXiv (2023-9) | Wayve | 🎮 | [论文](https://arxiv.org/abs/2309.17080) | 驾驶世界模型的开山之作之一，以视频/文本/动作为输入生成真实驾驶场景，支持对自车行为与场景要素的细粒度控制。 |
| **DriveDreamer**: Towards Real-world-driven World Models for Autonomous Driving | ICLR (2023-9) | GigaAI / 清华大学 | 🎮 | [论文](https://arxiv.org/abs/2309.09777) \| [项目](https://drivedreamer.github.io) \| [代码](https://github.com/JeffWang98/DriveDreamer) | 首个由真实驾驶数据驱动的世界模型，利用 HDMap、3D 框等结构化交通条件实现可控视频生成。 |

[↑ 返回研究问题](#按研究问题浏览)

## 闭环仿真

| 论文 | 发表 | 机构 | 交互能力 | 链接 | 一句话点评 |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Making the World React Realistically: A Closed-Loop Interactive World Model for Autonomous Driving** | arXiv (2026-11) | 同济大学 / ZERON / 郑州轻工业大学 / 布达佩斯技术与经济大学 / HUN-REN SZTAKI | 🎮 🔁 | [论文](https://arxiv.org/abs/2611.22691) | 在渲染闭环中微调背景车辆策略，并修复 3D 高斯车辆资产、按意图渲染车灯。288 个 NAVSIM 长尾场景的 6 秒回放中，平均交互特征 JS 散度比 World Engine 低 85%，背景车碰撞重叠率仍高于日志参考（9.74% 对 3.50%）。 |
| **Xiaomi Auto World Model 2.0**: Causal World Models for Real-World Driving and Embodied Intelligence | arXiv (2026-11) | Xiaomi Auto | 🎮 🔁 ⏳ | [论文](https://arxiv.org/abs/2611.01677) \| [项目](https://xiaomiautoworldmodel.github.io/CausalWorldModel/) | 结合多视角时序生成与 WorldRec 2.0 场景先验，量化评估 211 帧未来生成，另支持动作条件预测和 PPO 闭环训练；1,000 个模拟场景中，E2E-WM-RL 碰撞率为 0.4%，ST-JEPA-E2E 为 1.2%。对照未隔离世界模型收益，潜帧计时也不等于完整视频实时吞吐。 |
| **X-World 1.6**: Building Controllable Virtual Cities with World Models | arXiv (2026-11) | XPeng | 🎮 🔁 | [论文](https://arxiv.org/abs/2611.00596) \| [项目](https://xworld16.github.io/) | 通过参考场景控制、交通信号条件和 Connected Self Forcing 改进七视角动作条件驾驶仿真，支持策略反馈闭环；配对测试中 19% 的失败行为复现得到改善、3.6% 退步，长遮挡后的场景记忆仍有限。不同参考模态采用分别训练的变体。 |
| **ZYT-World**: A Real-Time Controllable World Model for Closed-Loop Autonomous-Driving Simulation | arXiv (2026-9) | 卓驭 | 🎮 🔁 ⏳ | [论文](https://arxiv.org/abs/2609.21712) \| [项目](https://zyt-aim.github.io/ZYT-World/) | 按实车混合相机组原生生成四路超过 180° 的鱼眼和三路针孔，各自保持分辨率；自车运动、相机几何和交通参与者的框、朝向、灯色一起作为条件。40 步双向老师蒸馏成每帧只去噪一次的因果生成器，两张 GPU 上七路 720p 以 4 FPS 流式输出。可插拔记忆让车沿另一条轨迹回到同一地点时场景身份仍在；内部测试集上一步模型保住老师 90% 以上的 PSNR 和 SSIM，生成器快 107.7 倍。 |
| **DecoupleGS**: Interactive 3D Gaussian Splatting for End-to-End Autonomous Driving Testing | arXiv (2026-8) | Haotian Shi 团队 | ⚡ 🔁 | [论文](https://arxiv.org/abs/2608.01761) | 解耦动静高斯泼溅，为端到端自动驾驶提供高保真实时闭环传感器仿真平台。 |
| **A Risk-Field Enhanced Closed-Loop Digital Twin Framework for Autonomous Driving Safety Validation** | arXiv (2026-7) | Yongzhi Liu 团队 | 🔁 | [论文](https://arxiv.org/abs/2607.09772) | 风险场驱动的闭环数字孪生框架，统一障碍、车道偏离、碰撞时间等风险用于策略训练。 |
| **Point as Skeleton: Accumulated Point Cloud Enhanced Autoregressive Generation for Closed-Loop AD Simulation** | arXiv (2026-7) | Junchi Yan 团队 | 🔁 | [论文](https://arxiv.org/abs/2607.06516) | 点云骨架条件 + Reset-and-Roll 扩散推理，实现状态更新式闭环驾驶视频生成。 |
| **Cam2Sim**: Neural Scenario Reconstruction for Closed-Loop Autonomous Driving Simulation | arXiv (2026-7) | Andrea Stocco 团队 | 🔁 | [论文](https://arxiv.org/abs/2607.04770) | 把真实驾驶录像重建为可闭环执行的 CARLA 场景，结合高斯泼溅渲染缩小仿真视觉差距。 |
| **CommonRoad-Game**: A Human-in-the-Loop Simulation Framework for Autonomous Driving | arXiv (2026-7) | Youran Wang 团队 | 🔁 | [论文](https://arxiv.org/abs/2607.01382) | 轻量级人机闭环驾驶仿真框架，多线程同步支持交互式场景生成与规划测试。 |
| **ECoSim**: Data Efficient Fine-Tuning for Controllable Traffic Simulation | arXiv (2026-7) | Masayoshi Tomizuka 团队 | — | [论文](https://arxiv.org/abs/2607.00545) | FiLM 层轻量适配预训练交通模型，<1% 数据实现多模态可控仿真。 |
| **Proposal-Conditioned Latent Diffusion for Closed-Loop Traffic Scenario Generation** | arXiv (2026-6) | Steven Peters 团队 | 🔁 | [论文](https://arxiv.org/abs/2606.27123) | 实例中心上下文 + 多模态提案先验的条件扩散，测试时引导塑造安全关键行为。 |
| **World Engine**: Towards the Era of Post-Training for Autonomous Driving | arXiv (2026-6) | Hongyang Li 团队 | 🔁 | [论文](https://arxiv.org/abs/2606.19836) | 从真实日志重建高保真交互环境并外推安全关键变体，驱动策略后训练。 |
| **Scaling Self-Play for End-to-End Driving** | arXiv (2026-6) | Liam Paull 团队 | 🔁 | [论文](https://arxiv.org/abs/2606.19641) | 高吞吐像素级自博弈仿真器 + DAgger 蒸馏特权教师，无需人类轨迹监督。 |
| **OmniDreams**: NVIDIA OmniDreams: Real-Time Generative World Model for Closed-Loop Autonomous Vehicle Simulation | arXiv (2026-6) | NVIDIA | 🎮 ⚡ 🔁 ⏳ | [论文](https://arxiv.org/abs/2606.03159) \| [项目](https://research.nvidia.com/labs/sil/projects/omnidreams-blog/) \| [代码](https://github.com/nv-tlabs/omni-dreams) | 从 Cosmos 中训、后训成动作条件的自回归驾驶视频世界模型，约 2.1 万小时。生成条件是过去画面、仿真器状态和当前驾驶动作，并与 Alpamayo 1、AlpaSim 闭环。2B 单相机在一张 GB300 上以 720p 达到 68 FPS；四相机版本用 16 张卡达到 105 FPS。由此后训的约 2B 世界–动作模型，在 Physical AI NuRec 上把碰撞率从 Alpamayo 1.5（约 10B）的 6.9% 降到 4.2%。 |
| **KG-ASG**: Collision-Knowledge-Guided Closed-Loop Adversarial Scenario Generation | arXiv (2026-5) | Qiang Liu 团队 | 🔁 | [论文](https://arxiv.org/abs/2605.18895) | 碰撞知识库 + 碰撞专家推断主辅对手角色，主-支撑单碰撞体推理。 |
| **Xiaomi Auto World Model: A Joint World Model Integrating Reconstruction and Generation for Autonomous Driving** | arXiv (2026-5) | Xiaomi | 🔁 | [论文](https://arxiv.org/abs/2605.18137) | 整合 WorldRec 前馈重建与 WorldGen 因果视频生成，构建联合世界模型支撑闭环仿真。 |
| **PCASim**: Promptable Closed-loop Adversarial Simulation for Urban Traffic Environment | arXiv (2026-5) | Bin Jiang 团队 | 🔁 | [论文](https://arxiv.org/abs/2605.15654) | LLM 整合知识/数据/对抗驱动 + RL 训练安全智能体，对抗场景与策略协同进化。 |
| **PHASE**: Heterogeneous Self-Play for Realistic Highway Traffic Simulation | arXiv (2026-4) | Xiaoyu Huang 团队 | — | [论文](https://arxiv.org/abs/2604.16406) | 上下文感知的异构自博弈策略，零样本迁移至 512 个真实高速交互场景。 |
| **DrivingSphere**: Building a High-fidelity 4D World for Closed-loop Simulation | arXiv (2024-11) | University of Michigan | 🔁 | [论文](https://arxiv.org/abs/2411.11252) | 以 occupancy 表示静态环境、actor bank 表示动态参与者，渲染高保真多视角视频支持视觉端到端闭环评测。 |
| **DriveArena**: A Closed-loop Generative Simulation Platform for Autonomous Driving | arXiv (2024-3) | 上海人工智能实验室 | 🎮 🔁 | [论文](https://arxiv.org/abs/2403.18031) | 全生成式闭环驾驶仿真平台，智能体可在完全由世界模型生成的环境中持续交互与评测。 |

[↑ 返回研究问题](#按研究问题浏览)

## 驾驶规划与决策

| 论文 | 发表 | 机构 | 交互能力 | 链接 | 一句话点评 |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **MinSu-WAM**: Why Reconstruction Hurts Driving: Minimal Sufficient World-Action Models via Action-Sensitive Bisimulation Flow Matching | arXiv (2026-12) | 哈尔滨工业大学及其重庆研究院 / 长安汽车 / 中国汽研 | 🔁 | [论文](https://arxiv.org/abs/2612.05187) \| [项目](https://cuijianxun.github.io/MinSu-WAM/) \| [代码](https://github.com/cuijianxun/MinSu-WAM) | 用动作敏感的双模拟度量削弱背景干扰，预测下一步潜状态来引导驾驶。MetaDrive 闭环平均路线完成率为 59.0%，高于 VIB-WAM（54.1%），低于不使用世界模型的 BC-Flow（62.3%）。真实驾驶数据仅用于离线表征评测。 |
| **MOVER**: Planning Beyond Motion | arXiv (2026-11) | 得克萨斯大学奥斯汀分校 / 苏黎世联邦理工学院 | 🔁 | [论文](https://arxiv.org/abs/2611.30022) | 在残差 BEV 世界模型上，以历史遮蔽教师学习互补事件路由，同时修正未来场景和轨迹读出；nuScenes UniAD 协议平均 L2 从 ResWorld 的 0.65 降至 0.55 米。Bench2Drive 三种子相对均匀路由仅增 0.60 驾驶分，置信区间跨零。 |
| **JEPA-Shield**: Safe Diffusion Planning with Latent World Models via Conformal Shielding | arXiv (2026-11) | 密歇根大学 / 伊利诺伊大学厄巴纳香槟分校 / 丰田北美研发 | 🎮 🔁 | [论文](https://arxiv.org/abs/2611.29609) \| [项目](https://www.taekyung.me/jepa-shield) | 复用冻结 Le-WM，把潜空间预测读成物理运动，以保形不确定性管和备份策略约束候选计划；96 个牵引挂车仿真回合中成功率为 82.3%，去掉屏蔽为 60.4%，未观测到约束违规。理论仅覆盖假设下的计划块边界，不保证连续时间安全。 |
| **FastWorld**: Imagine Smarter, Drive Faster: Efficient World Modeling for Decision-Aware Autonomous Driving | arXiv (2026-11) | 北京交通大学 / 大连理工大学 / 南洋理工大学 / 理想汽车 | 🎮 ⚡ | [论文](https://arxiv.org/abs/2611.28779) \| [代码](https://github.com/MoyangSensei/FastWorld) | 以紧凑状态的一秒动作条件预测评估候选轨迹；NAVSIM 消融中，用预测未来替代随机张量使 PDMS 从 91.8 升至 92.2。RTX 4090 上完整前向为 132 FPS，16×64 潜状态的预测及效用读出耗时 0.05 毫秒；尚无反馈驾驶评测。 |
| **Knowing What You Carry: Scalable Physics-Anchored World Models for Robotic Planning with Liquid Payloads** | arXiv (2026-11) | 罗切斯特理工学院 / 香港城市大学 | 🎮 | [论文](https://arxiv.org/abs/2611.28387) | 结合液体模态先验、载车历史估计和学习残差预测候选轨迹的载荷响应；标准液罐 60 组单次选轨中，可避免的不安全选择为 0，低阶晃动模型为 14。证据限一辆车的仿真，产生成绩的实现每次决策耗时 404 毫秒。 |
| **PGSD**: Efficient World-Model Planning via Physics-Guided Search Distillation | arXiv (2026-11) | 燕山大学 / 小米 / 韩国科学技术院 / 清华大学 / 北京汽车研究总院有限公司 | 🎮 | [论文](https://arxiv.org/abs/2611.24171) | 复用冻结 WorldDrive 奖励器的轨迹条件未来特征，用地图与车辆跟踪仿真筛选候选并蒸馏净空优先的搜索，每次触发只验证一条修复轨迹。NAVSIM v1 的 PDMS 为 90.97，v2 navhard 的伪仿真 EPDMS 为 38.96。HUGSIM 证据为定性快照。 |
| **AgentWorld**: Learning Agent-Centric Vision-Language-Action World Models for Autonomous Driving | NeurIPS (2026-11) | 上海交通大学 | 🔁 | [论文](https://arxiv.org/abs/2611.22880) \| [项目](https://agentworld-ad.github.io/) | 用 3D 几何和短时轨迹监督交通参与者 token，并由辅助预测头提供训练时的交互奖励。VLA 规划器在推理时保留 token、移除预测头。Bench2Drive 的 CARLA 闭环驾驶得分为 81.17，成功率为 61.36%。 |
| **SAFER**: Navigating the Exploration-Exploitation Dilemma in World-Model-Based Planning for Autonomous Driving | arXiv (2026-11) | Purdue University / University of Wisconsin–Madison | 🎮 🔁 | [论文](https://arxiv.org/abs/2611.20107) \| [项目](https://ys-qu.github.io/safer-website/) | 按加速度和转向预测 1.6 秒潜状态，将碰撞风险纳入 MPPI 代价，并根据仿真执行反馈重规划和适配模型。76 条 CARLA 路线、3 个种子下，驾驶分数从行为克隆的 0.647 升至完整在线适配的 0.768。CARLA 使用特权 BEV，证据限于仿真。 |
| **GuidedWAM**: Training-Free Energy Guidance for World Action Models in Autonomous Driving | arXiv (2026-11) | Technical University of Munich | — | [论文](https://arxiv.org/abs/2611.07912) | 在冻结 WAM 的动作采样器中加入解析能量引导；NAVSIM v2 hard-split 上，SimWAM EPDMS 从 37.8 升至 39.6（引导为三采样种子均值）。属于既有世界模型的规划应用；仅开放环伪仿真，碰撞分数无一致改善，也不提供安全保证。 |
| **Jev-AD**: Jev with Foresight: Safe Language-Guided Autonomous Driving via a Language World Model | arXiv (2026-11) | Purdue University | 🎮 🔁 | [论文](https://arxiv.org/abs/2611.05448) \| [项目](https://ys-qu.github.io/jev-ad-website/) | 动作条件语言动力学预测 2 秒车辆轨迹并反馈决策；500 个合流 car-episodes 的碰撞率为 2.4%，无前瞻为 26.0%、恒速前瞻为 2.8%。NGSIM 交互回放中恒速为 1.8%，学习模型为 2.8%；仅真值状态仿真，无实车或安全保证。 |
| **RFWorld**: Trajectory Evaluation via Rollout-Free World Model for End-to-end Autonomous Driving | arXiv (2026-11) | Beihang University / Xiaomi EV | 🔁 | [论文](https://arxiv.org/abs/2611.05072) | 训练期以未来 BEV 语义预测塑造共享记忆，部署时直接评分轨迹而不展开未来；同设定组合消融的 NAVSIM PDMS 从 88.9 升至 90.5，并在 Bench2Drive 用 PID 闭环评估。预测分支不以候选动作作条件且依赖语义监督，评分延迟不等于世界模型预测吞吐。 |
| **GATS-WM**: Let LiDAR Decide Where to Look: Geometry-Measured Token Selection for Efficient Sparse Latent World Models | arXiv (2026-10) | University of Ottawa | 🎮 | [论文](https://arxiv.org/abs/2610.40935) | 以 LiDAR 几何在视觉编码前筛选 token，并按候选自车轨迹预测未来特征与位移；保留 25% token 时，nuScenes 三秒平均 L2 从 0.573 m 降至 0.520 m，总计算量从 433 降至 66 GFLOPs。依赖 LiDAR，尚无实时或闭环验证。 |
| **Dream2Assist**: Dream to Assist: Intent-Conditioned World Models for Shared Vehicle Control | arXiv (2026-10) | Toyota Research Institute / Massachusetts Institute of Technology | 🎮 🔁 | [论文](https://arxiv.org/abs/2610.34650) \| [项目](https://dream2assist.github.io/extended/) | 扩展带意图推断的 RSSM 及虚拟共同训练，用于人与辅助策略共享驾驶控制；城市双盲研究的完整记录会话中，意图条件策略碰撞率为 2.7%，无意图策略为 7.7%，但无辅助为 1.7%，主观评分无显著改善。三人实车平台测试仅支持迁移可行性。 |
| **WAC**: World Action Critic (WAC) Model: Joint Foresight and Criticism for Policy Learning | arXiv (2026-10) | Tsinghua University / Didi Autonomous Driving / SunRisingAI Lab | 🎮 | [论文](https://arxiv.org/abs/2610.22825) | 用候选轨迹条件化未来潜状态，并用评论损失把预测特征拉向动作评价。仅前相机的 NAVSIM-v1 PDMS 为 93.4。去掉 focal 后，完整模型为 93.3，去掉未来监督降到 93.0，阻断评论梯度降到 92.3。评测是日志开环，没有闭环驾驶。 |
| **ExecutionBridge**: Plans Are Not Executions: Adapting Frozen World-Model Planners to Controller-Induced Execution Shift | arXiv (2026-10) | Tsinghua University / DENSO | 🎮 | [论文](https://arxiv.org/abs/2610.22041) | 保持规划器、世界模型和奖励头冻结，用计划–执行轨迹对推断控制器特性并修正自车潜在展开。十个未见控制器上，NAVSIM PDMS 从 87.98 升至 88.59；冻结 WoTE 低于 80 的困难子集从 32.04 升至 46.13。直接替换成预测执行轨迹只提高 0.048，标准 NAVSIM 上 WoTE 从 88.2 到 88.8，评测仍是日志开环。 |
| **SafeDriveVLA**: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving | CoRL (2026-10) | UC Irvine / UC San Diego / University of Cincinnati / National University of Singapore | 🎮 🔁 | [论文](https://arxiv.org/abs/2610.20609) \| [项目](https://asguard-uci.github.io/SafeDriveVLA/) \| [代码](https://github.com/ASGuard-UCI/safedrive-vla) | 按导航命令的假设动作锚展开潜未来，再预测严格、谨慎或回退模式辅助驾驶。在已带模式预测的匹配消融中，加入世界模型使 CARLA-F 指令遵从率从 59.8% 升至 83.0%，但 B2D-C Driving Score 从 87.3 降至 85.9；动作锚尚未编码速度，想象结果也不提供形式安全保证。 |
| **DriveWLA**: Unifying Future Dynamics and Scene Semantics through World-Language-Action Modeling for Autonomous Driving | arXiv (2026-10) | Huazhong University of Science and Technology / Yinwang Intelligent Technology Co. Ltd. | 🔁 | [论文](https://arxiv.org/abs/2610.17903) | 以世界、语言和动作三专家联合学习未来特征与轨迹；强化学习前的同协议消融中，加入世界专家使 NAVSIM v1 PDMS 从 86.2 升至 90.8，并有 HUGSIM 闭环评测。未来分支不读取候选动作，Bench2Drive 转移结果仅为日志开环指标。 |
| **MORE**: Learning Motion-Oriented Registers for Driving World Models and Planning | arXiv (2026-10) | 武汉大学 / CowaRobot / 萨拉戈萨大学 | 🔁 | [论文](https://arxiv.org/abs/2610.14871) | 在视频预训练中让运动条件寄存器承担密集预测，再将同一紧凑状态用于未来预测与规划。前相机匹配消融中，加入未来寄存器预测使 EPDMS 从 91.1 升至 91.8；未来动作只用于训练目标，推理仅读历史运动，并有 HUGSIM 闭环验证。 |
| **ManeuverFlow**: Maneuver Hypothesis Generation with Future Evidence for Trajectory Evaluation and Refinement in End-to-End Autonomous Driving | arXiv (2026-10) | 重庆大学 / 吉利汽车研究院 | 🔁 | [论文](https://arxiv.org/abs/2610.13409) \| [代码](https://github.com/wyh-autonomy/maneuverflow) | 一次预测所有候选共用的未来 BEV，再沿轨迹读取当前与未来证据，为机动候选打分并作 Frenet 修正。NAVSIM v1 匹配完整流程消融中，加入未来分支使 PDMS 从 90.03 升至 90.58；另有 WorldEngine 闭环评测。未来场不随候选动作变化，未建模不同自车计划引起的交互响应。 |
| **PlanWAM**: Planning-Shaped Future Representations for End-to-End Autonomous Driving | arXiv (2026-10) | Southeast University / NIO / Nanyang Technological University / Tongji University | 🔁 | [论文](https://arxiv.org/abs/2610.11382) \| [项目](https://jinchan9.github.io/PlanWAM_project_page/) \| [代码](https://github.com/jinchan9/PlanWAM) | 用规划损失塑造读取真实未来的训练期后验，再蒸馏给仅依赖历史的未来潜变量预测器，用于轨迹生成与筛选。零样本 HUGSIM 闭环 HD-Score 为 38.7；预测器不以候选动作作为条件，不能据此视为动作可控仿真器。 |
| **AffordDrive3D**: Affordance-Aware World-Action Modeling with Spatial Understanding | arXiv (2026-10) | University of California, Los Angeles / NVIDIA / 42dot by Hyundai / University of Toronto | — | [论文](https://arxiv.org/abs/2610.11060) \| [项目](https://afforddrive3d.github.io/) | 共享 VLM 联合预测未来 RGB、深度、可行驶区与碰撞关键区以辅助轨迹学习；不加 RL 的 NAVSIM 消融中，PDMS 从仅动作的 88.1 升至 89.6。未来预测分支仅在训练期使用，未验证动作条件反事实预测或完整闭环驾驶。 |
| **Reciprocal WAM**: ReWAM: Reciprocal World Action Models for Interactive Autonomous Driving | arXiv (2026-9) | 香港科技大学（广州） / 零跑 / 香港科技大学 | 🎮 | [论文](https://arxiv.org/abs/2609.39245) \| [代码](https://github.com/LeapWM/rewam) | 自车和其他交通参与者互相作为条件响应者，Level-k 的动作 DiT 交换策略 token，并共用未来驾驶世界的表示。NAVSIM navtest 共 12,146 个场景，PDMS 90.6，比骨干 DriveLaW 高 1.5，比 ReWorld 高 0.2。推理深度从 Level-1 到 Level-4，PDMS 从 90.03 到 90.64。按交互强度分组后，相对 DriveLaW 的优势从无交互的 1.52 增到关键交互的 4.59。 |
| **World4Scorer**: Outcome-Grounded World Modeling for Autonomous Driving | arXiv (2026-9) | 清华大学智能产业研究院 / 香港科技大学（广州） / 浙江大学 / 长安汽车 | 🎮 🔁 | [论文](https://arxiv.org/abs/2609.36438) \| [项目](https://guobapei.github.io/World4Scorer/) \| [代码](https://github.com/GuobaPei/World4Scorer) | 打分器是轨迹条件的 JEPA：每条候选轨迹预测一个状态，分数从该状态读出。仿真给所有候选标结果，真实日志里的未来只在训练时锚定已执行的那一条。全部 12,146 个 NAVSIM 测试场景上，v2 为 93.0 EPDMS，v1 为 94.0 PDMS。去掉惯性重排后是 91.4 EPDMS，同一评测下 DrivoR 为 90.7。把候选状态随机对调，PDMS 从 94.19 降到 79.73。Bench2Drive 上改过输入的系统为 73.27 Driving Score、成功率 46.36%，对照方法的训练数据和接口并不对齐。LeWM 和规划预算固定时，OGBench-Cube 成功率从 68.91% 到 73.64%。 |
| **AD-E2E-JEPA**: A Joint-Embedding Predictive Architecture For End-to-End Autonomous Driving | arXiv (2026-9) | 纽约大学 / AMI | 🎮 | [论文](https://arxiv.org/abs/2609.34085) \| [代码](https://github.com/HaoranZhuExplorer/AD-E2E-JEPA) | 动作条件的 JEPA 不训练驾驶策略，用未来图像当目标，在轨迹词表里零样本选轨迹。可学习投影把规划用的 patch 减到 1/16、维度减到 1/4，推理约快 100 倍，8 帧展开、256 条候选大约 0.8 秒。平均 20 米外的目标，256 条候选时位移误差 4.0 米，8192 条时 2.8 米。NAVSIM v2 在 100 个场景上的零样本规划为 67.3/72.9 EPDMS（带安全乘积项）和 84.1/86.5 EPDMS†；自监督投影再用于模仿学习，EPDMS 从 80.2 到 85.4。 |
| **MomWorld**: Momentum-Aware Latent World Model for Long-Horizon Autonomous Driving | arXiv (2026-9) | 南洋理工大学 / 北京交通大学 / 中北大学 / 大连理工大学 / 清华大学 | 🎮 ⏳ | [论文](https://arxiv.org/abs/2609.33737) \| [代码](https://github.com/modaxiansheng/MomWorld) | 把场景动量和位形一起往未来滚：可学习的持续性留下稳定趋势，场景条件更新未来动力学，突变时用门控清掉旧动量。动量条件的流匹配再把基准轨迹对齐到预测的场景演化。nuScenes 上相对 MomAD，1–6 秒平均碰撞率降 12.2%；6 秒处 L2 从 2.45 米到 2.31 米，碰撞率从 2.13% 到 1.97%。 |
| **ForeDrive**: Foresight-Guided End-to-End Autonomous Driving with a Planning-Relevant Latent World Model | arXiv (2026-9) | 华中科技大学 / 上海造孚 / 同济大学 | 🎮 | [论文](https://arxiv.org/abs/2609.26299) | JEPA 式潜世界模型预测多步视觉和自车状态，这些未来直接作为扩散规划器的条件。规划梯度只更新共享编码器，预测器被截断梯度，只用预测损失训练。推理只看当前前视图，纯模仿学习，没有强化学习和外部分数器。NAVSIM v1 为 89.9 PDMS，更大的 ViT-L 为 90.4；v2 单阶段 90.0 EPDMS。 |
| **Relational LAW**: Relationally Grounded Latent World Models for Autonomous Driving | arXiv (2026-9) | Freiburg / Esslingen | 🎮 | [论文](https://arxiv.org/abs/2609.24626) | 在 LAW 上用 nuScenes 三维标注做成以交通参与者为中心的场景图，只在训练时把视觉潜状态对齐这张图的关系嵌入。推理时场景图和三维标注都丢掉。相对重训的 LAW，轨迹 L2 从 0.661 降到 0.622，碰撞率从 0.456 降到 0.217；结构化场景图优于无结构的文字描述。 |
| **EditWM**: Event-Decomposed World Modeling with Incremental Correction for End-to-End Autonomous Driving | arXiv (2026-9) | HKUST / 南方科技大学 | 🎮 | [论文](https://arxiv.org/abs/2609.22317) | 先预测平时的场景演化并冻住该预测器，再对事件造成的偏差做有门控、有幅度限制的修正，修正后的特征给候选轨迹打分。全部 12,146 个 NAVSIM navtest 场景上，专家轨迹条件下的未来特征误差比只做常规预测低 5.35%，83.54% 的场景有改进，规划得分 91.05 EPDMS。 |
| **DA-WAM: Decision-Aligned Future Latents for Driving World Models** | arXiv (2026-8) | HKUST Jun Ma 团队 | 🎮 | [论文](https://arxiv.org/abs/2608.19085) | 通过将轨迹与未来表征对齐，从而提高驾驶世界模型的性能。 |
| **FlashDrive**: Flash Vision-Language-Action Inference for Autonomous Driving | arXiv (2026-8) | Zhijian Liu 团队 | ⚡ | [论文](https://arxiv.org/abs/2608.12932) | 算法-系统协同压缩 VLA 四级瓶颈，10B 模型从 1.4Hz 提升至 6.6Hz。 |
| **BrainWAM**: Action-Space Coordination of Semantic Priors and Predictive Dynamics for Autonomous Driving | arXiv (2026-8) | Zhaoxiang Zhang 团队 | — | [论文](https://arxiv.org/abs/2608.12854) | 结构化动作空间协调语义推理与预测世界建模两条专门化通路，取得 NAVSIM SOTA。 |
| **Toward the Cognitive-Physical Limits of Embodied Intelligence through a World-Model-Centric Autonomous Racing Agent** | arXiv (2026-8) | Chen Lv 团队 | 🔁 | [论文](https://arxiv.org/abs/2608.10618) | 从极限成败学习预测世界模型，256.3km/h 下闭环精修认知-物理边界。 |
| **Dreamer-SAC**: Off-Policy Learning in Latent World Models for Sample-Efficient Autonomous Driving | arXiv (2026-8) | Xi Xiong 团队 | 🎮 | [论文](https://arxiv.org/abs/2608.10386) | 循环状态空间世界模型 + 离策略 SAC + n 步估计，提升自动驾驶样本效率。 |
| **4D-WAM**: 4D Consistent World Modeling for Autonomous Driving | arXiv (2026-8) | Zhiwei Xiong 团队 | — | [论文](https://arxiv.org/abs/2608.10107) | 几何基础模型提供 4D 一致性监督，决策导向时间步采样强化规划。 |
| **UnsDrive**: Towards Robust End-to-End Autonomous Driving in Unstructured Scenes | arXiv (2026-8) | Yunfeng Ai 团队 | 🔁 | [论文](https://arxiv.org/abs/2608.09098) | 面向矿区非结构化场景的端到端规划器，含未知空间占据表示与 MineLoop 闭环仿真器。 |
| **SimWAM**: A Simple World Action Model for End-to-End Autonomous Driving | arXiv (2026-8) | Xiang Bai 团队 | — | [论文](https://arxiv.org/abs/2608.07468) | 训练时未来视频监督 + 隔离注意力掩码，推理无需生成视频，达 91.5 PDMS。 |
| **HyWorldVLA**: A Vision-Language-Action Model with Hybrid World Modeling for Autonomous Driving | arXiv (2026-7) | Liulong Ma 团队 | — | [论文](https://arxiv.org/abs/2607.20988) | 像素级监督与潜表征学习统一的混合世界 VLA，首个噪声鲁棒性分析。 |
| **Ego-Dynamics-Augmented World Model for Autonomous Driving with Zero-Shot Cross-Chassis Adaptation** | arXiv (2026-7) | Chen Lv 团队 | — | [论文](https://arxiv.org/abs/2607.13410) | 显式自车动力学先验解耦 BEV 世界模型，支持零样本跨底盘迁移。 |
| **World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning** | arXiv (2026-7) | Wei Ma 团队 | — | [论文](https://arxiv.org/abs/2607.10630) | 将预测世界模型转化为角色化对手，通过反事实信用分配学习稀疏对抗联盟。 |
| **BeyondSight**: Object Permanence for End-to-End Autonomous Driving | arXiv (2026-7) | Steven L. Waslander 团队 | — | [论文](https://arxiv.org/abs/2607.09138) | 解耦存在性与可观测性，时序传播 actor 查询实现遮挡下的感知预测规划。 |
| **WCog-VLA**: A Dual-Level World-Cognitive Vision-Language-Action Model for End-to-End Autonomous Driving | arXiv (2026-7) | Binyang Song 团队 | — | [论文](https://arxiv.org/abs/2607.08375) | 语义级世界认知 + 生成级世界演化双层级，博弈链式推理与多智能体轨迹生成。 |
| **CLEAR**: Closed-Loop Reinforcement Learning at Scale for End-to-End Autonomous Driving | arXiv (2026-7) | Fatih Porikli 团队 | 🔁 | [论文](https://arxiv.org/abs/2607.02841) | 残差航点策略 + 异构仿真流水线，取得 Bench2Drive 与 CARLA longest6 SOTA。 |
| **OWMDrive**: Causality-Aware End-to-End Autonomous Driving via 4D Occupancy World Model | arXiv (2026-6) | Yunfeng Ai 团队 | — | [论文](https://arxiv.org/abs/2606.30421) | 占据世界模型多步预测作为扩散规划先验，显式建模时空因果依赖。 |
| **LWDrive**: Layer-Wise World-Model-Guided Vision-Language Model Planning for Autonomous Driving | arXiv (2026-6) | Guofa Li 团队 | — | [论文](https://arxiv.org/abs/2606.29879) | VLM 粗规划 + 前瞻级联规划器逐层精修，注入未来帧生成监督。 |
| **TerraTransfer**: Learning End-to-End Driving Policies Without Expert Demonstrations | arXiv (2026-6) | Wei Zhan 团队 | 🔁 | [论文](https://arxiv.org/abs/2606.17386) | 矢量仿真自博弈预训练 + 视觉骨干潜空间对齐，无需专家示教即可学习驾驶。 |
| **GraphWorld**: Long-Horizon Planning with World Models for End-to-End Autonomous Driving | arXiv (2026-6) | Yadan Luo 团队 | ⏳ | [论文](https://arxiv.org/abs/2606.16274) | 自车中心交互图 + 世界状态条件规划，降低碰撞率提升长程规划。 |
| **VANDERER**: Map-Free Exploration using Future-Aware and Visual-Curiosity-Guided Diffusion Policy | arXiv (2026-6) | New York University | 🎮 ⚡ 🔁 | [论文](https://arxiv.org/abs/2606.14879) | 微调 NWM，按候选相对路点预测终态，以视觉新颖度引导扩散策略，约每 2 秒用新观测重规划。五个未见 CARLA 城镇的平均道路覆盖率为 61.0%，NoMaD 为 53.7%。RTX 4070 上以 320×240 图像输入预测六个候选终态用时 0.84 秒。实验使用仿真定位和碰撞后重生。 |
| **AlignADV**: Learnability-Guided Adversarial Training for Safe Autonomous Driving | arXiv (2026-6) | Jian Sun 团队 | — | [论文](https://arxiv.org/abs/2606.14032) | 偏好对齐生成可解决场景 + 行为指纹能力预测，动态课程采样降低 40.6% 训练步。 |
| **PLAN-S**: Bridging Planning with Latent Style Dynamics for Autonomous Driving World Models | arXiv (2026-6) | Xinhu Zheng 团队 | — | [论文](https://arxiv.org/abs/2606.06014) | 从潜表示解码风格条件四通道语义代价图，桥接潜世界模型与规划。 |
| **IDOL**: Inverse-Dynamics-Guided Future Prediction for End-to-End Autonomous Driving | arXiv (2026-5) | Dongmei Li 团队 | — | [论文](https://arxiv.org/abs/2605.31476) | 逆动力学桥接未来预测与轨迹优化，将场景演化转为可执行运动增量。 |
| **DriveWAM**: Video Generative Priors Enable Scalable World-Action Modeling for Autonomous Driving | arXiv (2026-5) | Li Jiang 团队 | 🎮 | [论文](https://arxiv.org/abs/2605.28544) | 预训练视频扩散 Transformer 适配为自回归视频-动作策略，场景演化语义引导。 |
| **CoPhy**: Distill to Think, Foresee to Act: Cognitive-Physical Reinforcement Learning for Autonomous Driving | NeurIPS (2026-5) | 南京理工大学 / 南京大学 / 上海交通大学 / 复旦大学 | 🎮 | [论文](https://arxiv.org/abs/2605.21139) \| [项目](https://wuyang98.github.io/CoPhy/) | 将 VLM 认知先验蒸馏到 BEV 编码器，以候选轨迹条件预测未来语义地图，并用物理与认知双奖励优化策略；NAVSIM v1 消融中 PDMS 从仅模仿学习的 88.9 升至 91.4。尚无反馈驾驶或实车验证，世界预测缺少量化指标，不能视为安全保证。 |
| **CoWorld-VLA**: Thinking in a Multi-Expert World Model for Autonomous Driving | arXiv (2026-5) | Gong Che 团队 | — | [论文](https://arxiv.org/abs/2605.10426) | 四类专家 token（交互/几何/演化/轨迹）+ 扩散层级融合规划器。 |
| **GSDrive**: Reinforcing Driving Policies by Multi-mode Future Trajectory Probing with 3D Gaussian Splatting Environment | arXiv (2026-4) | Zufeng Zhang 团队 | 🔁 | [论文](https://arxiv.org/abs/2604.28111) | 3DGS 可微环境中多模态轨迹探测，将仿真回报转为密集奖励塑造端到端策略。 |
| **ADV-0**: Closed-Loop Min-Max Adversarial Training for Long-Tail Robustness in Autonomous Driving | arXiv (2026-3) | Jian Sun 团队 | 🔁 | [论文](https://arxiv.org/abs/2603.15221) | 零和马尔可夫博弈 + 迭代偏好学习逼近最优对手分布，attacker-defender 共演化。 |
| **WorldDrive**: Bridging Scene Generation and Planning via Unifying Vision and Motion Representation | arXiv (2026-3) | Jianbing Shen 团队 | — | [论文](https://arxiv.org/abs/2603.14948) | 轨迹感知驾驶世界模型统一视觉与运动表征，未来感知奖励器选优轨迹。 |
| **AD-R1**: Closed-Loop Reinforcement Learning for End-to-End Autonomous Driving with Impartial World Models | arXiv (2025-11) | Jianbing Shen 团队 | 🔁 | [论文](https://arxiv.org/abs/2511.20325) | 通过反事实合成构造危险结果，将世界模型作为内部 critic 进行策略闭环后训练。 |
| **Drive-WM**: Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving | CVPR (2023-11) | 上海人工智能实验室 / 清华大学 | 🎮 🔁 | [论文](https://arxiv.org/abs/2311.17918) \| [项目](https://drive-wm.github.io) | 基于世界模型的多视角未来预测与规划框架，首次在 nuScenes 上实现基于生成式世界模型的闭环规划。 |

[↑ 返回研究问题](#按研究问题浏览)

## 3D / 4D 场景建模

| 论文 | 发表 | 机构 | 交互能力 | 链接 | 一句话点评 |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **EvoGauss**: A Multimodal Structured Gaussian Evolution World Model For Occupancy Forecasting and Planning | arXiv (2026-12) | 哈尔滨工业大学 | ⚡ | [论文](https://arxiv.org/abs/2612.00716) \| [项目](https://emiyaning.github.io/EvoGauss/) \| [代码](https://github.com/EmiyaNing/EvoGauss) | 用相机和激光雷达初始化语义高斯，联合预测占用与自车路点。Occ3D-nuScenes 相机掩码下，1、2、3 秒平均 mIoU 为 33.54%。单张 RTX 4090 处理六路 704×256 图像和点云时为 9.21 FPS。独立消融中，局部一致性约束改善了占用预测，开环规划误差基本不变。 |
| **GeoTex**: Geometry-as-Texture Encoding and History-Grounded 4D Occupancy Forecasting | arXiv (2026-11) | 西安电子科技大学 / 北京大学 | 🎮 | [论文](https://arxiv.org/abs/2611.33693) | 以几何纹理编码、固定观测记忆和历史残差预测自车位姿条件下的占用；Occ3D-nuScenes 的 1/2/3 秒端点平均 mIoU 为 46.76%，GenieDrive 为 42.59%。其中自身解码器适配贡献 39.81%→46.76%；尚无规划闭环验证。 |
| **PersistWorld**: Write, Evolve, Read: Streaming Cameras into a Persistent World State for 4D Occupancy Forecasting | arXiv (2026-11) | 吉林大学 / 上海交通大学 / 华中科技大学 / 中国科学院自动化研究所 | 🎮 ⚡ ⏳ | [论文](https://arxiv.org/abs/2611.30573) \| [项目](https://wangzian828.github.io/PersistWorld/) \| [代码](https://github.com/wangzian828/PersistWorld) | 将多相机观测写入固定三维状态，并按自车轨迹演化；Occ3D-nuScenes 的 1–8 秒平均 mIoU 为 23.86，SparseWorld-TC 为 19.65。单 A800、256×704 输入下当前及1/2/3秒占用输出为 23.15 FPS；主评测用真值未来姿态，改用规划轨迹仍领先，但无反馈控制验证。 |
| **OccWAM**: Occupancy World-Action Models with Joint Scene-to-Ego Flow Matching | arXiv (2026-10) | Nanyang Technological University / Tongji University / A*STAR | 🔁 | [论文](https://arxiv.org/abs/2610.17688) | 两阶段联合生成未来占据与自车轨迹，先在场景坐标预测，再转到预测自车坐标共同细化。Bench2Drive 的阶段对照中，Driving Score 从 88.21 升至 90.45；nuScenes 占据指标使用历史三维占据输入，规划指标使用相机，不能视为同一视觉端到端设置。 |
| **GeoWM**: Efficient Direct World Modeling in Explicit Geometry | arXiv (2026-10) | 华为诺亚方舟实验室 | ⏳ | [论文](https://arxiv.org/abs/2610.07381) | 直接预测指定时程的深度和三维几何，不递归滚画面。KITTI 长时程 AbsRel 从 Cosmos-3 的 21.2 到 17.4。DOMINO 全时程从 20.5 到 9.6，同数据训练的 VGGT-World 为 24.6。任意时程推理都是 0.11 秒。条件是预测出的相机运动，机器人动作条件留作后续。 |
| **GeoWAM**: Visual Geometry World Action Models for Autonomous Driving | arXiv (2026-8) | Uber AV Labs / Case Western Reserve University | 🎮 🔁 | [论文](https://arxiv.org/abs/2608.23486) \| [项目](https://yiren-lu.com/project_pages/geowam/) | 主张以点云几何而非像素作为驾驶世界模型的状态空间，通过预训练预测未来场景几何、再由几何条件动作头预测自车轨迹，开环与闭环评测均显著优于基于图像的 WAM。 |
| **GaussianDWM++**: Language-Grounded 3D Gaussian Driving World Model for Unified Scene Understanding, Editing, and Multi-Modal Generation | arXiv (2026-8) | Tianchen Deng 团队 | 🎮 | [论文](https://arxiv.org/abs/2608.16234) | 语言接地的 3D 高斯驾驶世界模型，统一场景理解、语言推理、可控 4D 编辑与多模态生成，弥补现有方法缺乏显式 3D 表示的不足。 |
| **Instant NuRec**: Feed-Forward 3D Gaussian Reconstruction for Driving Scene Simulation | arXiv (2026-7) | NVIDIA | 🔁 | [论文](https://arxiv.org/abs/2607.14203) | 单次前馈将多视角驾驶日志转为可仿真 3DGS 世界，1.5 秒重建且兼容闭环。 |
| **L2D2-GS**: Learning to Densify for Feedforward Dynamic Gaussian Scene Reconstruction | arXiv (2026-6) | Wen Gao 团队 | — | [论文](https://arxiv.org/abs/2606.29374) | 自监督增密策略 + 几何正则化，实现高效前馈动态城市高斯重建。 |
| **RealityBridge**: Bridging Editable 3D Gaussian Splatting Driving Simulations and Real-World Videos | arXiv (2026-6) | Guanbin Li 团队 | — | [论文](https://arxiv.org/abs/2606.16278) | 视频基础模型 + GateNet 自适应注入，将编辑后的 3DGS 渲染还原为真实驾驶视频。 |
| **EditSSC**: Toward Editable Semantic Occupancy Scenes with Unconditional Diffusion Models | arXiv (2026-6) | Alexandre Boulch 团队 | — | [论文](https://arxiv.org/abs/2606.09273) | 将 3D 语义占据重整为 BEV 图像，用现成潜扩散网络实现可编辑占据场景生成。 |
| **AnyScene**: Towards Highly Controllable Driving Scene Generation at Anywhere and Beyond | arXiv (2026-5) | Benjin Zhu 团队 | — | [论文](https://arxiv.org/abs/2605.26113) | 以占据为中心的统一框架，从 BEV 布局自回归生成占据序列与多视角驾驶视频。 |
| **Physics-Aware 3D Gaussian Editing for Driving Scene Generation** | arXiv (2026-5) | Rui Ma 团队 | — | [论文](https://arxiv.org/abs/2605.25373) | 单图驱动道路几何插入并耦合车辆动力学，实现物理感知的 3DGS 编辑。 |
| **Towards Physically Consistent 4D Scene Reconstruction for Closed-loop Autonomous Driving Simulation** | arXiv (2026-5) | Shengbo Eben Li 团队 | 🔁 | [论文](https://arxiv.org/abs/2605.21032) | 正交投影梯度 + 时间正则化解决静态-动态参数信用分配，实现物理一致 4D 重建。 |
| **GEM**: Gaussian Evolution Model for Occupancy Forecasting and Motion Planning | arXiv (2026-5) | Saurabh Bagchi 团队 | — | [论文](https://arxiv.org/abs/2605.17682) | 非自回归连续 4D 高斯占据世界模型，支持任意时刻查询与运动规划。 |
| **Real2Sim**: A Physics-driven and Editable Gaussian Splatting Framework for Autonomous Driving Scenes | arXiv (2026-5) | Ruimin Ke 团队 | — | [论文](https://arxiv.org/abs/2605.13591) | 4DGS + 可微物质点法，支持实例级编辑与碰撞后轨迹的物理感知驾驶场景合成。 |
| **HERMES++**: Toward a Unified Driving World Model for 3D Scene Understanding and Generation | arXiv (2026-4) | Xiang Bai 团队 | — | [论文](https://arxiv.org/abs/2604.28196) | 统一 3D 场景理解与未来几何预测的驾驶世界模型，采用 BEV + LLM 增强世界查询。 |
| **OccDirector**: Language-Guided Behavior and Interaction Generation in 4D Occupancy Space | arXiv (2026-4) | Jianbing Shen 团队 | ⏳ | [论文](https://arxiv.org/abs/2604.22240) | 由自然语言脚本生成 4D occupancy 中的连续多车行为，history-prefix anchoring 保持长时序一致性。 |
| **DLWM**: Dual Latent World Models enable Holistic Gaussian-centric Pre-training in Autonomous Driving | arXiv (2026-4) | Shaojie Shen 团队 | — | [论文](https://arxiv.org/abs/2604.00969) | 双潜世界模型（占据流 + 规划流）实现高斯中心式自动驾驶预训练。 |
| **DynamicVGGT**: Learning Dynamic Point Maps for 4D Scene Reconstruction in Autonomous Driving | arXiv (2026-3) | Xiangyang Xue 团队 | — | [论文](https://arxiv.org/abs/2603.08254) | 扩展 VGGT 至动态 4D，联合预测当前与未来点图并引入运动感知注意力。 |
| **OccWorld**: Learning a 3D Occupancy World Model for Autonomous Driving | ECCV (2023-11) | 清华大学 | — | [论文](https://arxiv.org/abs/2311.16038) \| [代码](https://github.com/wzzheng/OccWorld) | 基于 3D 占用栅格的世界模型，在统一框架内联合预测未来场景演化与自车轨迹，无需高精地图与人工标注。 |

[↑ 返回研究问题](#按研究问题浏览)

## 数据生成与增强

| 论文 | 发表 | 机构 | 交互能力 | 链接 | 一句话点评 |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Breaking survivorship bias in driving world models** | arXiv (2026-11) | University of Wisconsin–Madison | 🎮 | [论文](https://arxiv.org/abs/2611.11516) \| [项目](https://zihaosheng.github.io/NWM/) | 混合日常与真实事故视频训练轨迹条件世界模型，以边界框损失约束控制；100 个事故场景中碰撞前 0.5 秒的碰撞召回为 86%，Vista 为 9%。200 个刻意筛选的 NAVSIM 策略分歧场景中，所选轨迹平均 PDMS 为 0.783，对照 0.637；实车数据仅离线候选比较，未验证闭环驾驶，也未单独隔离事故数据的因果收益。 |
| **Self-Aware AL**: Self-Aware Active Learning Enables Continual Improvement in Autonomous Driving | arXiv (2026-8) | Dimitrios Kanoulas 团队 | — | [论文](https://arxiv.org/abs/2608.29772) | 指出驾驶系统多从被动经验学习、缺乏「知道自己不会」的机制，罕见分布偏移与长尾事件因此导致突发失效；提出自我感知的主动学习框架，让智能体估计自身能力不足、及时求助人类，并把安全关键的偶遇转化为可学习的训练信号，实现自动驾驶系统的持续改进。 |
| **Threat-guided Policy-aware Scene Perturbation for Safe Autonomous Driving with Online Reinforcement Learning** | arXiv (2026-8) | Zongzhang Zhang 团队 | — | [论文](https://arxiv.org/abs/2608.10403) | 策略感知场景编码器选择关键物体扰动，威胁引导生成高训练价值安全场景。 |
| **muSync-GS**: Physics-Synchronized Driving Video Synthesis for Weather and Geometric Road Hazards | arXiv (2026-8) | Zilin Bian 团队 | — | [论文](https://arxiv.org/abs/2608.04412) | 将降水、轮胎摩擦、路面高程与车辆动力学耦合，实现物理同步的驾驶视频合成。 |
| **RealWeather**: Realistic and Scene-Faithful Weather Translation with Driving World Models | arXiv (2026-8) | Guanbin Li 团队 | — | [论文](https://arxiv.org/abs/2608.02953) | 渐进真实度自举 + 场景保真强化学习优化，实现驾驶世界模型的双向天气迁移。 |
| **CCFM**: Collision-Constrained Flow Matching for Safety-Critical Scenario Generation | arXiv (2026-7) | Ruwen Qin 团队 | — | [论文](https://arxiv.org/abs/2607.04451) | 硬约束定义四类碰撞，流匹配 + 高斯-牛顿投影保证碰撞类型可控。 |
| **DriveWeaver**: Point-Conditioned Video Inpainting for Controllable Vehicle Insertion in Autonomous Driving Simulation | arXiv (2026-6) | Li Zhang 团队 | — | [论文](https://arxiv.org/abs/2606.31918) | 点云条件视频修复实现可控车辆插入，并提取 3DGS 支持实时渲染。 |
| **Scenario Generation for Testing of Autonomous Driving Systems Using Real-World Failure Records** | arXiv (2026-6) | Chuchu Fan 团队 | — | [论文](https://arxiv.org/abs/2606.31131) | 从 NHTSA 真实事故记录的类别与上下文信息出发，用 LLM 生成可执行测试场景。 |
| **TrafficAlign**: Aligning Large Language Models for Traffic Scenario Generation | arXiv (2026-6) | Tianyi Zhang 团队 | — | [论文](https://arxiv.org/abs/2606.29097) | 基于真实视频合成场景并验证对齐 LLM，生成场景使三模型碰撞率提升 10.8%。 |
| **D-V2S**: From Driving Videos to Simulatable Scenarios | arXiv (2026-6) | Antonio Manuel López 团队 | — | [论文](https://arxiv.org/abs/2606.21993) | VLM 生成场景描述 + LLM 转可执行脚本，实现 90% 语义元素覆盖的视频到可仿真场景转换。 |
| **RiskFlow**: Fast and Faithful Safety-Critical Traffic Scenario Generation | arXiv (2026-6) | Guofa Li 团队 | — | [论文](https://arxiv.org/abs/2606.06423) | 动作空间传输 + JVP 目标单次前向生成，输出空间引导关键智能体冒险。 |
| **RS2AD-LiDAR**: End-to-End Autonomous Driving LiDAR Data Generation from Roadside Sensor Observations | arXiv (2026-5) | Keqiang Li 团队 | — | [论文](https://arxiv.org/abs/2605.23406) | 从路侧传感器观测生成端到端自动驾驶可用 LiDAR 数据。 |
| **Sensor2Sensor**: Cross-Embodiment Sensor Conversion for Autonomous Driving | arXiv (2026-5) | Chiyu Max Jiang 团队 | — | [论文](https://arxiv.org/abs/2605.22809) | 生成式范式将网络单目行车视频转换为多视角相机 + 激光雷达多模态传感器数据。 |
| **ScenePilot**: Controllable Boundary-Driven Critical Scenario Generation | arXiv (2026-5) | Cheng-zhong Xu 团队 | — | [论文](https://arxiv.org/abs/2605.21168) | RSS 物理可行性 + 在线风险预测器的约束多目标强化学习，生成边界带场景。 |
| **Conditional Flow-VAE for Safety-Critical Traffic Scenario Generation** | arXiv (2026-5) | Raquel Urtasun 团队 | — | [论文](https://arxiv.org/abs/2605.04366) | 条件潜流匹配将名义场景分布匹配为安全关键 rollout。 |
| **DriveFix**: Spatio-Temporally Coherent Driving Scene Restoration | arXiv (2026-3) | Qi Guo 团队 | — | [论文](https://arxiv.org/abs/2603.16306) | 交错扩散 Transformer 建模时序依赖与跨相机一致性，实现 4D 驾驶场景修复。 |
| **Risk-Controllable Multi-View Diffusion for Driving Scenario Generation** | arXiv (2026-3) | Jinhua Zhao 团队 | — | [论文](https://arxiv.org/abs/2603.11534) | 风险等级 + 物理风险建模驱动多视角扩散，区域感知 DPO 聚焦动态区。 |
| **SaFeR**: Safety-Critical Scenario Generation via Feasibility-Constrained Token Resampling | arXiv (2026-3) | Jianxun Cui 团队 | — | [论文](https://arxiv.org/abs/2603.04071) | 离散下一 token 预测 + 差分注意力 + 最大可行域约束的重采样生成对抗场景。 |
| **Map-Agnostic Interactive Safety-Critical Scenario Generation via Multi-Objective Tree Search** | arXiv (2026-3) | Chen Sun 团队 | — | [论文](https://arxiv.org/abs/2603.03978) | MCTS + UCB/LCB 混合策略，地图无关 SUMO 微观模型生成交互场景。 |
| **AnchorDrive**: LLM Scenario Rollout with Anchor-Guided Diffusion Regeneration | arXiv (2026-3) | Chen Xiong 团队 | — | [论文](https://arxiv.org/abs/2603.02542) | LLM 闭环驾驶员智能体生成锚点 + 扩散再生成完整轨迹，兼顾可控与真实。 |
| **SAGE**: Steerable Adversarial Scenario Generation through Test-Time Preference Alignment | arXiv (2025-9) | Jian Sun 团队 | — | [论文](https://arxiv.org/abs/2509.20102) | 将对抗性与真实性作为可权衡软偏好，测试时模型权重插值连续调节攻击强度。 |
| **OLiDM**: Object-aware LiDAR Diffusion Models for Autonomous Driving | arXiv (2024-12) | Jianbing Shen 团队 | — | [论文](https://arxiv.org/abs/2412.17226) | 从场景级生成下沉到对象-场景联合生成，验证生成 LiDAR 对 3D 检测等下游任务的增益。 |
| **MagicDrive**: Street View Generation with Diverse 3D Geometry Control | ICLR (2023-10) | UCLA (cure-lab) | — | [论文](https://arxiv.org/abs/2310.02601) \| [代码](https://github.com/cure-lab/MagicDrive) | 支持 BEV 地图、3D 框、相机位姿等多源几何控制的街景生成方法，可用于下游感知任务的 3D 数据增强。 |

[↑ 返回研究问题](#按研究问题浏览)

## 评测与安全验证

| 论文 | 发表 | 机构 | 交互能力 | 链接 | 一句话点评 |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **CrashTransfer**: Evaluating Autonomous Vehicle Safety with Dashcam Crash-Conditioned World Models | arXiv (2026-12) | 卡内基梅隆大学 / NVIDIA / 华盛顿大学 / 斯坦福大学 | 🎮 🔁 | [论文](https://arxiv.org/abs/2612.03058) \| [项目](https://kensukenk.github.io/CrashTransfer/) | 将行车记录仪中的危险交互迁移到正常驾驶视频，再重建轨迹供仿真回放。在筛选的 375 个场景和 11 种策略配置中，最低碰撞率为 18.4%（Alpamayo 2 Edge）。自车依据新观测闭环控制，其他车辆沿固定轨迹行驶。碰撞统计不区分责任。 |
| **Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving** | WACV Workshop (2026-11) | University of Central Florida | 🎮 ⚡ | [论文](https://arxiv.org/abs/2611.24840) \| [代码](https://github.com/binayksingh/does-action-matter) | 按给定自车速度和横摆角速度预测语义分割。Cityscapes 的 0.54 秒预测中，FiLM 使用实际动作比无动作基线高 2.46 个 mIoU 点，打乱动作后比实际动作低 23.17 点。V100 上用 256×512 输入单步预测耗时 20.5 ms。干预衡量动作敏感性，真实替代动作的结果仍待验证。 |
| **VehDyn**: A Driving World Model Benchmark for Vehicle Dynamics | arXiv (2026-9) | 得克萨斯大学奥斯汀分校 / 加州大学伯克利分校 | — | [论文](https://arxiv.org/abs/2609.33264) | 用 CARLA 画面配 CarSim 多体动力学，10080 组全因子配置，同步记录位置、速度和姿态，评 12 个驾驶视频世界模型的轨迹、运动学和动力学一致性。10/12 的轨迹指标已在真值 20% 以内，动力学一致性没有模型达到真值的 92%，画质和动力学得分只弱相关。DrivingWorld 最高，其后是 Cosmos 3 Nano 和 LTX-Video 2.5。数据和指标在接收后放出。 |
| **How Can Driving World Models Do Counterfactual Prediction?** | arXiv (2026-8) | Ziran Wang 团队 | — | [论文](https://arxiv.org/abs/2608.11601) | 形式化驾驶世界模型作为反事实仿真器的条件，分析因果可识别性与估计偏差。 |
| **VIScore**: Diagnosing Planning-Relevant Quality in Latent World Models | arXiv (2026-8) | Morgan Levine 团队 | — | [论文](https://arxiv.org/abs/2608.11174) | 诊断潜世界模型中与规划相关的质量问题的评价分数。 |
| **CMU-Drive and V2V-VLA: Cooperative Multi-agent Unified Driving with Reasoning Benchmark** | arXiv (2026-8) | Stephen F. Smith 团队 | 🔁 | [论文](https://arxiv.org/abs/2608.07621) | 首个多车协同闭环端到端驾驶基准与 V2V-VLA 模型，联合生成动作、航点、推理与通信。 |
| **SPHINX**: First Explain, Then Explore | arXiv (2026-6) | My T. Thai 团队 | — | [论文](https://arxiv.org/abs/2606.17482) | 先用可解释 AI 分析策略失败再定向生成对抗场景，提升鲁棒性。 |
| **EvoDrive**: Pareto Evolution for Safety-Critical Autonomous Driving via Self-Improving LLM Agents | arXiv (2026-6) | Wei Ma 团队 | — | [论文](https://arxiv.org/abs/2606.03678) | 仿真锚定 actor-critic + 自演化评估器路由，帕累托档案保持攻击-真实权衡。 |
| **CARS**: Learning Responsibility-Attributed Adversarial Scenarios for Testing Autonomous Vehicles | arXiv (2026-5) | Cheng Wang 团队 | — | [论文](https://arxiv.org/abs/2605.13751) | 上下文感知对手选择 + 生成对抗策略，碰撞场景可归责且法规对齐。 |
| **MDrive**: Benchmarking Closed-Loop Cooperative Driving for End-to-End Multi-agent Systems | arXiv (2026-5) | Jiaqi Ma 团队 | 🔁 | [论文](https://arxiv.org/abs/2605.10904) | 225 场景的闭环协同驾驶基准，揭示多智能体感知共享与协商的收益与局限。 |
| **Dynasto**: Validity-Aware Dynamic-Static Parameter Optimization for Autonomous Driving Testing | arXiv (2026-3) | Foutse Khomh 团队 | — | [论文](https://arxiv.org/abs/2603.21427) | RL 对手 + 时序逻辑有效性 + 遗传算法搜索初始条件，有效失败率提升 60-70%。 |
| **STADA**: Specification-based Testing for Autonomous Driving Agents | arXiv (2026-3) | Matthew B. Dwyer 团队 | — | [论文](https://arxiv.org/abs/2603.10940) | 从 LTLf 形式规范系统生成所有初始场景与续延，覆盖率为最佳基线 2 倍。 |
| **Safety-Centered Scenario Generation for Autonomous Vehicles** | arXiv (2026-3) | Aliasghar Moj Arab 团队 | — | [论文](https://arxiv.org/abs/2603.03574) | HARA 驱动的参数化安全场景框架，映射 ISO 26262 安全目标。 |
| **DriveCombo**: Benchmarking Compositional Traffic Rule Reasoning in Autonomous Driving | arXiv (2026-3) | Kaicheng Yu 团队 | — | [论文](https://arxiv.org/abs/2603.01637) | 组合式交通规则推理基准，评估驾驶系统对复杂规则的理解能力。 |
| **WorldLens**: Full-Spectrum Evaluations of Driving World Models in Real World | arXiv (2025-12) | Ziwei Liu 团队 | — | [论文](https://arxiv.org/abs/2512.10958) | 从生成、重建、动作跟随、下游任务和人类偏好五个方面评价驾驶世界模型。 |
| **Seeking to Collide: Generating Adversarial Trajectories for Testing Autonomous Vehicles** | arXiv (2025-5) | Ye Tian 团队 | — | [论文](https://arxiv.org/abs/2505.00972) | 根据当前状态推断危险意图，生成可行的对抗轨迹，以 intent-planner memory 支持在线检索。 |
| **LLM-attacker**: Using LLMs to Identify Adversarial Drivers for Testing Autonomous Vehicles | arXiv (2025-1) | Ye Tian 团队 | — | [论文](https://arxiv.org/abs/2501.15850) | 多个 LLM agent 识别最适合作为攻击者的交通参与者，再优化其轨迹形成迭代反馈。 |

[↑ 返回研究问题](#按研究问题浏览)
