# AI Workflow Orchestrator - Agent 技能配置

本文档定义了每个 Agent 的技能搭配和规则配置，采用 6A 工作流规范。

## 6A 工作流概述

**6A 工作流**：Align（对齐）→ Architect（架构）→ Atomize（原子化）→ Approve（审批）→ Automate（自动化）→ Assess（评估）

---

## Agent 技能配置总览

### 核心编排层

| Agent | 主要技能 | 辅助技能 | 规则文件 | 职责 |
|-------|----------|----------|----------|------|
| workflow-orchestrator | - | - | rules/workflow-orchestrator.md | 工作流编排、任务分配 |
| issue-analyzer | kb-retriever | - | rules/issue-analyzer.md | Issue 分析、根因定位 |

### 核心修复层

| Agent | 主要技能 | 辅助技能 | 规则文件 | 职责 |
|-------|----------|----------|----------|------|
| bug-fixer | python-testing-patterns | receiving-code-review | rules/bug-fixer.md | Python Bug 修复 |
| cpp-fixer | cmake | - | rules/cpp-fixer.md | C++ 代码修复 |
| build-system-expert | cmake | - | rules/build-system-expert.md | 构建系统管理 |

### 调试层

| Agent | 主要技能 | 辅助技能 | 规则文件 | 职责 |
|-------|----------|----------|----------|------|
| cpp-debugger | - | - | rules/cpp-debugger.md | C++ 调试 |
| debugger | - | - | rules/debugger.md | 通用调试 |

### 质量保障层

| Agent | 主要技能 | 辅助技能 | 规则文件 | 职责 |
|-------|----------|----------|----------|------|
| code-reviewer | receiving-code-review | - | rules/code-reviewer.md | Python 代码审查 |
| cpp-reviewer | receiving-code-review | cmake | rules/cpp-reviewer.md | C++ 代码审查 |
| code-quality-reviewer | receiving-code-review | - | rules/code-quality-reviewer.md | 代码质量审查 |
| security-reviewer | - | - | rules/security-reviewer.md | 安全审查 |
| performance-reviewer | - | - | rules/performance-reviewer.md | 性能审查 |
| regression-guard | python-testing-patterns | - | rules/regression-guard.md | 回归测试 |
| test-writer | python-testing-patterns | - | rules/test-writer.md | 测试用例编写 |

### 交付层

| Agent | 主要技能 | 辅助技能 | 规则文件 | 职责 |
|-------|----------|----------|----------|------|
| pr-creator | - | - | rules/pr-creator.md | PR 创建 |
| quality-gate | - | - | rules/quality-gate.md | 质量关卡 |
| quality-pipeline | - | - | rules/quality-pipeline.md | 质量流水线 |
| upstream-tracker | - | - | rules/upstream-tracker.md | 上游变更追踪 |

### 辅助层

| Agent | 主要技能 | 辅助技能 | 规则文件 | 职责 |
|-------|----------|----------|----------|------|
| codebase-navigator | graphs | - | rules/codebase-navigator.md | 代码库导航 |
| multi-round-reviewer | receiving-code-review | - | rules/multi-round-reviewer.md | 多轮审查协调 |

---

## 技能匹配原则

### 1. 直接相关原则
Agent 的主要职责与技能核心功能直接相关。

**示例：**
- `build-system-expert` → `cmake` 技能（构建系统专家需要精通 CMake）
- `test-writer` → `python-testing-patterns` 技能（测试编写专家需要掌握测试模式）

### 2. 辅助增强原则
技能可以增强 Agent 的能力，但不是核心职责。

**示例：**
- `bug-fixer` → `receiving-code-review`（修复代码后需要处理审查反馈）
- `cpp-reviewer` → `cmake`（审查 C++ 代码需要理解构建配置）

### 3. 通用技能原则
某些通用技能可以被多个 Agent 共享。

**示例：**
- `receiving-code-review`：所有审查类 Agent 都需要
- `python-testing-patterns`：所有测试相关 Agent 都需要

---

## 技能详细说明

### graphs 技能
**功能**：图算法实现（DFS, BFS, Dijkstra, Union-Find）

**适用 Agent**：
- `codebase-navigator`：使用图算法分析代码依赖关系

**使用场景**：
- 分析函数调用图
- 追踪模块依赖链
- 识别循环依赖
- 计算代码复杂度

### cmake 技能
**功能**：CMake 构建系统最佳实践

**适用 Agent**：
- `build-system-expert`：核心技能
- `cpp-fixer`：辅助技能
- `cpp-reviewer`：辅助技能

**使用场景**：
- 编写和修改 CMakeLists.txt
- 配置构建选项
- 管理依赖关系
- 调试构建错误

### python-testing-patterns 技能
**功能**：Python 测试策略和模式

**适用 Agent**：
- `test-writer`：核心技能
- `bug-fixer`：辅助技能
- `regression-guard`：辅助技能

**使用场景**：
- 编写单元测试
- 设计测试用例
- 使用 fixtures 和 mocks
- 参数化测试

### receiving-code-review 技能
**功能**：代码审查反馈处理

**适用 Agent**：
- `code-reviewer`：核心技能
- `cpp-reviewer`：核心技能
- `code-quality-reviewer`：核心技能
- `multi-round-reviewer`：核心技能
- `bug-fixer`：辅助技能

**使用场景**：
- 处理审查反馈
- 评估建议合理性
- 推动技术讨论
- 确保代码质量

### responsive-design 技能
**功能**：响应式设计实现

**适用 Agent**：
- 当前无直接关联 Agent
- 可用于前端相关的代码审查

### kb-retriever 技能
**功能**：知识库检索

**适用 Agent**：
- `issue-analyzer`：辅助技能

**使用场景**：
- 检索历史 Issue
- 查找相关文档
- 查询已知问题解决方案

### drafter 技能
**功能**：技术图表生成

**适用 Agent**：
- 当前无直接关联 Agent
- 可用于生成架构图、流程图

---

## 6A 工作流与 Agent 映射

### 阶段 1：Align（对齐）
**主导 Agent**：`issue-analyzer`
**辅助 Agent**：`workflow-orchestrator`

**任务**：
- 分析 Issue 需求
- 定位问题根因
- 生成对齐文档

### 阶段 2：Architect（架构）
**主导 Agent**：`workflow-orchestrator`
**辅助 Agent**：`codebase-navigator`

**任务**：
- 设计修复方案
- 分析代码结构
- 生成架构文档

### 阶段 3：Atomize（原子化）
**主导 Agent**：`workflow-orchestrator`

**任务**：
- 拆分子任务
- 定义依赖关系
- 生成任务文档

### 阶段 4：Approve（审批）
**主导 Agent**：`quality-gate`
**辅助 Agent**：`security-reviewer`

**任务**：
- 审查修复方案
- 评估风险
- 确认执行计划

### 阶段 5：Automate（自动化）
**主导 Agent**：`bug-fixer` / `cpp-fixer`
**辅助 Agent**：`test-writer`, `build-system-expert`

**任务**：
- 实施代码修复
- 编写测试用例
- 验证构建

### 阶段 6：Assess（评估）
**主导 Agent**：`quality-gate`
**辅助 Agent**：`regression-guard`, `performance-reviewer`

**任务**：
- 运行回归测试
- 评估代码质量
- 生成评估报告

---

## 规则文件说明

每个 Agent 都有对应的规则文件，存放在 `rules/` 目录下。

规则文件包含：
1. **角色定义**：Agent 的身份和职责
2. **工作流程**：标准执行步骤
3. **质量标准**：输出质量要求
4. **约束条件**：限制和边界
5. **6A 工作流适配**：在 6A 各阶段的具体职责

---

## 技能依赖关系图

```mermaid
graph TD
    A[workflow-orchestrator] --> B[issue-analyzer]
    B --> C[bug-fixer]
    B --> D[cpp-fixer]
    C --> E[test-writer]
    D --> F[build-system-expert]
    E --> G[regression-guard]
    F --> G
    G --> H[code-reviewer]
    H --> I[quality-gate]
    I --> J[pr-creator]
    
    K[python-testing-patterns] --> C
    K --> E
    K --> G
    L[cmake] --> D
    L --> F
    M[receiving-code-review] --> H
    M --> C
    N[kb-retriever] --> B
    O[graphs] --> P[codebase-navigator]
```

---

## 上下文优化配置

### Skill分组管理

采用按需加载策略，避免全局加载所有Skill：

| 分组 | 包含Skill | 触发条件 |
|------|----------|----------|
| 编程开发组 | python-testing-patterns, graphs, cmake | 写测试、图算法、CMake配置 |
| 代码审查组 | receiving-code-review | 代码审查、审查反馈 |
| 文档知识组 | kb-retriever, drafter | 知识库、图表生成 |
| 部署设计组 | vercel-deploy, responsive-design | 部署、前端设计 |

**配置文件**：`skill-groups.json`

### 子智能体使用策略

为大任务创建子智能体，隔离上下文污染：

| 子智能体 | 用途 | 输出 |
|----------|------|------|
| code-analyzer | 分析代码库结构 | 摘要（200字内） |
| test-executor | 执行测试 | 通过/失败数量 |
| file-reader | 读取多个文件 | 文件摘要 |
| git-analyzer | 分析Git历史 | 变更摘要 |
| error-analyzer | 分析错误日志 | 根因分析 |

**配置文件**：`subagents.json`

### 规则文件精简

提供轻量级规则摘要，按需加载完整规则：

| Agent | 完整规则 | 精简规则 |
|-------|----------|----------|
| workflow-orchestrator | rules/workflow-orchestrator.md (176行) | rules-compact/workflow-orchestrator.md (32行) |
| bug-fixer | rules/bug-fixer.md (235行) | rules-compact/bug-fixer.md (46行) |
| issue-analyzer | rules/issue-analyzer.md (234行) | rules-compact/issue-analyzer.md (54行) |

**压缩率**：平均80%以上

## 更新日志

- **v1.0.0**：初始版本，定义 Agent 技能配置和 6A 工作流映射
- **v1.1.0**：添加上下文优化配置，支持Skill分组、子智能体和规则精简
