# Week 04 — Classification and ensembles

## 1. 复习与学习目标 (Review)
逻辑回归、KNN、SVM、树、随机森林、Boosting。

## 2. 核心公式与原理 (Theory)
$p=\sigma(w^Tx+b)$；$F_1=2PR/(P+R)$；ROC-AUC 衡量正负样本的排序区分能力。随机森林用随机采样与特征子集，Boosting 逐步拟合误差。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 4

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
查看混淆矩阵，改变分类阈值并比较 precision/recall；在 Pipeline 中拟合标准化器以避免数据泄漏。

## 5. 知识验收 (Assessment)
SVM margin 和逻辑回归概率有什么差别？为什么准确率在不平衡数据上可能误导？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
