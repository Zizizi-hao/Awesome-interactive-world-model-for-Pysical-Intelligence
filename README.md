<!-- 本文件由 scripts/generate_readme.py 从 data.yaml 自动生成，请勿手动编辑 -->

# Awesome Interactive World Models

**简体中文** | [English](README.en.md)

> 面向自动驾驶与具身智能的可交互世界模型

📊 共收录 **714** 篇工作 ｜ 最后更新：2026-12-29 · **[在线检索论文 ↗](https://zizizi-hao.github.io/Awesome-interactive-world-model-for-Pysical-Intelligence/)**

| 方向导读 | 完整目录 | 入门经典 | 近期精选 |
| :--- | :--- | :--- | :--- |
| [自动驾驶](#自动驾驶-autonomous-driving) | [浏览全部 169 篇](papers/driving.md) | [GAIA-1](https://arxiv.org/abs/2309.17080) | [TASC](https://arxiv.org/abs/2612.08782) |
| [具身智能](#具身智能-embodied-ai) | [浏览全部 419 篇](papers/embodied.md) | [UniSim](https://arxiv.org/abs/2310.06114) | [LinearEWM](https://arxiv.org/abs/2612.10559) |
| [通用 / 游戏](#通用--游戏-general--game) | [浏览全部 126 篇](papers/general.md) | [DreamerV3](https://arxiv.org/abs/2301.04104) | [Waypoint-2](https://arxiv.org/abs/2612.08135) |

## [研究问题地图](questions/README.md)

按问题追踪进展，已精读 15 篇样本。等级只适用于注明的子问题和实验条件。

- 理解世界 · [Q1 世界表征](questions/README.md#q1--世界应该如何被表征) · [Q2 物理与因果](questions/README.md#q2--模型能否学习物理规律与因果关系)
- 模拟世界 · [Q3 动作后果](questions/README.md#q3--如何准确预测动作产生的后果) · **[Q4 长期一致性](questions/q4.md)** · **[Q5 实时与效率](questions/q5.md)**
- 与世界交互 · [Q6 规划与决策](questions/README.md#q6--如何利用世界模型进行规划与决策) · [Q7 规模化学习](questions/README.md#q7--如何规模化地学习世界模型) · [Q8 未知环境与任务](questions/README.md#q8--如何泛化到未知环境和任务)
- 评估世界模型 · **[Q9 预测可靠性](questions/q9.md)** · [Q10 评测方法](questions/README.md#q10--如何科学地评价世界模型)

## 年度代表作

![自动驾驶、具身智能与通用世界模型的研究时间轴](docs/timeline.svg)

每年每个方向各选一篇，按 arXiv 首次提交年份排列。下方导读附论文链接。

<details><summary>交互原理与每月收录趋势</summary>

世界模型 (World Model) 通过学习环境的动态表征，实现对未来的预测与想象； 可交互世界模型进一步支持以动作 (action) 为条件的生成与控制， 为自动驾驶和具身智能提供数据引擎、神经仿真器与策略学习基础。 本仓库收录并整理该方向的代表性工作，按应用场景分类， 并标注每篇工作的交互能力维度。

<p align="center">
  <img src="assets/interactive-world-model1.png" alt="交互式世界模型：智能体与世界模型的闭环交互" width="760">
</p>

<p align="center">
  <img src="assets/monthly-paper-counts.png" alt="各类别每月收录篇数" width="760">
</p>

</details>

## 自动驾驶 Autonomous Driving

- **[GAIA-1](https://arxiv.org/abs/2309.17080)** (2023) · 观察视频、文字和自车动作如何共同控制下一段驾驶场景。
- **[OccWorld](https://arxiv.org/abs/2311.16038)** (2023) · 在三维占用网格中同时预测道路环境和自车轨迹。
- **[Vista](https://arxiv.org/abs/2405.17398)** (2024) · 比较转向指令、目标点和完整轨迹对驾驶视频的控制效果。
- **[GAIA-2](https://arxiv.org/abs/2503.20523)** (2025) · 改变交通参与者或道路条件，检查不同相机视角能否保持一致。
- **[WorldLens](https://arxiv.org/abs/2512.10958)** (2025) · 对照画面质量、动作跟随与下游任务表现，理解各项指标的差异。
- **[OmniDreams](https://arxiv.org/abs/2606.03159)** (2026) · 从图 1 看驾驶策略如何根据生成画面重新规划，再看图 13 中 OmniDreams 和 NuRec 对四种策略配置的排名是否一致。
- **[TASC](https://arxiv.org/abs/2612.08782)** (2026) · 固定起始画面，只改横向行驶计划，检验生成视频是否真的跟随轨迹。

**[浏览全部 169 篇](papers/driving.md)** · [可控驾驶场景生成](papers/driving.md#可控驾驶场景生成) · [闭环仿真](papers/driving.md#闭环仿真) · [驾驶规划与决策](papers/driving.md#驾驶规划与决策) · [3D / 4D 场景建模](papers/driving.md#3d--4d-场景建模) · [数据生成与增强](papers/driving.md#数据生成与增强) · [评测与安全验证](papers/driving.md#评测与安全验证)

## 具身智能 Embodied AI

<p align="center">
  <a href="assets/wam-survey.png">
    <img src="assets/wam-survey.png" alt="从潜在世界模型、视觉语言动作模型（VLA）和视频动作模型到统一世界动作模型的时间线" width="100%">
  </a><br>
  <strong>世界动作模型（WAM）的演进</strong><br>
  <sub>Lu 等（2026），<a href="https://arxiv.org/pdf/2609.16074v1#page=1">World-Action Models for Robot Learning and Control: A Survey</a>，图 1</sub>
</p>

- **[UniSim](https://arxiv.org/abs/2310.06114)** (2023) · 从动作预测视觉后果，再用模拟经验训练机器人策略。
- **[NWM](https://arxiv.org/abs/2412.03572)** (2024) · 预演几条候选路线的第一视角画面，再选择通向目标的动作。
- **[Ctrl-World](https://arxiv.org/abs/2510.10125)** (2025) · 看机器人如何利用位姿检索历史画面，在多视角模拟器中评估策略。
- **[DreamDojo](https://arxiv.org/abs/2602.06949)** (2026) · 看模型如何从人的第一视角视频学会预测动作后果，再对照水果装袋实验中的模拟表现与真机表现。
- **[ViTacWorld](https://arxiv.org/abs/2607.22530)** (2026) · 相机看不清接触时，触觉预测能给操作策略补充哪些信息？
- **[CheckVLA](https://arxiv.org/abs/2607.26789)** (2026) · 对照预测和实际观测，判断机器人何时需要修正尚未执行的动作。
- **[LinearEWM](https://arxiv.org/abs/2612.10559)** (2026) · 用双臂动作预测三个相机的画面，把模拟观测反馈给正在训练的策略。

**[浏览全部 419 篇](papers/embodied.md)** · [世界动作模型](papers/embodied.md#世界动作模型) · [具身仿真与视频预测](papers/embodied.md#具身仿真与视频预测) · [预测控制与规划](papers/embodied.md#预测控制与规划) · [潜在动力学与表征](papers/embodied.md#潜在动力学与表征) · [策略学习与迁移](papers/embodied.md#策略学习与迁移) · [接触与物理交互](papers/embodied.md#接触与物理交互) · [导航与移动](papers/embodied.md#导航与移动) · [评测与综述](papers/embodied.md#评测与综述)

## 通用 / 游戏 General / Game

- **[DreamerV3](https://arxiv.org/abs/2301.04104)** (2023) · 在潜在空间中预演动作结果，理解策略如何从想象的经验中学习。
- **[TD-MPC2](https://arxiv.org/abs/2310.16828)** (2023) · 对比直接训练策略与在潜在动力学模型中优化短期动作序列。
- **[DIAMOND](https://arxiv.org/abs/2405.12399)** (2024) · 借 Atari 游戏观察微小的视觉细节如何影响策略学习。
- **[GameNGen](https://arxiv.org/abs/2408.14837)** (2024) · 从玩家动作和此前画面生成 DOOM 的下一帧，观察误差如何累积。
- **[Matrix-Game](https://arxiv.org/abs/2506.18701)** (2025) · 看键盘移动和鼠标转向如何共同控制 Minecraft 画面。
- **[Beyond Pixels](https://arxiv.org/abs/2612.07837)** (2026) · 将游戏状态预测和画面渲染分开后，在预测状态中训练的策略能否迁移到 RocketSim，在 3 秒内触球？
- **[Waypoint-2](https://arxiv.org/abs/2612.08135)** (2026) · 拆开历史编码与逐帧去噪，分别看生成速度和鼠标控制精度。

**[浏览全部 126 篇](papers/general.md)** · [游戏与多智能体](papers/general.md#游戏与多智能体) · [实时生成与控制](papers/general.md#实时生成与控制) · [长时生成与记忆](papers/general.md#长时生成与记忆) · [通用表征与学习](papers/general.md#通用表征与学习) · [物理与因果建模](papers/general.md#物理与因果建模) · [评测与诊断](papers/general.md#评测与诊断)

## 离线检索

下载仓库后，用浏览器打开 [`docs/index.html`](docs/index.html)。支持中英文搜索，可按研究主题、年份、发表场所、能力和代码链接筛选。无需启动服务器。

## 如何贡献

欢迎通过 Issue / PR 补充或修正条目。论文条目按分类存放在 [`data/`](data/) 目录下（入口为 [`data.yaml`](data.yaml)），请在数据文件中维护中英文点评，并运行 `python3 scripts/generate_readme.py` 同时重新生成双语主页、目录、时间轴和检索数据，字段规范见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

## License

本仓库内容采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 许可。
