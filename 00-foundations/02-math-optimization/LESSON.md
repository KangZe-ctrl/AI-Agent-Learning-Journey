# Week 02 — Math and optimization

## 1. 复习与学习目标 (Review)
向量、矩阵、特征分解、期望、方差、Bayes 和梯度。

## 2. 核心公式与原理 (Theory)
$Av=\lambda v$；$E[X]=\mu$；$\operatorname{Var}(X)=E[(X-\mu)^2]$；$P(A|B)=P(B|A)P(A)/P(B)$；中心差分 $\partial_i L\approx[L(w+\epsilon e_i)-L(w-\epsilon e_i)]/(2\epsilon)$。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 2

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
推导平方误差梯度 $2(w-3)$；改变步长 0.1 到 1.1 并解释震荡或发散；比较有限样本均值与理论值。

## 5. 知识验收 (Assessment)
梯度是更新量吗？为何差分步长过小也可能引入数值误差？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
