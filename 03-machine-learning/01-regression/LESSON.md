# Week 03 — Regression

## 1. 复习与学习目标 (Review)
最小二乘、线性回归、Ridge 与 Lasso。

## 2. 核心公式与原理 (Theory)
$L=\|Xw-y\|_2^2/n$；Ridge 增加 $\lambda\|w\|_2^2$；Lasso 增加 $\lambda\|w\|_1$。正则化改变优化目标，而非直接删除验证误差。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 3

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
改变 alpha 和噪声；比较训练与测试 MSE，并打印系数稀疏性。

## 5. 知识验收 (Assessment)
为何不能用测试集选择 alpha？L1 和 L2 惩罚有什么差别？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
