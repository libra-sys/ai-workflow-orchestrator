---
name: subagent-evaluator
description: 子智能体评估专家：基于学术论文和基准测试，全面评估子智能体的性能、可靠性、协作能力和任务完成质量。适用于评估代码分析、测试执行、文件读取、Git分析、错误分析等子智能体。
version: 1.0.0
---

# 子智能体评估专家 (Subagent Evaluator)

基于学术论文和基准测试，全面评估子智能体的性能、可靠性、协作能力和任务完成质量。

## 适用场景

- 评估子智能体的任务完成能力
- 测试子智能体的上下文隔离效果
- 验证子智能体的返回摘要质量
- 分析子智能体的协作效率
- 诊断子智能体的性能瓶颈

## 评估方法论

### 1. 多维度评估框架（参考 AgentBench）

借鉴 AgentBench 的多维度基准测试思路，从以下维度评估子智能体：

| 维度 | 评估内容 | 指标 |
|------|----------|------|
| **任务完成** | 子智能体是否正确完成任务 | 成功率、准确率 |
| **推理能力** | 子智能体的推理链质量 | 推理步骤正确率 |
| **工具使用** | 子智能体使用工具的能力 | 工具调用成功率 |
| **指令遵循** | 子智能体是否遵循指令 | 指令遵循率 |
| **上下文隔离** | 上下文是否有效隔离 | 上下文污染度 |

### 2. 细粒度评估（参考 AgentBoard）

借鉴 AgentBoard 的细粒度评估方法，分析子智能体的逐步推理过程：

```python
# 评估推理链质量
def evaluate_reasoning_chain(subagent_output, reference_path):
    """
    评估子智能体的推理链质量

    Args:
        subagent_output: 子智能体输出
        reference_path: 参考路径

    Returns:
        reasoning_score: 推理质量分数 (0-1)
    """
    # 1. 提取推理步骤
    steps = extract_reasoning_steps(subagent_output)

    # 2. 与参考路径对比
    similarity = calculate_path_similarity(steps, reference_path)

    # 3. 评估步骤完整性
    completeness = assess_step_completeness(steps)

    # 4. 计算综合分数
    reasoning_score = (similarity * 0.6 + completeness * 0.4)

    return reasoning_score
```

### 3. 智能体评估智能体（参考 Agent-as-a-Judge）

借鉴 Agent-as-a-Judge 策略，使用更强的评估智能体来评估子智能体：

```python
# 使用评估智能体
class AgentJudge:
    def __init__(self, judge_model="gpt-4"):
        self.judge_model = judge_model

    def evaluate_subagent(self, subagent_output, task_description):
        """
        使用评估智能体评估子智能体输出

        Args:
            subagent_output: 子智能体输出
            task_description: 任务描述

        Returns:
            evaluation: 评估结果
        """
        prompt = f"""
        请评估以下子智能体的输出质量：

        任务描述：{task_description}
        子智能体输出：{subagent_output}

        评估维度：
        1. 任务完成度 (0-10)
        2. 输出质量 (0-10)
        3. 推理正确性 (0-10)
        4. 上下文隔离效果 (0-10)

        请返回JSON格式的评估结果。
        """

        evaluation = call_llm(self.judge_model, prompt)
        return evaluation
```

### 4. 混合评估框架（参考 Hybrid Evaluation Framework）

结合确定性检查和基于评分的LLM评估：

```python
# 混合评估
def hybrid_evaluation(subagent_output, task_type):
    """
    混合评估：确定性检查 + LLM评分

    Args:
        subagent_output: 子智能体输出
        task_type: 任务类型

    Returns:
        evaluation: 综合评估结果
    """
    # 1. 确定性检查
    deterministic_checks = {
        "status_field": check_status_field(subagent_output),
        "data_field": check_data_field(subagent_output),
        "error_field": check_error_field(subagent_output),
        "metadata_field": check_metadata_field(subagent_output)
    }

    # 2. LLM评分
    llm_scores = {
        "quality": llm_evaluate_quality(subagent_output),
        "completeness": llm_evaluate_completeness(subagent_output),
        "relevance": llm_evaluate_relevance(subagent_output)
    }

    # 3. 综合评估
    evaluation = {
        "deterministic": deterministic_checks,
        "llm_scores": llm_scores,
        "overall_score": calculate_overall_score(deterministic_checks, llm_scores)
    }

    return evaluation
```

## 评估指标体系

### 1. 核心指标（参考 Agent Quality Inspect）

| 指标 | 定义 | 计算方法 |
|------|------|----------|
| **成功率 (pass@k)** | 子智能体完成任务的成功率 | 成功次数 / 总任务数 |
| **准确率 (Accuracy)** | 子智能体输出的准确程度 | 正确输出 / 总输出 |
| **AUC** | 子智能体区分正负样本的能力 | ROC曲线下面积 |
| **PPT** | 每个任务的处理时间 | 总时间 / 任务数 |

### 2. 上下文隔离指标

```python
# 上下文隔离评估
def evaluate_context_isolation(subagent_input, subagent_output, parent_context):
    """
    评估子智能体的上下文隔离效果

    Args:
        subagent_input: 子智能体输入
        subagent_output: 子智能体输出
        parent_context: 父智能体上下文

    Returns:
        isolation_score: 隔离分数 (0-1)
    """
    # 1. 检查输出是否包含父上下文信息
    context_leakage = detect_context_leakage(subagent_output, parent_context)

    # 2. 检查输出是否只包含摘要
    summary_only = check_summary_only(subagent_output)

    # 3. 计算隔离分数
    isolation_score = 1.0 - (context_leakage * 0.7 + (1 - summary_only) * 0.3)

    return isolation_score
```

### 3. 协作质量指标（参考 GEMMAS）

借鉴 GEMMAS 的图协作评估框架：

```python
# 协作质量评估
def evaluate_collaboration_quality(subagent_workflow):
    """
    评估子智能体的协作质量

    Args:
        subagent_workflow: 子智能体工作流

    Returns:
        collaboration_score: 协作质量分数
    """
    # 1. 信息多样性
    information_diversity = calculate_information_diversity(subagent_workflow)

    # 2. 不必要路径比
    unnecessary_path_ratio = calculate_unnecessary_path_ratio(subagent_workflow)

    # 3. 协作效率
    collaboration_efficiency = calculate_collaboration_efficiency(subagent_workflow)

    # 4. 综合分数
    collaboration_score = (
        information_diversity * 0.4 +
        (1 - unnecessary_path_ratio) * 0.3 +
        collaboration_efficiency * 0.3
    )

    return collaboration_score
```

### 4. 归因分析指标（参考 FUSE）

借鉴 FUSE 的归因分析思路：

```python
# 归因分析
def attribution_analysis(subagent_performance):
    """
    子智能体性能归因分析

    Args:
        subagent_performance: 子智能体性能数据

    Returns:
        attribution: 归因分析结果
    """
    attribution = {
        "intent_alignment": assess_intent_alignment(subagent_performance),
        "recall_health": assess_recall_health(subagent_performance),
        "tool_usage": assess_tool_usage(subagent_performance),
        "reasoning_quality": assess_reasoning_quality(subagent_performance)
    }

    # 识别瓶颈
    bottleneck = identify_bottleneck(attribution)

    return {
        "attribution": attribution,
        "bottleneck": bottleneck,
        "recommendations": generate_recommendations(attribution)
    }
```

## 评估场景设计

### 1. 代码分析子智能体评估

```python
# 代码分析评估场景
code_analysis_scenarios = [
    {
        "name": "项目结构分析",
        "description": "分析项目结构和依赖关系",
        "input": {
            "files": ["src/", "package.json", "requirements.txt"],
            "query": "分析项目的技术栈和依赖关系"
        },
        "expected_output": {
            "summary": "项目技术栈摘要",
            "key_files": ["关键文件列表"],
            "dependencies": ["依赖关系说明"]
        },
        "evaluation_criteria": {
            "completeness": "是否包含所有关键信息",
            "accuracy": "技术栈识别是否正确",
            "conciseness": "摘要是否简洁"
        }
    },
    {
        "name": "调用链分析",
        "description": "分析函数调用链",
        "input": {
            "files": ["src/main.py", "src/utils.py"],
            "query": "分析main函数的调用链"
        },
        "expected_output": {
            "call_chain": ["调用链路径"],
            "key_functions": ["关键函数列表"],
            "dependencies": ["依赖关系"]
        },
        "evaluation_criteria": {
            "completeness": "是否包含完整调用链",
            "accuracy": "调用关系是否正确",
            "depth": "分析深度是否足够"
        }
    }
]
```

### 2. 测试执行子智能体评估

```python
# 测试执行评估场景
test_execution_scenarios = [
    {
        "name": "单元测试执行",
        "description": "执行单元测试并返回结果",
        "input": {
            "test_path": "tests/",
            "test_type": "单元测试",
            "options": "-v --tb=short"
        },
        "expected_output": {
            "passed": "通过数量",
            "failed": "失败数量",
            "errors": "错误数量",
            "failure_summary": ["失败测试摘要"]
        },
        "evaluation_criteria": {
            "accuracy": "测试结果是否正确",
            "completeness": "是否包含所有结果",
            "clarity": "失败摘要是否清晰"
        }
    }
]
```

### 3. 错误分析子智能体评估

```python
# 错误分析评估场景
error_analysis_scenarios = [
    {
        "name": "Python异常分析",
        "description": "分析Python异常和堆栈追踪",
        "input": {
            "error_log": "Traceback...",
            "context": "相关代码上下文"
        },
        "expected_output": {
            "error_type": "异常类型",
            "root_cause": "根因分析",
            "affected_files": ["受影响文件"],
            "suggested_fix": "建议修复方案"
        },
        "evaluation_criteria": {
            "accuracy": "根因分析是否正确",
            "completeness": "是否包含所有关键信息",
            "actionability": "修复建议是否可执行"
        }
    }
]
```

## 评估流程

### 1. 准备阶段

```python
# 评估准备
def prepare_evaluation(subagent_type):
    """
    准备评估环境

    Args:
        subagent_type: 子智能体类型

    Returns:
        evaluation_config: 评估配置
    """
    # 1. 加载评估场景
    scenarios = load_scenarios(subagent_type)

    # 2. 准备测试数据
    test_data = prepare_test_data(scenarios)

    # 3. 初始化评估指标
    metrics = initialize_metrics()

    return {
        "scenarios": scenarios,
        "test_data": test_data,
        "metrics": metrics
    }
```

### 2. 执行阶段

```python
# 评估执行
def execute_evaluation(subagent, evaluation_config):
    """
    执行评估

    Args:
        subagent: 子智能体
        evaluation_config: 评估配置

    Returns:
        results: 评估结果
    """
    results = []

    for scenario in evaluation_config["scenarios"]:
        # 1. 执行子智能体
        output = subagent.run(scenario["input"])

        # 2. 评估输出
        evaluation = evaluate_output(output, scenario["expected_output"])

        # 3. 记录结果
        results.append({
            "scenario": scenario["name"],
            "output": output,
            "evaluation": evaluation
        })

    return results
```

### 3. 分析阶段

```python
# 结果分析
def analyze_results(results):
    """
    分析评估结果

    Args:
        results: 评估结果

    Returns:
        analysis: 分析报告
    """
    # 1. 计算总体指标
    overall_metrics = calculate_overall_metrics(results)

    # 2. 识别强项和弱项
    strengths_weaknesses = identify_strengths_weaknesses(results)

    # 3. 生成改进建议
    recommendations = generate_recommendations(results)

    # 4. 归因分析
    attribution = attribution_analysis(results)

    return {
        "overall_metrics": overall_metrics,
        "strengths_weaknesses": strengths_weaknesses,
        "recommendations": recommendations,
        "attribution": attribution
    }
```

## 输出格式

### 评估报告模板

```markdown
# 子智能体评估报告

## 评估概述
- **子智能体类型**: [类型]
- **评估时间**: [时间]
- **评估场景数**: [数量]

## 核心指标
| 指标 | 分值 | 说明 |
|------|------|------|
| 成功率 | [分数] | [说明] |
| 准确率 | [分数] | [说明] |
| 上下文隔离 | [分数] | [说明] |
| 协作质量 | [分数] | [说明] |

## 详细评估
### 场景1: [场景名称]
- **输入**: [输入]
- **输出**: [输出]
- **评估**: [评估结果]
- **分数**: [分数]

### 场景2: [场景名称]
...

## 强项与弱项
### 强项
- [强项1]
- [强项2]

### 弱项
- [弱项1]
- [弱项2]

## 改进建议
1. [建议1]
2. [建议2]

## 归因分析
- **意图对齐**: [分数]
- **召回健康度**: [分数]
- **工具使用**: [分数]
- **推理质量**: [分数]

## 结论
[总体评价]
```

## 参考论文

### 通用评估框架
1. **AgentBench**: 多维度基准测试，评估LLM在真实场景下的推理决策能力
2. **AgentBoard**: 细粒度评估框架，模型化智能体从初始状态到最终成功的逐步推理过程
3. **Agent-as-a-Judge**: 用另一个（更强的）智能体来评估目标智能体的表现
4. **GAIA**: 通用AI助理基准，考验多步推理与工具使用

### 代码任务评估
5. **SWE-bench**: 软件工程基准，要求智能体修复真实GitHub issues

### 中文环境评估
6. **CToolEval**: 中文环境与API调用基准

### 子智能体专项评估
7. **Harness-1**: 一个20B参数的检索子智能体，用强化学习训练
8. **OmniBAR**: 一个开源的、多目标评估框架，评估决策质量、适应性和冲突处理能力
9. **Agent Quality Inspect**: 一个评估工具包，报告AUC、PPT、pass@k等指标
10. **FUSE**: 一个监测子智能体信号的归因层，检查意图对齐、召回健康度等
11. **Hybrid Evaluation Framework**: 一个混合了确定性检查和基于评分的LLM评估的框架
12. **GEMMAS**: 基于图的评估框架，通过信息多样性和不必要路径比等过程级指标分析协作质量

## 使用示例

### 评估代码分析子智能体

```python
from subagent_evaluator import SubagentEvaluator

# 初始化评估器
evaluator = SubagentEvaluator(subagent_type="code-analyzer")

# 加载评估场景
evaluator.load_scenarios("code_analysis")

# 执行评估
results = evaluator.evaluate(my_code_analyzer)

# 生成报告
report = evaluator.generate_report(results)
print(report)
```

### 评估测试执行子智能体

```python
from subagent_evaluator import SubagentEvaluator

# 初始化评估器
evaluator = SubagentEvaluator(subagent_type="test-executor")

# 加载评估场景
evaluator.load_scenarios("test_execution")

# 执行评估
results = evaluator.evaluate(my_test_executor)

# 生成报告
report = evaluator.generate_report(results)
print(report)
```

## 最佳实践

1. **定期评估**: 定期对子智能体进行评估，确保性能稳定
2. **多维度评估**: 从多个维度评估子智能体，全面了解其能力
3. **对比评估**: 将子智能体与基线进行对比，量化改进效果
4. **持续改进**: 根据评估结果持续改进子智能体
5. **文档记录**: 记录评估过程和结果，便于追踪和复现

## 注意事项

1. **评估环境**: 确保评估环境与生产环境一致
2. **测试数据**: 使用真实、多样化的测试数据
3. **评估指标**: 选择合适的评估指标，避免过度优化
4. **结果解释**: 正确解释评估结果，避免误判
5. **持续监控**: 建立持续监控机制，及时发现问题