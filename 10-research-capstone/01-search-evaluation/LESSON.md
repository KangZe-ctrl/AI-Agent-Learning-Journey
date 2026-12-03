# Week 33 — Literature search evaluation

## 1. 复习与学习目标 (Review)
固定查询、标注相关性、去重、Precision、Recall、MRR。

## 2. 核心公式与原理 (Theory)
$P@k=|R_k\cap G|/k$；$Recall@k=|R_k\cap G|/|G|$；RR 是首个相关结果的排名倒数，MRR 为跨查询平均。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 33

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
对多组查询手算并比较两个排名器；改变 k；分析漏检与误检。

## 5. 知识验收 (Assessment)
为什么不能只用一个容易的查询评价检索系统？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
