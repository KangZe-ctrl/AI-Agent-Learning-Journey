# Week 21 — Multimodal and audio

## 1. 复习与学习目标 (Review)
配对模态、CLIP-style 双向 InfoNCE、FFT 与频谱。

## 2. 核心公式与原理 (Theory)
$s_{ij}=\hat z_i^T\hat u_j/\tau$；双向对比 loss 是图到文及文到图交叉熵的平均；FFT 将时域信号变换至频域。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 21

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
改变 temperature 与模态噪声，检查配对检索；改变正弦频率和采样率。

## 5. 知识验收 (Assessment)
为什么训练集 retrieval accuracy 不是泛化证据？真实语音识别还需要哪些数据和模型？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
