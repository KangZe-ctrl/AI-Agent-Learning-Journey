# Week 19 — Autoencoder and VAE

## 1. 复习与学习目标 (Review)
隐变量、编码器、解码器、KL divergence、重参数化。

## 2. 核心公式与原理 (Theory)
$z=\mu+\sigma\odot\epsilon,\epsilon\sim\mathcal N(0,I)$；VAE 最小化重构负对数似然与 $D_{KL}(q(z|x)\|p(z))$ 的组合。此实验以平方误差近似重构目标。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 19

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
调 KL 权重、观察重构和采样；比较确定性自编码器和随机隐变量。

## 5. 知识验收 (Assessment)
为什么需要重参数化？VAE 的潜变量分布与普通 embedding 有什么区别？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
