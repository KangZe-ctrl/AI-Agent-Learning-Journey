# Week 16 — Encoder and decoder

## 1. 复习与学习目标 (Review)
Encoder-only、Decoder-only、Encoder-Decoder、Cross-Attention。

## 2. 核心公式与原理 (Theory)
Self-attention: $Q=XW_Q,K=XW_K,V=XW_V$；cross-attention: $Q=H_{dec}W_Q,K=H_{enc}W_K,V=H_{enc}W_V$。BERT-style MLM 是训练目标，T5-style 条件生成需要源和目标。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 16

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
修改 source/target 长度；检查输出形状；添加输入 mask 并观察被允许访问的位置。

## 5. 知识验收 (Assessment)
BERT 的双向上下文与 GPT 的因果掩码有何不同？本示例未进行真正 MLM 或翻译训练。

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
