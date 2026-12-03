# Week 23 — DQN

## 1. 复习与学习目标 (Review)
函数近似、经验回放、目标网络、TD error。

## 2. 核心公式与原理 (Theory)
$y=r+\gamma(1-done)\max_a Q_{target}(s',a)$；优化 $Q_\theta(s,a)$ 与 y 的 Huber loss。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 23

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
移除目标网络对比稳定性；改变 buffer 和探索率；另建随机策略基线。

## 5. 知识验收 (Assessment)
Replay buffer 如何降低相邻经验相关性？为何终止状态的目标不含未来价值？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
