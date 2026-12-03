# Week 09 — Generalization

## 1. 复习与学习目标 (Review)
训练/验证/测试、Dropout、Weight Decay、BatchNorm、Early Stopping。

## 2. 核心公式与原理 (Theory)
$L_{reg}=L+\lambda\|w\|^2$ 是一种正则化目标；AdamW 的解耦权重衰减与此不完全等价。Dropout 训练时随机屏蔽特征，推理时关闭。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 9

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
去掉 dropout 或 weight decay 重新运行；比较验证曲线；最后只评估一次测试集。

## 5. 知识验收 (Assessment)
为什么 model.eval() 重要？为什么不能把验证集作为反向传播训练数据？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
