# Week 10 — CNN

## 1. 复习与学习目标 (Review)
卷积、通道、感受野、padding、stride、池化。

## 2. 核心公式与原理 (Theory)
输出长度 $\lfloor(N+2P-K)/S\rfloor+1$（dilation=1）；卷积层权重参数量 $C_{out}C_{in}K_hK_w$（普通非分组卷积，不含 bias）。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 10

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
计算每层形状；修改 kernel_size 或 stride 并相应调整线性层；观察条纹分类。

## 5. 知识验收 (Assessment)
卷积权重共享有什么作用？池化与卷积的差别是什么？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
