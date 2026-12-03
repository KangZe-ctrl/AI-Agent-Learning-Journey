# Week 26 — Hybrid retrieval

## 1. 复习与学习目标 (Review)
稀疏检索、低秩向量、cosine、RRF、reranking。

## 2. 核心公式与原理 (Theory)
$RRF(d)=\sum_i1/(k+r_i(d))$；稀疏词匹配和稠密语义向量可互补。代码使用低秩 SVD 作为教学 dense baseline。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 26

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
比较 sparse、dense 和融合排序；改变查询及 RRF k；用固定标注计算 recall@k。

## 5. 知识验收 (Assessment)
为什么检索和 reranking 常分两阶段？SVD toy 与预训练语义 embedding 的区别是什么？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
