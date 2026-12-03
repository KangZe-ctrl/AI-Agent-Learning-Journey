# Week 28 — Tool calling and agent loop

## 1. 复习与学习目标 (Review)
Goal、state、action、observation、allowlist、step budget。

## 2. 核心公式与原理 (Theory)
状态更新 $s_{t+1}=f(s_t,a_t,o_t)$；模型可提出动作，但工具参数必须验证；这里使用确定性策略而非真实 LLM。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 28

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
添加一个允许的工具、错误参数和未知工具；将 max_steps 设为 1，观察停止行为。

## 5. 知识验收 (Assessment)
Agent 和单轮聊天的主要区别？为何不能无条件执行模型输出的任意函数？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
