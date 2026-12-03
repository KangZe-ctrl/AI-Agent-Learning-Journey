# Week 27 — Grounding and knowledge graphs

## 1. 复习与学习目标 (Review)
证据跨度、claim-source 边、检索评估、拒答。

## 2. 核心公式与原理 (Theory)
检索 recall@k=$|R_k\cap G|/|G|$；引用存在性、精确引文匹配与语义蕴含是三个不同检查。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 27

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
构造错误 source ID、正确 ID 但错误结论、原文直接支持三种例子。

## 5. 知识验收 (Assessment)
为什么真实 DOI 不能证明论文支持某个论断？什么时候必须标为未核实？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
