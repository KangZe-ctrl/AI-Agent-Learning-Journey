# Week 12 — Graph neural networks

## 1. 复习与学习目标 (Review)
图结构、邻接矩阵、GCN、GraphSAGE 与注意力消息传递。

## 2. 核心公式与原理 (Theory)
GCN: $H'=\sigma(\tilde D^{-1/2}\tilde A\tilde D^{-1/2}HW)$；GraphSAGE 使用邻居聚合与自身特征拼接；原始 GAT 使用可学习的加性评分，本代码仅演示缩放点积注意力图聚合。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 12

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
修改邻接关系并重新计算度；比较归一化和不归一化；手算一个节点的聚合。

## 5. 知识验收 (Assessment)
GCN 的邻接权重与 Transformer 的动态 Attention 权重有什么异同？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
