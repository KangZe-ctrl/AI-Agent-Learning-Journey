# Week 17 — Fine-tuning and preferences

## 1. 复习与学习目标 (Review)
SFT、LoRA、DPO、QLoRA 和 RLHF 概念。

## 2. 核心公式与原理 (Theory)
LoRA: $W=W_0+BA$，$W_0$ 冻结；DPO: $-\log\sigma(\beta[(\log\pi_\theta(y_w|x)-\log\pi_\theta(y_l|x))-(\log\pi_{ref}(y_w|x)-\log\pi_{ref}(y_l|x))])$。QLoRA 在量化基座上训练适配器；RLHF 涉及偏好信号与优化。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 17

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
改变 LoRA rank，确认基座梯度为空；手算 DPO 的正负偏好差值。当前是线性模型适配和 DPO 公式实验，不是完整 LLM 微调。

## 5. 知识验收 (Assessment)
LoRA 为什么减少可训练参数？SFT 与偏好优化的监督信号有什么区别？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
