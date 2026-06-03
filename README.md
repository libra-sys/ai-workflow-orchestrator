# AI Workflow Orchestrator

🤖 **多智能体协作的自动化工作流编排系统**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/libra-sys/ai-workflow-orchestrator.svg?style=social)](https://github.com/libra-sys/ai-workflow-orchestrator/stargazers)

## 📖 项目简介

AI Workflow Orchestrator 是一个基于多智能体协作的自动化工作流编排系统。它通过协调多个专业 AI Agent，实现复杂任务的自动化处理，特别适用于代码修复、测试、审查等软件开发流程。

## ✨ 核心特性

- **多智能体协作**：15+ 个专业角色 Agent，分属不同职能团队
- **智能工作流编排**：根据任务特征自动选择最优执行路径
- **技能包体系**：17+ 个可复用技能模块，覆盖全链路能力
- **全流程自动化**：从问题分析到最终交付的完整自动化
- **质量内建**：每个工作流都包含测试、审查、验证环节

## 🏗️ 系统架构

```
┌─────────────────────────────────────────────────────────────┐
│                  Workflow Orchestrator                       │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   Skills    │  │   Agents    │  │  Workflows  │         │
│  │   (17+)     │  │   (15+)     │  │    (4+)     │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
└─────────────────────────────────────────────────────────────┘
```

### Agents 团队划分

| 团队 | 职责 | 成员数量 |
|------|------|----------|
| 核心修复团队 | 代码修复、Bug 修复 | 5 |
| 专业调试团队 | 问题定位、调试分析 | 4 |
| 质量保障团队 | 代码审查、测试验证 | 4 |
| 交付团队 | PR 提交、质量把关 | 2 |

## 🚀 快速开始

### 前置要求

- Python 3.8+
- Git
- AI Agent 运行环境（如 Qoder）

### 安装

```bash
# 克隆仓库
git clone https://github.com/libra-sys/ai-workflow-orchestrator.git
cd ai-workflow-orchestrator

# 安装依赖
pip install -r requirements.txt
```

### 使用示例

```python
from workflow_orchestrator import WorkflowOrchestrator

# 初始化编排器
orchestrator = WorkflowOrchestrator()

# 执行工作流
result = orchestrator.execute(
    issue_number=123,
    workflow_type="auto"  # 自动选择工作流类型
)

print(f"任务完成：{result.status}")
print(f"PR 链接：{result.pr_url}")
```

## 📋 工作流类型

### 工作流 A：纯 Python Bug 修复
适用于仅涉及 Python 代码的 Bug。

**执行流程：**
1. `issue-analyzer` - 分析 Issue，确定根因
2. `bug-fixer` - 编写 Python 修复代码
3. `test-writer` - 编写测试用例
4. `code-reviewer` - 审查代码质量
5. `regression-guard` - 运行回归测试
6. `quality-gate` - 最终质量检查
7. `pr-creator` - 提交 PR

### 工作流 B：纯 C++ Bug 修复
适用于涉及 C++ 算子、底层优化的 Bug。

### 工作流 C：Python + C++ 混合修复
适用于跨语言的复杂 Bug。

### 工作流 D：构建系统问题
适用于 CMake、依赖管理等构建相关问题。

## 🛠️ 技能包 (Skills)

### 核心技能（原创）

| 技能名称 | 功能描述 | 文件位置 |
|----------|----------|----------|
| `workflow-orchestrator` | 工作流编排专家 | [agents/workflow-orchestrator.md](agents/workflow-orchestrator.md) |
| `bug-fixer` | Python Bug 修复专家 | [agents/bug-fixer.md](agents/bug-fixer.md) |
| `issue-analyzer` | Issue 深度分析专家 | [agents/issue-analyzer.md](agents/issue-analyzer.md) |
| `cpp-fixer` | C++ 代码修复专家 | [agents/cpp-fixer.md](agents/cpp-fixer.md) |
| `cpp-debugger` | C++ 调试专家 | [agents/cpp-debugger.md](agents/cpp-debugger.md) |
| `cpp-reviewer` | C++ 代码审查专家 | [agents/cpp-reviewer.md](agents/cpp-reviewer.md) |
| `build-system-expert` | 构建系统专家 | [agents/build-system-expert.md](agents/build-system-expert.md) |
| `code-reviewer` | 代码审查专家 | [agents/code-reviewer.md](agents/code-reviewer.md) |
| `code-quality-reviewer` | 代码质量审查专家 | [agents/code-quality-reviewer.md](agents/code-quality-reviewer.md) |
| `codebase-navigator` | 代码库导航专家 | [agents/codebase-navigator.md](agents/codebase-navigator.md) |
| `debugger` | 调试专家 | [agents/debugger.md](agents/debugger.md) |
| `multi-round-reviewer` | 多轮审查专家 | [agents/multi-round-reviewer.md](agents/multi-round-reviewer.md) |
| `performance-reviewer` | 性能审查专家 | [agents/performance-reviewer.md](agents/performance-reviewer.md) |
| `pr-creator` | PR 创建专家 | [agents/pr-creator.md](agents/pr-creator.md) |
| `quality-gate` | 质量关卡专家 | [agents/quality-gate.md](agents/quality-gate.md) |
| `quality-pipeline` | 质量流水线专家 | [agents/quality-pipeline.md](agents/quality-pipeline.md) |
| `regression-guard` | 回归测试守护专家 | [agents/regression-guard.md](agents/regression-guard.md) |
| `security-reviewer` | 安全审查专家 | [agents/security-reviewer.md](agents/security-reviewer.md) |
| `test-writer` | 测试用例编写专家 | [agents/test-writer.md](agents/test-writer.md) |
| `upstream-tracker` | 上游变更追踪专家 | [agents/upstream-tracker.md](agents/upstream-tracker.md) |

### 通用技能（参考开源社区最佳实践）

| 技能名称 | 功能描述 | 文件位置 | 参考来源 |
|----------|----------|----------|----------|
| `graphs` | 图算法实现（DFS, BFS, Dijkstra, Union-Find） | [skills/graphs/](skills/graphs/) | 经典算法实现，参考计算机科学教育资料 |
| `cmake` | CMake 构建系统最佳实践 | [skills/cmake/](skills/cmake/) | 参考 CMake 官方文档和社区最佳实践 |
| `python-testing-patterns` | Python 测试策略和模式 | [skills/python-testing-patterns/](skills/python-testing-patterns/) | 参考 pytest 官方文档和 Python 测试社区 |
| `responsive-design` | 响应式设计实现 | [skills/responsive-design/](skills/responsive-design/) | 参考现代 CSS 和前端社区最佳实践 |
| `receiving-code-review` | 代码审查反馈处理 | [skills/receiving-code-review/](skills/receiving-code-review/) | 参考软件工程社区代码审查最佳实践 |
| `drafter` | 技术图表生成 | [skills/drafter/](skills/drafter/) | 参考技术文档可视化最佳实践 |
| `kb-retriever` | 知识库检索 | [skills/kb-retriever/](skills/kb-retriever/) | 参考 RAG 和信息检索社区实践 |

## 📋 规则文件 (Rules)

每个 Agent 都有对应的规则文件，存放在 `rules/` 目录下，定义了 Agent 的工作流程、质量标准和约束条件。

### 核心层规则

| 规则文件 | 对应 Agent | 功能描述 |
|----------|------------|----------|
| `workflow-orchestrator.md` | workflow-orchestrator | 工作流编排专家 |
| `bug-fixer.md` | bug-fixer | Python Bug 修复专家 |
| `issue-analyzer.md` | issue-analyzer | Issue 深度分析专家 |
| `cpp-fixer.md` | cpp-fixer | C++ 代码修复专家 |

### 调试层规则

| 规则文件 | 对应 Agent | 功能描述 |
|----------|------------|----------|
| `cpp-debugger.md` | cpp-debugger | C++ 调试专家 |
| `debugger.md` | debugger | 通用调试专家 |

### 质量保障层规则

| 规则文件 | 对应 Agent | 功能描述 |
|----------|------------|----------|
| `code-reviewer.md` | code-reviewer | Python 代码审查专家 |
| `cpp-reviewer.md` | cpp-reviewer | C++ 代码审查专家 |
| `code-quality-reviewer.md` | code-quality-reviewer | 代码质量审查专家 |
| `security-reviewer.md` | security-reviewer | 安全审查专家 |
| `performance-reviewer.md` | performance-reviewer | 性能审查专家 |
| `regression-guard.md` | regression-guard | 回归测试守护专家 |
| `test-writer.md` | test-writer | 测试用例编写专家 |
| `multi-round-reviewer.md` | multi-round-reviewer | 多轮审查协调专家 |

### 交付层规则

| 规则文件 | 对应 Agent | 功能描述 |
|----------|------------|----------|
| `pr-creator.md` | pr-creator | PR 创建专家 |
| `quality-gate.md` | quality-gate | 质量关卡专家 |
| `quality-pipeline.md` | quality-pipeline | 质量流水线专家 |
| `upstream-tracker.md` | upstream-tracker | 上游变更追踪专家 |

### 辅助层规则

| 规则文件 | 对应 Agent | 功能描述 |
|----------|------------|----------|
| `codebase-navigator.md` | codebase-navigator | 代码库导航专家 |
| `build-system-expert.md` | build-system-expert | 构建系统专家 |

## 📚 文档

- [完整说明文档](docs/workflow-orchestrator-说明文档.docx)
- [API 文档](docs/api.md)
- [贡献指南](CONTRIBUTING.md)

## 🤝 贡献

欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

### 项目灵感
- [vllm-ascend](https://github.com/vllm-project/vllm-ascend) - 项目灵感来源，提供昇腾 NPU 适配的 vLLM 推理框架

### 开源社区参考

本项目的通用技能模块参考了以下开源社区的最佳实践：

#### 算法与数据结构
- **Graph Algorithms** - 经典图算法实现参考了计算机科学教育资料和开源算法库
  - [The Algorithms - Python](https://github.com/TheAlgorithms/Python)
  - [CLRS 算法导论](https://mitpress.mit.edu/9780262033848/introduction-to-algorithms/) 经典算法思想
  - Python 标准库和开源社区的算法实现

#### 构建系统
- **CMake** - 参考 CMake 官方文档和社区最佳实践
  - [CMake 官方文档](https://cmake.org/cmake/help/latest/)
  - [Modern CMake](https://cliutils.gitlab.io/modern-cmake/)
  - [CMake Best Practices](https://crascit.com/professional-cmake/)

#### 测试框架
- **Python Testing Patterns** - 参考 Python 测试社区最佳实践
  - [pytest 官方文档](https://docs.pytest.org/)
  - [Python Testing with pytest](https://pragprog.com/titles/bopytest2/python-testing-with-pytest-second-edition/)
  - [Test-Driven Development](https://www.obeythetestinggoat.com/pages/book.html)

#### 前端开发
- **Responsive Design** - 参考现代 CSS 和前端社区最佳实践
  - [MDN Web Docs](https://developer.mozilla.org/)
  - [CSS-Tricks](https://css-tricks.com/)
  - [Smashing Magazine](https://www.smashingmagazine.com/)

#### 软件工程
- **Code Review** - 参考软件工程社区代码审查最佳实践
  - [Google Engineering Practices](https://google.github.io/eng-practices/)
  - [Code Review Best Practices](https://smartbear.com/learn/code-review/best-practices-for-peer-code-review/)
  - [The Art of Readable Code](https://www.oreilly.com/library/view/the-art-of/9781449318482/)

#### 数据可视化
- **Technical Diagrams** - 参考技术文档可视化最佳实践
  - [Mermaid](https://mermaid-js.github.io/mermaid/#/) 图表语法
  - [PlantUML](https://plantuml.com/) UML 图表
  - [Diagrams as Code](https://diagrams.mingrammer.com/) 图表即代码

#### 信息检索
- **Knowledge Retrieval** - 参考 RAG 和信息检索社区实践
  - [LangChain](https://github.com/langchain-ai/langchain) RAG 框架
  - [LlamaIndex](https://github.com/run-llama/llama_index) 数据框架
  - [Haystack](https://github.com/deepset-ai/haystack) NLP 框架

### 特别感谢

- [vllm-ascend](https://github.com/vllm-project/vllm-ascend) 项目团队 - 提供昇腾 NPU 适配的 vLLM 推理框架
- [Qoder](https://github.com/Qoder-AI/Qoder) 团队 - AI Agent 开发框架
- 所有贡献者和使用者

## 📧 联系方式

- GitHub: [@libra-sys](https://github.com/libra-sys)
- 项目链接: [https://github.com/libra-sys/ai-workflow-orchestrator](https://github.com/libra-sys/ai-workflow-orchestrator)

---

⭐ 如果这个项目对你有帮助，请给它一个 Star！
