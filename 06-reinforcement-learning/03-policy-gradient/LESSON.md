# Week 24 — Policy gradient, actor-critic and PPO

## 1. 复习与学习目标 (Review)
策略分布、价值基线、优势、importance ratio 与裁剪。

## 2. 核心公式与原理 (Theory)
$\nabla J=E[\nabla\log\pi_\theta(a|s)A]$；$r_t=\pi_\theta/\pi_{old}$；PPO clipped objective $E[\min(r_t A,\operatorname{clip}(r_t,1-\epsilon,1+\epsilon)A)]$。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 24

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
调 clip 参数和 critic；比较策略正确率；理解上下文 bandit 没有跨时间奖励。

## 5. 知识验收 (Assessment)
价值函数和策略分别学习什么？此示例与完整轨迹 PPO（GAE、rollout）有何区别？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
