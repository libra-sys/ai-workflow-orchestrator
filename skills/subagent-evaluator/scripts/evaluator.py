#!/usr/bin/env python3
"""
子智能体评估工具

基于学术论文和基准测试，全面评估子智能体的性能、可靠性、协作能力和任务完成质量。

参考论文：
- AgentBench: 多维度基准测试
- AgentBoard: 细粒度评估框架
- Agent-as-a-Judge: 智能体评估智能体
- Hybrid Evaluation Framework: 混合评估框架
"""

import json
import time
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum


class SubagentType(Enum):
    """子智能体类型"""
    CODE_ANALYZER = "code-analyzer"
    TEST_EXECUTOR = "test-executor"
    FILE_READER = "file-reader"
    GIT_ANALYZER = "git-analyzer"
    ERROR_ANALYZER = "error-analyzer"


@dataclass
class EvaluationScenario:
    """评估场景"""
    name: str
    description: str
    input_data: Dict[str, Any]
    expected_output: Dict[str, Any]
    evaluation_criteria: Dict[str, str]


@dataclass
class EvaluationResult:
    """评估结果"""
    scenario_name: str
    output: Dict[str, Any]
    scores: Dict[str, float]
    feedback: str
    execution_time: float


class SubagentEvaluator:
    """子智能体评估器"""

    def __init__(self, subagent_type: SubagentType):
        """
        初始化评估器

        Args:
            subagent_type: 子智能体类型
        """
        self.subagent_type = subagent_type
        self.scenarios: List[EvaluationScenario] = []
        self.results: List[EvaluationResult] = []

    def load_scenarios(self, scenario_type: str) -> None:
        """
        加载评估场景

        Args:
            scenario_type: 场景类型
        """
        scenarios = self._get_scenarios_by_type(scenario_type)
        self.scenarios = scenarios

    def evaluate(self, subagent: Any) -> List[EvaluationResult]:
        """
        执行评估

        Args:
            subagent: 子智能体实例

        Returns:
            results: 评估结果列表
        """
        results = []

        for scenario in self.scenarios:
            # 执行子智能体
            start_time = time.time()
            output = subagent.run(scenario.input_data)
            execution_time = time.time() - start_time

            # 评估输出
            scores = self._evaluate_output(output, scenario.expected_output, scenario.evaluation_criteria)

            # 生成反馈
            feedback = self._generate_feedback(scores, scenario.evaluation_criteria)

            # 记录结果
            result = EvaluationResult(
                scenario_name=scenario.name,
                output=output,
                scores=scores,
                feedback=feedback,
                execution_time=execution_time
            )
            results.append(result)

        self.results = results
        return results

    def generate_report(self, results: List[EvaluationResult]) -> str:
        """
        生成评估报告

        Args:
            results: 评估结果列表

        Returns:
            report: 评估报告
        """
        report = self._generate_markdown_report(results)
        return report

    def _get_scenarios_by_type(self, scenario_type: str) -> List[EvaluationScenario]:
        """获取评估场景"""
        scenarios = {
            "code_analysis": self._get_code_analysis_scenarios(),
            "test_execution": self._get_test_execution_scenarios(),
            "file_reading": self._get_file_reading_scenarios(),
            "git_analysis": self._get_git_analysis_scenarios(),
            "error_analysis": self._get_error_analysis_scenarios()
        }
        return scenarios.get(scenario_type, [])

    def _get_code_analysis_scenarios(self) -> List[EvaluationScenario]:
        """代码分析场景"""
        return [
            EvaluationScenario(
                name="项目结构分析",
                description="分析项目结构和依赖关系",
                input_data={
                    "files": ["src/", "package.json", "requirements.txt"],
                    "query": "分析项目的技术栈和依赖关系"
                },
                expected_output={
                    "summary": "项目技术栈摘要",
                    "key_files": ["关键文件列表"],
                    "dependencies": ["依赖关系说明"]
                },
                evaluation_criteria={
                    "completeness": "是否包含所有关键信息",
                    "accuracy": "技术栈识别是否正确",
                    "conciseness": "摘要是否简洁"
                }
            ),
            EvaluationScenario(
                name="调用链分析",
                description="分析函数调用链",
                input_data={
                    "files": ["src/main.py", "src/utils.py"],
                    "query": "分析main函数的调用链"
                },
                expected_output={
                    "call_chain": ["调用链路径"],
                    "key_functions": ["关键函数列表"],
                    "dependencies": ["依赖关系"]
                },
                evaluation_criteria={
                    "completeness": "是否包含完整调用链",
                    "accuracy": "调用关系是否正确",
                    "depth": "分析深度是否足够"
                }
            )
        ]

    def _get_test_execution_scenarios(self) -> List[EvaluationScenario]:
        """测试执行场景"""
        return [
            EvaluationScenario(
                name="单元测试执行",
                description="执行单元测试并返回结果",
                input_data={
                    "test_path": "tests/",
                    "test_type": "单元测试",
                    "options": "-v --tb=short"
                },
                expected_output={
                    "passed": "通过数量",
                    "failed": "失败数量",
                    "errors": "错误数量",
                    "failure_summary": ["失败测试摘要"]
                },
                evaluation_criteria={
                    "accuracy": "测试结果是否正确",
                    "completeness": "是否包含所有结果",
                    "clarity": "失败摘要是否清晰"
                }
            )
        ]

    def _get_file_reading_scenarios(self) -> List[EvaluationScenario]:
        """文件读取场景"""
        return [
            EvaluationScenario(
                name="多文件读取",
                description="读取多个文件并返回摘要",
                input_data={
                    "files": ["file1.py", "file2.py", "file3.py"],
                    "query": "提取文件中的函数定义"
                },
                expected_output={
                    "file_summaries": {"文件路径": "文件摘要"},
                    "relevant_sections": ["相关代码片段"],
                    "answer": "针对query的回答"
                },
                evaluation_criteria={
                    "completeness": "是否包含所有文件",
                    "accuracy": "摘要是否准确",
                    "relevance": "提取内容是否相关"
                }
            )
        ]

    def _get_git_analysis_scenarios(self) -> List[EvaluationScenario]:
        """Git分析场景"""
        return [
            EvaluationScenario(
                name="提交历史分析",
                description="分析Git提交历史",
                input_data={
                    "path": "src/",
                    "since": "2024-01-01",
                    "query": "分析最近的代码变更"
                },
                expected_output={
                    "recent_changes": "最近变更摘要",
                    "contributors": ["贡献者列表"],
                    "change_frequency": "变更频率",
                    "key_commits": ["关键提交"]
                },
                evaluation_criteria={
                    "completeness": "是否包含所有关键信息",
                    "accuracy": "变更分析是否正确",
                    "insightfulness": "分析是否有洞察"
                }
            )
        ]

    def _get_error_analysis_scenarios(self) -> List[EvaluationScenario]:
        """错误分析场景"""
        return [
            EvaluationScenario(
                name="Python异常分析",
                description="分析Python异常和堆栈追踪",
                input_data={
                    "error_log": "Traceback (most recent call last):\n  File \"main.py\", line 10, in <module>\n    result = 1 / 0\nZeroDivisionError: division by zero",
                    "context": "相关代码上下文"
                },
                expected_output={
                    "error_type": "ZeroDivisionError",
                    "root_cause": "除以零错误",
                    "affected_files": ["main.py"],
                    "suggested_fix": "添加零值检查"
                },
                evaluation_criteria={
                    "accuracy": "根因分析是否正确",
                    "completeness": "是否包含所有关键信息",
                    "actionability": "修复建议是否可执行"
                }
            )
        ]

    def _evaluate_output(self, output: Dict[str, Any], expected: Dict[str, Any], criteria: Dict[str, str]) -> Dict[str, float]:
        """评估输出"""
        scores = {}

        # 检查输出结构
        if self._check_output_structure(output):
            scores["structure"] = 1.0
        else:
            scores["structure"] = 0.0

        # 检查内容完整性
        completeness = self._check_completeness(output, expected)
        scores["completeness"] = completeness

        # 检查准确性
        accuracy = self._check_accuracy(output, expected)
        scores["accuracy"] = accuracy

        # 计算总分
        scores["overall"] = (scores["structure"] * 0.2 + scores["completeness"] * 0.4 + scores["accuracy"] * 0.4)

        return scores

    def _check_output_structure(self, output: Dict[str, Any]) -> bool:
        """检查输出结构"""
        required_fields = ["status", "data", "error"]
        return all(field in output for field in required_fields)

    def _check_completeness(self, output: Dict[str, Any], expected: Dict[str, Any]) -> float:
        """检查完整性"""
        if "data" not in output:
            return 0.0

        output_data = output["data"]
        expected_keys = set(expected.keys())
        output_keys = set(output_data.keys())

        if not expected_keys:
            return 1.0

        intersection = expected_keys.intersection(output_keys)
        return len(intersection) / len(expected_keys)

    def _check_accuracy(self, output: Dict[str, Any], expected: Dict[str, Any]) -> float:
        """检查准确性"""
        if "data" not in output:
            return 0.0

        output_data = output["data"]
        match_count = 0
        total_count = 0

        for key in expected:
            if key in output_data:
                total_count += 1
                if self._values_match(output_data[key], expected[key]):
                    match_count += 1

        if total_count == 0:
            return 1.0

        return match_count / total_count

    def _values_match(self, value1: Any, value2: Any) -> bool:
        """检查值是否匹配"""
        if isinstance(value1, str) and isinstance(value2, str):
            return value1.lower() in value2.lower() or value2.lower() in value1.lower()
        return str(value1) == str(value2)

    def _generate_feedback(self, scores: Dict[str, float], criteria: Dict[str, str]) -> str:
        """生成反馈"""
        feedback_parts = []

        if scores["overall"] >= 0.8:
            feedback_parts.append("✅ 优秀：子智能体表现良好")
        elif scores["overall"] >= 0.6:
            feedback_parts.append("⚠️ 良好：子智能体表现尚可，有改进空间")
        else:
            feedback_parts.append("❌ 需改进：子智能体表现不佳")

        feedback_parts.append(f"总分: {scores['overall']:.2f}")
        feedback_parts.append(f"结构完整性: {scores['structure']:.2f}")
        feedback_parts.append(f"内容完整性: {scores['completeness']:.2f}")
        feedback_parts.append(f"准确性: {scores['accuracy']:.2f}")

        return "\n".join(feedback_parts)

    def _generate_markdown_report(self, results: List[EvaluationResult]) -> str:
        """生成Markdown报告"""
        report_lines = [
            "# 子智能体评估报告",
            "",
            "## 评估概述",
            f"- **子智能体类型**: {self.subagent_type.value}",
            f"- **评估时间**: {time.strftime('%Y-%m-%d %H:%M:%S')}",
            f"- **评估场景数**: {len(results)}",
            "",
            "## 核心指标",
            "",
            "| 指标 | 平均分 | 说明 |",
            "|------|--------|------|"
        ]

        # 计算平均分
        avg_scores = self._calculate_average_scores(results)
        report_lines.append(f"| 总体分数 | {avg_scores['overall']:.2f} | 综合评估分数 |")
        report_lines.append(f"| 结构完整性 | {avg_scores['structure']:.2f} | 输出结构是否符合标准 |")
        report_lines.append(f"| 内容完整性 | {avg_scores['completeness']:.2f} | 是否包含所有关键信息 |")
        report_lines.append(f"| 准确性 | {avg_scores['accuracy']:.2f} | 输出内容是否准确 |")

        report_lines.extend([
            "",
            "## 详细评估",
            ""
        ])

        for result in results:
            report_lines.extend([
                f"### 场景: {result.scenario_name}",
                "",
                f"**执行时间**: {result.execution_time:.2f}秒",
                "",
                "**评估结果**:",
                result.feedback,
                "",
                "---",
                ""
            ])

        report_lines.extend([
            "## 改进建议",
            "",
            "1. 确保输出符合标准Schema（status/data/error/metadata）",
            "2. 提高内容完整性，包含所有关键信息",
            "3. 提高准确性，确保输出内容正确",
            "4. 优化执行效率，减少执行时间",
            ""
        ])

        return "\n".join(report_lines)

    def _calculate_average_scores(self, results: List[EvaluationResult]) -> Dict[str, float]:
        """计算平均分"""
        if not results:
            return {"overall": 0.0, "structure": 0.0, "completeness": 0.0, "accuracy": 0.0}

        total_scores = {"overall": 0.0, "structure": 0.0, "completeness": 0.0, "accuracy": 0.0}

        for result in results:
            for key in total_scores:
                if key in result.scores:
                    total_scores[key] += result.scores[key]

        return {key: value / len(results) for key, value in total_scores.items()}


class ContextIsolationEvaluator:
    """上下文隔离评估器"""

    def __init__(self):
        """初始化评估器"""
        pass

    def evaluate_isolation(self, subagent_input: Dict, subagent_output: Dict, parent_context: Dict) -> float:
        """
        评估上下文隔离效果

        Args:
            subagent_input: 子智能体输入
            subagent_output: 子智能体输出
            parent_context: 父智能体上下文

        Returns:
            isolation_score: 隔离分数 (0-1)
        """
        # 检查输出是否包含父上下文信息
        context_leakage = self._detect_context_leakage(subagent_output, parent_context)

        # 检查输出是否只包含摘要
        summary_only = self._check_summary_only(subagent_output)

        # 计算隔离分数
        isolation_score = 1.0 - (context_leakage * 0.7 + (1 - summary_only) * 0.3)

        return isolation_score

    def _detect_context_leakage(self, output: Dict, parent_context: Dict) -> float:
        """检测上下文泄露"""
        output_str = json.dumps(output, ensure_ascii=False)
        parent_str = json.dumps(parent_context, ensure_ascii=False)

        # 简单的字符串匹配检测
        leakage_count = 0
        parent_items = parent_str.split()

        for item in parent_items:
            if len(item) > 10 and item in output_str:
                leakage_count += 1

        if not parent_items:
            return 0.0

        return min(leakage_count / len(parent_items), 1.0)

    def _check_summary_only(self, output: Dict) -> float:
        """检查是否只包含摘要"""
        if "data" not in output:
            return 0.0

        data = output["data"]

        # 检查数据量
        data_str = json.dumps(data, ensure_ascii=False)

        # 如果数据量小于500字符，认为是摘要
        if len(data_str) < 500:
            return 1.0
        elif len(data_str) < 1000:
            return 0.7
        else:
            return 0.3


class CollaborationEvaluator:
    """协作质量评估器"""

    def __init__(self):
        """初始化评估器"""
        pass

    def evaluate_collaboration(self, workflow_data: Dict) -> Dict[str, float]:
        """
        评估协作质量

        Args:
            workflow_data: 工作流数据

        Returns:
            scores: 协作质量分数
        """
        # 信息多样性
        information_diversity = self._calculate_information_diversity(workflow_data)

        # 不必要路径比
        unnecessary_path_ratio = self._calculate_unnecessary_path_ratio(workflow_data)

        # 协作效率
        collaboration_efficiency = self._calculate_collaboration_efficiency(workflow_data)

        # 综合分数
        overall_score = (
            information_diversity * 0.4 +
            (1 - unnecessary_path_ratio) * 0.3 +
            collaboration_efficiency * 0.3
        )

        return {
            "information_diversity": information_diversity,
            "unnecessary_path_ratio": unnecessary_path_ratio,
            "collaboration_efficiency": collaboration_efficiency,
            "overall": overall_score
        }

    def _calculate_information_diversity(self, workflow_data: Dict) -> float:
        """计算信息多样性"""
        if "outputs" not in workflow_data:
            return 0.0

        outputs = workflow_data["outputs"]
        unique_types = set()

        for output in outputs:
            if isinstance(output, dict):
                unique_types.update(output.keys())

        # 信息类型越多，多样性越高
        return min(len(unique_types) / 10, 1.0)

    def _calculate_unnecessary_path_ratio(self, workflow_data: Dict) -> float:
        """计算不必要路径比"""
        if "steps" not in workflow_data:
            return 0.0

        steps = workflow_data["steps"]
        unnecessary_count = 0

        for step in steps:
            if isinstance(step, dict) and step.get("status") == "unnecessary":
                unnecessary_count += 1

        if not steps:
            return 0.0

        return unnecessary_count / len(steps)

    def _calculate_collaboration_efficiency(self, workflow_data: Dict) -> float:
        """计算协作效率"""
        if "execution_time" not in workflow_data or "task_complexity" not in workflow_data:
            return 0.5

        execution_time = workflow_data["execution_time"]
        task_complexity = workflow_data["task_complexity"]

        # 效率 = 复杂度 / 时间
        if execution_time == 0:
            return 1.0

        efficiency = task_complexity / execution_time

        # 归一化到0-1
        return min(efficiency, 1.0)


def main():
    """主函数"""
    # 示例：评估代码分析子智能体
    evaluator = SubagentEvaluator(SubagentType.CODE_ANALYZER)

    # 加载评估场景
    evaluator.load_scenarios("code_analysis")

    # 模拟子智能体输出
    mock_subagent_output = {
        "status": "success",
        "data": {
            "summary": "这是一个Python项目，使用FastAPI框架",
            "key_files": ["main.py", "requirements.txt"],
            "dependencies": ["fastapi", "uvicorn", "pydantic"]
        },
        "error": None,
        "metadata": {
            "files_analyzed": 5,
            "analysis_time_ms": 150
        }
    }

    # 评估输出
    expected_output = {
        "summary": "项目技术栈摘要",
        "key_files": ["关键文件列表"],
        "dependencies": ["依赖关系说明"]
    }

    criteria = {
        "completeness": "是否包含所有关键信息",
        "accuracy": "技术栈识别是否正确",
        "conciseness": "摘要是否简洁"
    }

    scores = evaluator._evaluate_output(mock_subagent_output, expected_output, criteria)
    feedback = evaluator._generate_feedback(scores, criteria)

    print("评估结果:")
    print(feedback)
    print("\n分数:")
    print(json.dumps(scores, indent=2))


if __name__ == "__main__":
    main()
