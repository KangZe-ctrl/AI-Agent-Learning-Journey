# Week 31 — API, schemas and tests

## 1. 复习与学习目标 (Review)
FastAPI、Pydantic、HTTP 状态码、请求校验、TestClient。

## 2. 核心公式与原理 (Theory)
请求 schema 限制类型和长度；HTTP 422 表示请求校验失败，接口成功返回并不代表内容正确。

## 3. 源代码与手算 (Implementation)
在仓库根目录运行：

    python run_curriculum.py --week 31

或直接运行本目录的 main.py。先预测形状、输出和参数变化，再阅读代码中的变量，推导一次关键计算。示例使用小规模教学数据，不是生产模型。

## 4. 对照实验 (Experiments)
增加空字符串与超长输入测试；编写另一个只读 endpoint；理解本地 API 与生产 API 的安全差距。

## 5. 知识验收 (Assessment)
为什么业务逻辑测试与 API 测试都重要？如何验证工具输入？

- [ ] 独立解释数学原理与代码。
- [ ] 运行实验并记录实际输出。
- [ ] 修改参数并分析结果。
- [ ] 在 learning-log 中保存自己的推导、问题和观察。

状态：课程与 starter code 已准备；尚未登记学习者实际完成情况。完整课程将在学习时展开。
