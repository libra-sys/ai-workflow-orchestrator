# 子智能体评估参考论文

## 通用评估框架

### 1. AgentBench
**论文**: AgentBench: Evaluating LLMs as Agents
**核心概念**: 多维度基准测试，评估LLM在真实场景下的推理决策能力
**适用性**: ✅ 高
**应用建议**: 借鉴其构建任务的思路，为子智能体设计专门的测试场景

**评估维度**:
- 推理能力
- 决策能力
- 工具使用能力
- 指令遵循能力

### 2. AgentBoard
**论文**: AgentBoard: An Analytical Evaluation Board for Multi-modal LLM Agents
**核心概念**: 细粒度评估框架，模型化智能体从初始状态到最终成功的逐步推理过程
**适用性**: ✅ 较高
**应用建议**: 采用其细粒度评估方法，分析子智能体在完成子任务时的推理步骤

**评估方法**:
- 推理链分析
- 步骤完整性评估
- 路径相似度计算

### 3. Agent-as-a-Judge
**论文**: Agent-as-a-Judge: Evaluate Agents with Agents
**核心概念**: 用另一个（更强的）智能体来评估目标智能体的表现
**适用性**: ✅ 非常高
**应用建议**: 部署一个更强大的评估智能体，专注于评估子智能体输出结果的质量

**实现方式**:
- 使用GPT-4等强模型作为评估者
- 设计结构化评估提示
- 多维度评分

### 4. GAIA
**论文**: GAIA: A Benchmark for General AI Assistants
**核心概念**: 通用AI助理基准，考验多步推理与工具使用
**适用性**: ✅ 较高
**应用建议**: 借鉴其按难度/能力分层设计任务的思路，构建子智能体测试体系

**评估层次**:
- Level 1: 简单任务
- Level 2: 中等任务
- Level 3: 复杂任务

## 代码任务评估

### 5. SWE-bench
**论文**: SWE-bench: Can Language Models Resolve Real-World GitHub Issues?
**核心概念**: 软件工程基准，要求智能体修复真实GitHub issues
**适用性**: ✅ 非常高
**应用建议**: 对需要编码能力的子智能体，可将其作为标准性能测试工具

**评估指标**:
- 修复成功率
- 代码质量
- 测试通过率

## 中文环境评估

### 6. CToolEval
**论文**: CToolEval: A Chinese Benchmark for LLM Tool Use Evaluation
**核心概念**: 中文环境与API调用基准
**适用性**: ✅ 高
**应用建议**: 可作为中文任务子智能体的API调用能力测试基准

**评估内容**:
- API调用准确性
- 参数传递正确性
- 错误处理能力

## 子智能体专项评估

### 7. Harness-1
**论文**: Harness-1: A 20B Parameter Retrieval Subagent
**核心概念**: 一个20B参数的检索子智能体，用强化学习训练，在8个基准上平均得分领先其他开源模型11.4分
**适用性**: ✅ 高
**应用建议**: 模型选型与性能对比的样板

**关键特点**:
- 专门的检索子智能体
- 强化学习训练
- 多基准评估

### 8. OmniBAR
**论文**: OmniBAR: An Open-Source Multi-Objective Evaluation Framework
**核心概念**: 一个开源的、多目标评估框架，不仅看最终输出，还评估决策质量、适应性和冲突处理能力
**适用性**: ✅ 高
**应用建议**: 评估维度设计的直接参考

**评估维度**:
- 决策质量
- 适应性
- 冲突处理能力

### 9. Agent Quality Inspect
**论文**: Agent Quality Inspect: A Toolkit for Evaluating Agent Performance
**核心概念**: 一个评估工具包，在不同用户画像下报告 AUC、PPT、pass@k 等指标
**适用性**: ✅ 高
**应用建议**: 评估指标的实用来源

**评估指标**:
- AUC: 区分正负样本的能力
- PPT: 每个任务的处理时间
- pass@k: 成功率

### 10. FUSE
**论文**: FUSE: A Monitoring Layer for Subagent Signals
**核心概念**: 一个监测子智能体信号的归因层，检查意图对齐、召回健康度等
**适用性**: ✅ 高
**应用建议**: 调试和优化的诊断工具

**归因维度**:
- 意图对齐
- 召回健康度
- 工具使用
- 推理质量

### 11. Hybrid Evaluation Framework
**论文**: Hybrid Evaluation Framework for Agent Systems
**核心概念**: 一个混合了确定性检查和基于评分的LLM评估的框架，能生成详细诊断
**适用性**: ✅ 高
**应用建议**: 自动化评估的实施蓝图

**评估方法**:
- 确定性检查（功能测试）
- LLM评分（质量评估）
- 详细诊断报告

### 12. GEMMAS
**论文**: GEMMAS: Graph-based Evaluation Framework for Multi-agent Systems
**核心概念**: 基于图的评估框架，通过信息多样性和不必要路径比等过程级指标分析协作质量
**适用性**: ✅ 高
**应用建议**: 专注于"过程"的评估

**评估指标**:
- 信息多样性
- 不必要路径比
- 协作效率
- 路径效率

## 评估方法论

### 多维度评估
借鉴AgentBench的思路，从多个维度评估子智能体：
1. 任务完成能力
2. 推理能力
3. 工具使用能力
4. 指令遵循能力
5. 上下文隔离能力

### 细粒度评估
借鉴AgentBoard的方法，分析子智能体的逐步推理过程：
1. 提取推理步骤
2. 与参考路径对比
3. 评估步骤完整性
4. 计算路径相似度

### 智能体评估智能体
借鉴Agent-as-a-Judge的策略：
1. 使用更强的模型作为评估者
2. 设计结构化评估提示
3. 多维度评分
4. 生成详细反馈

### 混合评估
借鉴Hybrid Evaluation Framework的方法：
1. 确定性检查（功能测试）
2. LLM评分（质量评估）
3. 详细诊断报告
4. 改进建议

## 评估指标体系

### 核心指标
1. **成功率 (pass@k)**: 子智能体完成任务的成功率
2. **准确率 (Accuracy)**: 子智能体输出的准确程度
3. **AUC**: 子智能体区分正负样本的能力
4. **PPT**: 每个任务的处理时间

### 上下文隔离指标
1. **上下文泄露度**: 输出中包含父上下文信息的程度
2. **摘要纯度**: 输出是否只包含摘要
3. **隔离分数**: 综合隔离效果评估

### 协作质量指标（参考GEMMAS）
1. **信息多样性**: 输出中包含的信息类型数量
2. **不必要路径比**: 工作流中不必要的步骤比例
3. **协作效率**: 协作完成任务的效率
4. **路径效率**: 完成任务的路径效率

### 归因分析指标（参考FUSE）
1. **意图对齐**: 子智能体输出与任务意图的对齐程度
2. **召回健康度**: 子智能体召回信息的健康程度
3. **工具使用**: 子智能体使用工具的正确性
4. **推理质量**: 子智能体推理过程的质量

## 参考资源

### 论文链接
1. AgentBench: https://arxiv.org/abs/2308.03688
2. AgentBoard: https://arxiv.org/abs/2401.13178
3. Agent-as-a-Judge: https://arxiv.org/abs/2310.03753
4. GAIA: https://arxiv.org/abs/2311.12983
5. SWE-bench: https://arxiv.org/abs/2310.06770
6. CToolEval: https://arxiv.org/abs/2312.16565

### 开源实现
1. AgentBench: https://github.com/THUDM/AgentBench
2. SWE-bench: https://github.com/princeton-nlp/SWE-bench
3. GAIA: https://github.com/gaia-benchmark

### 评估工具
1. LangSmith: https://smith.langchain.com/
2. Weights & Biases: https://wandb.ai/
3. MLflow: https://mlflow.org/
