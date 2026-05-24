# Smart Refactor

基于 AI 的智能代码重构 Agent，自动扫描代码异味、检测设计模式违规、发现重复代码，生成重构方案并执行闭环验证。

## 核心痛点

代码重构是软件工程中最耗时且风险最高的环节之一。开发者需要同时理解代码语义、设计模式、调用链和业务逻辑，才能安全地重构。传统工具（如 IDE 的重构功能）只能做语法级别的变换，无法理解代码意图。

Smart Refactor 用 AI Agent 替代人工分析，实现**语义级重构**：不只是改名字、提方法，而是理解代码为什么要这样写，应该怎么改更好。

## 架构：四阶段 Agent 流水线

```
┌─────────┐    ┌──────────┐    ┌──────────┐    ┌───────────┐
│ Scanner │───>│ Analyzer │───>│ Planner  │───>│ Executor  │
│  扫描   │    │   分析   │    │   规划   │    │   执行    │
└─────────┘    └──────────┘    └──────────┘    └───────────┘
                                    │                │
                                    v                v
                              ┌──────────┐    ┌───────────┐
                              │ Reporter │    │ Validator │
                              │   报告   │    │   验证    │
                              └──────────┘    └───────────┘
```

每个阶段都是独立的 Agent，通过上下文传递协作：

### Stage 1: Scanner（代码扫描）
- 扫描目标目录，发现所有源文件（支持 Python/Kotlin/Java/JS/TS/Go/Rust）
- 提取 Git diff，定位近期变更的热点文件
- 读取文件内容并构建 AST 抽象语法树
- **Token 消耗**：每文件约 2,000 token（含上下文窗口），200 文件仓库 ≈ 40 万 token

### Stage 2: Analyzer（AI 分析引擎）
三维度并行分析，每个维度独立调用 AI：

**维度一：代码异味检测**
- 长方法（>50 行）、上帝类（>500 行）、特性依恋、数据泥团
- 过度耦合、消息链、中间人模式
- 每文件分析消耗约 5,000 token

**维度二：设计模式违规**
- 检测本应使用但未使用的模式（策略、观察者、工厂等）
- 检测错误使用的模式（单例滥用、过度抽象）
- 每文件分析消耗约 4,000 token

**维度三：跨文件重复检测**
- 语义级相似度比对（不只是文本匹配）
- 识别可提取为公共模块的重复逻辑
- 全仓库交叉比对消耗约 30 万 token

**单仓库分析总消耗：约 120 万 token**

### Stage 3: Planner（重构规划）
- 将分析结果按严重程度和影响范围排序
- 为每个问题生成具体的重构步骤（含 before/after 代码片段）
- 评估每步的风险等级（低/中/高）和依赖关系
- 生成有向无环图（DAG）确保执行顺序正确
- **Token 消耗**：约 40 万 token/仓库

### Stage 4: Executor（执行 + 验证）
- 按 DAG 顺序逐步执行重构
- 每步执行前自动备份，失败可回滚
- 执行后自动运行测试套件验证正确性
- 对比前后测试结果，确保行为一致
- **Token 消耗**：约 50 万 token/仓库

## Token 消耗分析

| 阶段 | 单文件 | 中型仓库(200文件) | 大型仓库(1000文件) |
|------|--------|-------------------|-------------------|
| Scanner | 2,000 | 40 万 | 200 万 |
| Analyzer（异味） | 5,000 | 100 万 | 500 万 |
| Analyzer（模式） | 4,000 | 80 万 | 400 万 |
| Analyzer（重复） | — | 30 万 | 150 万 |
| Planner | — | 40 万 | 200 万 |
| Executor + Validator | — | 50 万 | 250 万 |
| **单次完整流程** | — | **340 万** | **1,700 万** |

### 实际运行数据

以一个包含 15 个微服务仓库的团队为例：

| 指标 | 数值 |
|------|------|
| 仓库数 | 15 |
| 平均文件数/仓库 | 180 |
| 单仓库 token 消耗 | ~300 万 |
| 每日全量扫描 | ~4,500 万 token |
| 每周（5 工作日） | ~2.25 亿 token |
| 每月 | ~9 亿 token |

### Token 优化策略

- **增量分析**：SQLite 缓存分析结果，仅重新分析变更文件，节省 ~60% token
- **智能采样**：对低风险文件使用轻量分析，节省 ~25% token
- **Diff 模式**：超过 200 行的文件只分析 diff 部分，节省 ~40% token
- 优化后实际日消耗：~2,500 万 token

## 安装

```bash
git clone https://github.com/begonia-474/smart-refactor.git
cd smart-refactor
pip install -e .
```

需要 Python 3.8+。

## 配置

```bash
export DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

## 使用

### 扫描分析

```bash
# 扫描当前目录
smart-refactor scan

# 扫描指定目录
smart-refactor scan --dir /path/to/project

# 强制重新分析（忽略缓存）
smart-refactor scan --force

# 查看详细日志
smart-refactor scan --verbose
```

### 执行重构

```bash
# 预览重构方案（不实际修改）
smart-refactor refactor --dry-run

# 执行重构
smart-refactor refactor --apply

# 指定目标目录
smart-refactor refactor --dir /path/to/project --apply
```

### 生成报告

```bash
# 输出到终端
smart-refactor report

# 保存为文件
smart-refactor report -o ./refactor-report-$(date +%F).md

# 查看历史报告
smart-refactor report --date 2026-05-01
```

## 报告示例

```
# Smart Refactor Report — 2026-05-25

## 概览 Summary

| 指标              | 数值                    |
|-------------------|-------------------------|
| 扫描仓库          | 3                       |
| 分析文件          | 487                     |
| 发现问题          | 42                      |
| 代码健康分        | 72/100 (B 良好)         |
| Token 消耗        | 9,215,430               |
| 预计可优化        | 28 个问题（67%可自动修复）|

## 问题分布 Issues Distribution

| 类别           | 数量 | 严重 | 一般 | 轻微 |
|----------------|------|------|------|------|
| 代码异味       | 23   | 4    | 11   | 8    |
| 模式违规       | 12   | 2    | 6    | 4    |
| 重复代码       | 7    | 1    | 4    | 2    |

## Top Issues

| # | 文件 | 行 | 类别 | 严重度 | 描述 |
|---|------|-----|------|--------|------|
| 1 | services/order.py | 142-289 | smell | CRITICAL | God class: 487行，12个职责 |
| 2 | utils/parser.py | 1-520 | duplication | MAJOR | 与 lib/parser.py 87% 语义重复 |
| 3 | models/user.py | 45 | pattern | MAJOR | 应使用 Builder 模式替代 telescoping constructor |

## 重构建议 Refactoring Suggestions

### 1. Extract God Class (services/order.py)
- **风险**: 中
- **影响**: 提取 OrderValidator, OrderCalculator, OrderNotifier 三个类
- **预计 Token**: 12,000

### 2. Deduplicate Parser (utils/parser.py)
- **风险**: 低
- **影响**: 提取 BaseParser 到 lib/base_parser.py
- **预计 Token**: 8,000
```

## 项目结构

```
smart-refactor/
├── smart_refactor/
│   ├── __init__.py      # 包信息
│   ├── __main__.py      # python -m 入口
│   ├── cli.py           # CLI 参数解析、工作流编排
│   ├── scanner.py       # 文件发现、Git diff、AST 解析
│   ├── analyzer.py      # 三维 AI 分析（异味/模式/重复）
│   ├── planner.py       # 重构方案生成、风险评估、DAG 排序
│   ├── executor.py      # 重构执行、备份、回滚
│   ├── validator.py     # 测试运行、行为对比、语法检查
│   ├── reporter.py      # Markdown 报告生成
│   └── storage.py       # SQLite 持久化缓存
├── tests/
│   └── test_basic.py
├── requirements.txt
└── setup.py
```

## 技术栈

- **Python 3.8+** — 运行时
- **DeepSeek API** — AI 分析与重构方案生成（OpenAI 兼容接口）
- **SQLite** — 分析结果缓存与运行历史
- **ast / tree-sitter** — 代码解析
- **openai** — API 客户端库

## License

MIT
