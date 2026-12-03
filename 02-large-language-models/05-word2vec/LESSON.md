# Week 14 — Word2Vec

## 1. 复习与学习目标 (Review)
Skip-gram、上下文窗口、负采样、Embedding。

## 2. 核心公式与原理 (Theory)
$L=-\log\sigma(v_w^Tu_c)-\sum_{j=1}^k\log\sigma(-v_w^Tu_{n_j})$。通过上下文任务优化向量，而非预先赋予语义坐标。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 14

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
改变窗口与负样本数量；比较训练损失和 cosine；记录小语料的局限。

## 5. 知识验收 (Assessment)
为什么 token ID 不直接代表词义？为什么随机向量的 cosine 不能证明语义相似？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
