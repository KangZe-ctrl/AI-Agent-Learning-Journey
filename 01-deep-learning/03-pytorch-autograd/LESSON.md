# Week 07 — PyTorch autograd

## 1. 复习与学习目标 (Review)
Tensor、requires_grad、计算图、nn.Module、优化器。

## 2. 核心公式与原理 (Theory)
$f(w)=w^2+3w$，$f'(2)=7$；训练执行 zero_grad、forward、loss、backward、step。Autograd 计算链式法则，不自动更新参数。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 7

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
手算梯度并对比 .grad；改变学习率；保存和重新载入 state_dict。

## 5. 知识验收 (Assessment)
梯度为何需要清零？detach 与 no_grad 有何区别？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
