# Week 25 — Document indexing

## 1. 复习与学习目标 (Review)
解析、文本块、overlap、offset、TF-IDF、文档来源。

## 2. 核心公式与原理 (Theory)
$\mathrm{tfidf}(t,d)=\mathrm{tf}(t,d)\,\mathrm{idf}(t)$；归一化向量的点积等于 cosine。源位置应在原始抽取文本中可追溯。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 25

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
调整 chunk size 和 stride；检查 evidence 文本是否等于原文切片；构造跨 chunk 的查询。

## 5. 知识验收 (Assessment)
为什么 chunk 太小丢上下文，太大降低定位精度？PDF 页码和印刷页码为什么可能不同？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
