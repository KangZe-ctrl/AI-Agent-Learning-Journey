# Week 13 — Vision Transformer

## 1. 复习与学习目标 (Review)
Patch embedding、位置编码、class token 与 Transformer encoder。

## 2. 核心公式与原理 (Theory)
对于 $H\times W$ 图像和 $P\times P$ 非重叠 patch（整除），token 数 $N=HW/P^2$；注意力分数矩阵大小为 $N\times N$（若含 CLS 则 N+1）。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 13

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
改变 patch size 并同步修改 positional embedding；估算注意力矩阵规模。

## 5. 知识验收 (Assessment)
ViT 和 CNN 如何引入空间结构？为什么 patch 大小影响计算量？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
