# Week 15 — Trainable Mini-GPT

## 1. 复习与学习目标 (Review)
因果 Transformer、字符级 tokenizer、shifted labels、交叉熵和自回归生成。

## 2. 核心公式与原理 (Theory)
$P(x_{1:T})=\prod_tP(x_t|x_{<t})$；$L=-\frac1N\sum_t\log p_\theta(x_{t+1}|x_{\le t})$；每个位置 logits 映射到词表。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 15

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
先运行 PyTorch autograd；在 Mini-GPT 中观察首末 loss；改变 context、学习率和温度；添加验证集再评价泛化。

## 5. 知识验收 (Assessment)
为什么训练可并行计算多个位置而生成必须逐步进行？因果掩码如何避免泄漏？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
