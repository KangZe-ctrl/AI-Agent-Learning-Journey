# Week 22 — MDP and tabular control

## 1. 复习与学习目标 (Review)
状态、动作、奖励、折扣、Bellman、Q-learning、SARSA。

## 2. 核心公式与原理 (Theory)
$G_t=\sum_{k\ge0}\gamma^kr_{t+k+1}$；$Q\leftarrow Q+\alpha[r+\gamma\max_a Q(s',a)-Q]$；SARSA 使用实际采样的下一动作而不是 max。终止状态没有 bootstrap。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 22

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
改变 epsilon 和 gamma；比较两种算法的策略；手算一次 Q 更新。

## 5. 知识验收 (Assessment)
为什么 Q-learning 是 off-policy 而 SARSA 是 on-policy？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
