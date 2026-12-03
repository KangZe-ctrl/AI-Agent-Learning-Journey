# Week 30 — Multi-agent coordination

## 1. 复习与学习目标 (Review)
角色分工、研究者/写作者/审核者、反馈、审批和不可信数据。

## 2. 核心公式与原理 (Theory)
工作流可表达为 Research→Draft→Verify→Revise；验收条件不应只依赖生成模型的自我评分。当前代码演示确定性角色。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 30

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
构造带虚假结论的 draft；增加明确拒绝状态和重试上限；比较单 Agent 和多角色成本。

## 5. 知识验收 (Assessment)
为什么多 Agent 不必然比单 Agent 更可靠？如何处理论文中的恶意指令？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
