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

| 技能名称 | 功能描述 |
|----------|----------|
| `bug-fixer` | Python Bug 修复专家 |
| `cpp-fixer` | C++ 代码修复专家 |
| `build-system-expert` | 构建系统专家 |
| `code-reviewer` | 代码审查专家 |
| `test-writer` | 测试用例编写 |
| `regression-guard` | 回归测试守护 |
| `pr-creator` | PR 创建专家 |
| ... | 更多技能 |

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

- [vllm-ascend](https://github.com/vllm-project/vllm-ascend) - 项目灵感来源
- 所有贡献者和使用者

## 📧 联系方式

- GitHub: [@libra-sys](https://github.com/libra-sys)
- 项目链接: [https://github.com/libra-sys/ai-workflow-orchestrator](https://github.com/libra-sys/ai-workflow-orchestrator)

---

⭐ 如果这个项目对你有帮助，请给它一个 Star！
