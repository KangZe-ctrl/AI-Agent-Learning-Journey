# Week 01 — Python and NumPy

## 1. 复习与学习目标 (Review)
Python 函数、类、NumPy 向量化与广播。

## 2. 核心公式与原理 (Theory)
$X\in\mathbb R^{N\times d},\ w\in\mathbb R^d,\ y=Xw+b$。第 i 行是独立样本；随机种子用于复现，不代表模型已经训练。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 1

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
先手算一行，再比较循环和矩阵乘法；将输入从 3 维改成 5 维并同步修改权重。

## 5. 知识验收 (Assessment)
为什么 (10,3) @ (3,) 输出 (10,)？广播偏置与显式重复有什么区别？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
