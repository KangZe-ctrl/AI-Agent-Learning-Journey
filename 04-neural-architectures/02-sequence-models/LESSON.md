# Week 11 — RNN, LSTM and GRU

## 1. 复习与学习目标 (Review)
递归状态、长程依赖、门控和序列预测。

## 2. 核心公式与原理 (Theory)
RNN: $h_t=\tanh(W_xx_t+W_hh_{t-1}+b)$；LSTM: $c_t=f_t\odot c_{t-1}+i_t\odot\tilde c_t$；GRU 以更新门和重置门调节状态。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 11

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
增加序列长度；比较相同训练步数的三种模型；使用独立测试样本。

## 5. 知识验收 (Assessment)
为什么 RNN 容易梯度消失？LSTM 的 cell state 为什么有帮助？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
