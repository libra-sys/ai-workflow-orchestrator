"""
示例：使用 AI Workflow Orchestrator 修复 Bug
"""

from src import WorkflowOrchestrator, WorkflowType


def main():
    """主函数"""
    print("=" * 60)
    print("AI Workflow Orchestrator 示例")
    print("=" * 60)
    
    # 初始化编排器
    orchestrator = WorkflowOrchestrator()
    
    # 列出可用的 Agent 和技能
    print("\n可用的 Agent:")
    for agent in orchestrator.list_agents():
        print(f"  - {agent}")
    
    print("\n可用的技能:")
    for skill in orchestrator.list_skills():
        print(f"  - {skill}")
    
    # 执行工作流示例
    print("\n" + "=" * 60)
    print("执行工作流示例")
    print("=" * 60)
    
    issue_number = 12345
    print(f"\n正在处理 Issue #{issue_number}...")
    
    result = orchestrator.execute(
        issue_number=issue_number,
        workflow_type=WorkflowType.AUTO
    )
    
    print(f"\n执行结果:")
    print(f"  状态: {result.status}")
    print(f"  消息: {result.message}")
    if result.pr_url:
        print(f"  PR 链接: {result.pr_url}")
    
    print("\n" + "=" * 60)
    print("示例完成！")
    print("=" * 60)


if __name__ == "__main__":
    main()
