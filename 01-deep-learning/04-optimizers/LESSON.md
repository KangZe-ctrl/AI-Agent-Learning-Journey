# Week 08 — Optimizers and initialization

## 1. 复习与学习目标 (Review)
SGD、Momentum、Adam、Xavier、梯度裁剪。

## 2. 核心公式与原理 (Theory)
SGD: $\theta\leftarrow\theta-\eta g$；Adam: $m_t=\beta_1m_{t-1}+(1-\beta_1)g_t$，$v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2$，使用偏差校正后的矩估计更新。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 8

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
从相同初始参数比较三种优化器；记录 loss 曲线；改变裁剪阈值。

## 5. 知识验收 (Assessment)
Momentum 与 Adam 的状态是什么？为什么优化器比较必须控制初始参数和训练预算？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
