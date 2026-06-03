# AI Workflow Orchestrator 优化计划

## 优化目标

为每个 Agent 搭配合适的技能，并添加对应的规则文件，整体采用 6A 工作流规范。

---

## 优化内容

### 1. Agent 技能配置

已完成 `AGENT_SKILL_MAPPING.md`，定义了：
- 每个 Agent 的主要技能和辅助技能
- 技能匹配原则
- 6A 工作流与 Agent 映射
- 技能依赖关系图

### 2. 规则文件创建

为每个 Agent 创建对应的规则文件，存放在 `rules/` 目录下。

#### 已完成的规则文件（4个）：
1. `rules/workflow-orchestrator.md` - 工作流编排专家
2. `rules/bug-fixer.md` - Python Bug 修复专家
3. `rules/issue-analyzer.md` - Issue 分析专家
4. `rules/cpp-fixer.md` - C++ 修复专家

#### 待创建的规则文件（16个）：

**调试层（2个）：**
5. `rules/cpp-debugger.md` - C++ 调试专家
6. `rules/debugger.md` - 通用调试专家

**质量保障层（8个）：**
7. `rules/code-reviewer.md` - Python 代码审查专家
8. `rules/cpp-reviewer.md` - C++ 代码审查专家
9. `rules/code-quality-reviewer.md` - 代码质量审查专家
10. `rules/security-reviewer.md` - 安全审查专家
11. `rules/performance-reviewer.md` - 性能审查专家
12. `rules/regression-guard.md` - 回归测试守护专家
13. `rules/test-writer.md` - 测试用例编写专家
14. `rules/multi-round-reviewer.md` - 多轮审查协调专家

**交付层（4个）：**
15. `rules/pr-creator.md` - PR 创建专家
16. `rules/quality-gate.md` - 质量关卡专家
17. `rules/quality-pipeline.md` - 质量流水线专家
18. `rules/upstream-tracker.md` - 上游变更追踪专家

**辅助层（2个）：**
19. `rules/codebase-navigator.md` - 代码库导航专家
20. `rules/build-system-expert.md` - 构建系统专家

---

## 规则文件结构

每个规则文件包含：

### 1. 角色定义
- 核心职责
- 6A 工作流角色
- 技能配置

### 2. 工作流程
- 标准执行步骤
- 输入/输出规范

### 3. 质量标准
- 输出要求
- 质量检查点

### 4. 约束条件
- 必须遵守
- 禁止行为

### 5. 常见模式
- 代码示例
- 最佳实践

### 6. 输出格式
- 标准模板
- 示例

### 7. 协作关系
- 下游 Agents
- 上游 Agents

### 8. 技能使用指南
- 主要技能
- 辅助技能

---

## 6A 工作流整合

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

## 执行计划

### 第一阶段：创建核心规则文件（已完成）
- workflow-orchestrator.md
- bug-fixer.md
- issue-analyzer.md
- cpp-fixer.md

### 第二阶段：创建调试层规则文件
- cpp-debugger.md
- debugger.md

### 第三阶段：创建质量保障层规则文件
- code-reviewer.md
- cpp-reviewer.md
- code-quality-reviewer.md
- security-reviewer.md
- performance-reviewer.md
- regression-guard.md
- test-writer.md
- multi-round-reviewer.md

### 第四阶段：创建交付层规则文件
- pr-creator.md
- quality-gate.md
- quality-pipeline.md
- upstream-tracker.md

### 第五阶段：创建辅助层规则文件
- codebase-navigator.md
- build-system-expert.md

### 第六阶段：更新 README 和提交
- 更新 README.md，添加规则文件说明
- 提交所有更改
- 推送到 GitHub

---

## 质量保证

### 规则文件质量检查
- [ ] 角色定义清晰
- [ ] 工作流程完整
- [ ] 质量标准明确
- [ ] 约束条件具体
- [ ] 输出格式规范
- [ ] 协作关系清晰
- [ ] 技能使用指南完整

### 整体质量检查
- [ ] 所有 Agent 都有对应规则文件
- [ ] 技能配置合理
- [ ] 6A 工作流映射正确
- [ ] 文档完整性

---

## 预期成果

1. **完整的 Agent 规则体系**：20 个 Agent 都有对应的规则文件
2. **合理的技能配置**：每个 Agent 都搭配了合适的技能
3. **6A 工作流整合**：所有 Agent 都遵循 6A 工作流规范
4. **完善的文档**：详细的配置说明和使用指南

---

## 时间估算

- 第一阶段：30 分钟（已完成）
- 第二阶段：20 分钟
- 第三阶段：60 分钟
- 第四阶段：40 分钟
- 第五阶段：20 分钟
- 第六阶段：20 分钟

**总计**：约 3 小时
