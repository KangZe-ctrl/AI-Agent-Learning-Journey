# Week 06 — NumPy MLP

## 1. 复习与学习目标 (Review)
XOR、隐藏层、tanh、sigmoid、BCE 与反向传播。

## 2. 核心公式与原理 (Theory)
$H=\tanh(XW_1+b_1)$；$Z=HW_2+b_2$；$P=\sigma(Z)$；$dZ=(P-Y)/N$；$dH=dZW_2^T\odot(1-H^2)$；$dW_1=X^TdH$。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 6

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
手算一个样本的前向和梯度；分别使用 1、2、8 个隐藏单元；绘制训练损失。

## 5. 知识验收 (Assessment)
为什么线性分类器无法解决 XOR？为何先计算全部梯度再更新参数？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
