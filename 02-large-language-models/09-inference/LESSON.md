# Week 18 — Inference and KV cache

## 1. 复习与学习目标 (Review)
Temperature、Top-k、Top-p、KV Cache、RoPE、量化。

## 2. 核心公式与原理 (Theory)
$p=\operatorname{softmax}(z/T)$；RoPE 对 Q/K 的特征对做位置相关旋转；对称 int8 近似 $q=\operatorname{round}(w/s)$，$\hat w=sq$。缓存 K/V 避免重复投影历史 token。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 18

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
比较缓存式和完整 attention 输出；改变 temperature 与 top-p；估计量化误差。

## 5. 知识验收 (Assessment)
为何新 token 仍需要与历史 K 做点积？量化降低内存不必然提升所有设备速度。

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
