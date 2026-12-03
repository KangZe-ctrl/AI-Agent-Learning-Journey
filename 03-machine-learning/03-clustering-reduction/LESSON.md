# Week 05 — Clustering and dimensionality reduction

## 1. 复习与学习目标 (Review)
K-means、DBSCAN、层次聚类、PCA、t-SNE。

## 2. 核心公式与原理 (Theory)
K-means 最小化 $\sum_i\|x_i-\mu_{c_i}\|^2$；PCA 最大化投影方差；ARI 衡量经过随机校正的配对一致性，NMI 衡量归一化互信息。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 5

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
比较月牙数据上的三种聚类；调 DBSCAN eps；解释 PCA 与 t-SNE 可视化的不同。

## 5. 知识验收 (Assessment)
聚类标签置换是否改变 ARI？为什么 t-SNE 图上的距离不一定代表原空间距离？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
