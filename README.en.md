<!-- Generated from data.yaml by scripts/generate_readme.py; do not edit manually. -->

# Awesome Interactive World Models

[简体中文](README.md) | **English**

> Interactive world models for autonomous driving and embodied AI

📊 **714** papers collected | Last updated: 2026-12-29 · **[Search the library ↗](https://zizizi-hao.github.io/Awesome-interactive-world-model-for-Pysical-Intelligence/#lang=en)**

| Reading guide | Full catalogue | Start here | Recent pick |
| :--- | :--- | :--- | :--- |
| [Autonomous Driving](#autonomous-driving) | [Browse all 169 papers](papers/driving.en.md) | [GAIA-1](https://arxiv.org/abs/2309.17080) | [TASC](https://arxiv.org/abs/2612.08782) |
| [Embodied AI](#embodied-ai) | [Browse all 419 papers](papers/embodied.en.md) | [UniSim](https://arxiv.org/abs/2310.06114) | [LinearEWM](https://arxiv.org/abs/2612.10559) |
| [General / Game](#general--game) | [Browse all 126 papers](papers/general.en.md) | [DreamerV3](https://arxiv.org/abs/2301.04104) | [Waypoint-2](https://arxiv.org/abs/2612.08135) |

## [Research questions](questions/README.en.md)

Follow the evidence across 15 selected papers. Ratings apply only to the stated subquestion and conditions.

- Understanding the World · [Q1 Representation](questions/README.en.md#q1--how-should-we-represent-the-world) · [Q2 Physics and causality](questions/README.en.md#q2--can-models-learn-physical-laws-and-causal-relationships)
- Simulating the World · [Q3 Action effects](questions/README.en.md#q3--how-can-we-accurately-predict-the-consequences-of-actions) · **[Q4 Long-term consistency](questions/q4.en.md)** · **[Q5 Real-time simulation](questions/q5.en.md)**
- Acting in the World · [Q6 Planning and decisions](questions/README.en.md#q6--how-can-world-models-support-planning-and-decision-making) · [Q7 Scaling up learning](questions/README.en.md#q7--how-can-we-scale-up-world-model-learning) · [Q8 Generalization](questions/README.en.md#q8--how-can-models-generalize-to-unfamiliar-environments-and-tasks)
- Evaluating World Models · **[Q9 Reliability](questions/q9.en.md)** · [Q10 Evaluation methods](questions/README.en.md#q10--how-should-we-evaluate-world-models-rigorously)

## Selected papers by year

![Timeline of selected driving, embodied AI and general world models](docs/timeline.en.svg)

One paper per area per year, dated by first arXiv submission. The reading guides below link to each paper.

<details><summary>How interaction works and monthly paper counts</summary>

World models learn dynamic representations of their environments to predict and imagine the future. Interactive world models further support action-conditioned generation and control, providing data engines, neural simulators, and a foundation for policy learning in autonomous driving and embodied AI. This repository collects representative work, organized by application domain and annotated with its interactive capabilities.

<p align="center">
  <img src="assets/interactive-world-model.en.svg" alt="Interactive world models: closed-loop interaction between agents and world models" width="760">
</p>

<p align="center">
  <img src="assets/monthly-paper-counts.en.png" alt="Monthly paper counts by category" width="760">
</p>

</details>

## Autonomous Driving

- **[GAIA-1](https://arxiv.org/abs/2309.17080)** (2023) · See how video, text and ego actions jointly steer a driving scene.
- **[OccWorld](https://arxiv.org/abs/2311.16038)** (2023) · Predict how the scene and the ego vehicle move together in a 3D occupancy grid.
- **[Vista](https://arxiv.org/abs/2405.17398)** (2024) · Compare steering commands, goal points and full trajectories as controls for video generation.
- **[GAIA-2](https://arxiv.org/abs/2503.20523)** (2025) · Change traffic or road conditions and check consistency across cameras.
- **[WorldLens](https://arxiv.org/abs/2512.10958)** (2025) · Compare visual quality, action following and downstream performance in the same benchmark.
- **[OmniDreams](https://arxiv.org/abs/2606.03159)** (2026) · Follow the feedback loop in Figure 1, then check whether OmniDreams and NuRec rank the four driving policy configurations in the same order in Figure 13.
- **[TASC](https://arxiv.org/abs/2612.08782)** (2026) · Hold the initial view fixed and change the lateral plan to test whether the video follows it.

**[Browse all 169 papers](papers/driving.en.md)** · [Controllable driving scenes](papers/driving.en.md#controllable-driving-scenes) · [Closed-loop simulation](papers/driving.en.md#closed-loop-simulation) · [Driving decisions and planning](papers/driving.en.md#driving-decisions-and-planning) · [3D and 4D scenes](papers/driving.en.md#3d-and-4d-scenes) · [Data generation and augmentation](papers/driving.en.md#data-generation-and-augmentation) · [Evaluation and safety testing](papers/driving.en.md#evaluation-and-safety-testing)

## Embodied AI

<p align="center">
  <a href="assets/wam-survey.png">
    <img src="assets/wam-survey.png" alt="Timeline from latent world models, vision-language-action models and video-action models to unified world-action models" width="100%">
  </a><br>
  <strong>Evolution of World-Action Models (WAMs)</strong><br>
  <sub>Figure 1 from <a href="https://arxiv.org/pdf/2609.16074v1#page=1">World-Action Models for Robot Learning and Control: A Survey</a> by Lu et al. (2026)</sub>
</p>

- **[UniSim](https://arxiv.org/abs/2310.06114)** (2023) · Predict what an action will look like and use the simulated experience to train a policy.
- **[NWM](https://arxiv.org/abs/2412.03572)** (2024) · Preview first-person views along candidate routes to choose actions that reach a goal.
- **[Ctrl-World](https://arxiv.org/abs/2510.10125)** (2025) · Follow pose-based memory retrieval and see how a multi-view simulator evaluates policies.
- **[DreamDojo](https://arxiv.org/abs/2602.06949)** (2026) · See how the model learns action effects from first-person human videos, then compare simulated and real robot performance on fruit packing.
- **[ViTacWorld](https://arxiv.org/abs/2607.22530)** (2026) · What does predicted touch add when cameras cannot see a contact clearly?
- **[CheckVLA](https://arxiv.org/abs/2607.26789)** (2026) · Compare predicted and observed states to decide when to revise pending commands.
- **[LinearEWM](https://arxiv.org/abs/2612.10559)** (2026) · Predict three camera views from dual-arm actions and feed the observations back into policy training.

**[Browse all 419 papers](papers/embodied.en.md)** · [World-action models](papers/embodied.en.md#world-action-models) · [Embodied simulation and video prediction](papers/embodied.en.md#embodied-simulation-and-video-prediction) · [Predictive control and planning](papers/embodied.en.md#predictive-control-and-planning) · [Latent dynamics and representations](papers/embodied.en.md#latent-dynamics-and-representations) · [Policy learning and transfer](papers/embodied.en.md#policy-learning-and-transfer) · [Contact and physical interaction](papers/embodied.en.md#contact-and-physical-interaction) · [Navigation and locomotion](papers/embodied.en.md#navigation-and-locomotion) · [Evaluation and surveys](papers/embodied.en.md#evaluation-and-surveys)

## General / Game

- **[DreamerV3](https://arxiv.org/abs/2301.04104)** (2023) · Trace how a policy learns from trajectories imagined in a latent world model.
- **[TD-MPC2](https://arxiv.org/abs/2310.16828)** (2023) · Compare policy learning with optimizing short action sequences in a latent dynamics model.
- **[DIAMOND](https://arxiv.org/abs/2405.12399)** (2024) · Study how small visual details in Atari games affect policy learning.
- **[GameNGen](https://arxiv.org/abs/2408.14837)** (2024) · Generate the next frame of DOOM from actions and prior frames, then examine error accumulation.
- **[Matrix-Game](https://arxiv.org/abs/2506.18701)** (2025) · See how keyboard movement and mouse rotation control the generated Minecraft view.
- **[Beyond Pixels](https://arxiv.org/abs/2612.07837)** (2026) · With game state prediction separated from rendering, can a policy trained on predicted states touch the ball within 3 seconds in RocketSim?
- **[Waypoint-2](https://arxiv.org/abs/2612.08135)** (2026) · Separate history encoding from frame denoising and compare throughput with mouse responsiveness.

**[Browse all 126 papers](papers/general.en.md)** · [Games and multi-agent interaction](papers/general.en.md#games-and-multi-agent-interaction) · [Real-time generation and control](papers/general.en.md#real-time-generation-and-control) · [Long rollouts and memory](papers/general.en.md#long-rollouts-and-memory) · [General representations and learning](papers/general.en.md#general-representations-and-learning) · [Physics and causality](papers/general.en.md#physics-and-causality) · [Evaluation and diagnostics](papers/general.en.md#evaluation-and-diagnostics)

## Offline search

Download the repository and open [`docs/index.html`](docs/index.html#lang=en) in your browser. Select **EN** for English. Search in either language and filter by topic, year, venue, capabilities and code availability. No server required.

## Contributing

Add or correct entries through Issues or pull requests. Papers are stored by category in [`data/`](data/), with [`data.yaml`](data.yaml) as the entry point. Maintain both Chinese and English summaries in the data files, then run `python3 scripts/generate_readme.py` to regenerate both guides, catalogues, timelines and search data. See [`CONTRIBUTING.en.md`](CONTRIBUTING.en.md) for the field specification.

## License

This repository's content is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
