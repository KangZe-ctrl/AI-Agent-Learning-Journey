# Week 35 — Ablation and experiment design

## 1. 复习与学习目标 (Review)
基线、单因素消融、配对随机种子、均值、标准误。

## 2. 核心公式与原理 (Theory)
$\bar\Delta=\frac1n\sum_i(m_i-b_i)$；$SE=s_\Delta/\sqrt n$。配对实验使用同一数据和 seed 控制部分变异。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 35

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
改变随机波动和种子数；比较 paired/unpaired 估计；明确本数据为模拟结果。

## 5. 知识验收 (Assessment)
为什么不能将模拟指标写作真实实验性能？什么情况下需要统计显著性分析？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
