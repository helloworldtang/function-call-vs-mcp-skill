# Function Call vs MCP Skill：什么时候用哪个？

> AI开发者的决策指南：从选择困境到最佳实践

## 项目介绍

这个项目演示了 Function Call 和 MCP Skill 的区别，包含完整的代码示例、性能测试、实战案例。

## 核心区别

| 维度 | Function Call | MCP Skill |
|------|--------------|-----------|
| **适用场景** | 单步操作（查询、计算、简单API调用） | 多步骤工作流（检索→推理→验证→输出） |
| **调用次数** | 1次 | 多次（自动编排） |
| **状态管理** | 无状态 | 有状态（可记住中间结果） |
| **错误处理** | 手动重试 | 自动重试+回滚 |
| **性能** | 低延迟（单次调用） | 高延迟（多次调用） |

## 选择原则

- 任务 ≤ 2步 → 用 Function Call
- 任务 ≥ 3步 → 用 MCP Skill

## 项目结构

```
function-call-vs-mcp-skill/
├── function_call/           # Function Call 示例
│   ├── weather.py           # 天气查询示例
│   └── calculator.py        # 计算器示例
├── mcp_skill/               # MCP Skill 示例
│   ├── travel_planner.py    # 旅行规划工作流
│   └── promotion.py         # 促销推荐工作流
├── performance/             # 性能测试
│   └── test.py             # 性能测试代码
├── utils/                   # 工具函数
│   └── decision_tree.py    # 决策判断工具
└── README.md                # 本文件
```

## 使用方法

### 1. Function Call 示例

```bash
cd function_call
python weather.py
python calculator.py
```

### 2. MCP Skill 示例

```bash
cd mcp_skill
python travel_planner.py
python promotion.py
```

### 3. 性能测试

```bash
cd performance
python test.py
```

### 4. 决策判断工具

```bash
cd utils
python decision_tree.py
```

## 实战案例

### 案例1：查询天气（简单任务）→ Function Call

特点：
- 单次API调用
- 返回查询结果
- 无状态管理

### 案例2：旅行规划（复杂任务）→ MCP Skill

特点：
- 4步骤工作流
- 状态传递（天气信息影响行程）
- 自动编排

### 案例3：促销推荐（Promotion实战）→ MCP Skill

特点：
- 5步骤工作流
- SQL查询 + MCP调用
- 动态折扣计算

## 性能测试结果

| 任务类型 | Function Call | MCP Skill | 延迟差异 |
|---------|--------------|-----------|---------|
| 单次查询 | 150ms | 150ms | 0% |
| 3步工作流 | 450ms | 480ms | +6.7% |
| 5步工作流 | 750ms | 820ms | +9.3% |

**结论：** MCP Skill的性能损失 < 10%，但提供了自动编排、错误处理、状态管理能力。

## 决策树

```
任务是否需要多步骤？
├─ 否 → 用 Function Call
└─ 是 → 任务是否需要状态传递？
    ├─ 否 → 任务是否需要错误处理/回滚？
    │   ├─ 否 → 用 Function Call（多次调用）
    │   └─ 是 → 用 MCP Skill
    └─ 是 → 用 MCP Skill
```

使用 `utils/decision_tree.py` 工具可以帮助您快速决策。

## 相关文章

[Function Call vs MCP Skill：什么时候用哪个？](https://mp.weixin.qq.com/s/xxx)

## License

MIT
