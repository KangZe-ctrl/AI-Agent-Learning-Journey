# Week 32 — Deployment and MLOps

## 1. 复习与学习目标 (Review)
配置、密钥隔离、可复现性、监控、日志、Docker 和发布概念。

## 2. 核心公式与原理 (Theory)
$Accuracy=\frac{TP+TN}{N}$；配置 hash 可识别实验版本但不是完整的环境复现。记录模型版本、数据版本、seed 和延迟。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 32

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
改变 MODEL_NAME，检查 hash；加入错误计数；设计 Dockerfile 和健康检查作为后续实践。

## 5. 知识验收 (Assessment)
为什么不应把 API key 写入仓库？为什么平均延迟不足以描述尾部延迟？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
