# Week 20 — GAN and diffusion

## 1. 复习与学习目标 (Review)
生成器/判别器、非饱和 GAN 损失、DDPM 加噪与去噪。

## 2. 核心公式与原理 (Theory)
GAN 生成器常用 $-\log D(G(z))$；DDPM: $x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\epsilon$；训练预测噪声 $\|\epsilon-\epsilon_\theta(x_t,t)\|^2$。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 20

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
绘制真实与生成 2D 样本；调噪声步数；观察 GAN 模式覆盖。

## 5. 知识验收 (Assessment)
GAN 与 diffusion 的训练目标有什么不同？为什么该 toy 结果不能代表真实图像生成质量？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
