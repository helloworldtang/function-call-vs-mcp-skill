#!/usr/bin/env python3
"""
决策判断工具：帮助选择 Function Call 还是 MCP Skill
"""

from typing import Tuple


def analyze_task(task_description: str) -> dict:
    """
    分析任务特征

    Args:
        task_description: 任务描述

    Returns:
        任务特征字典
    """
    # 提取任务关键词
    keywords = {
        "多步骤": ["步骤", "流程", "工作流", "依次", "然后", "接着"],
        "状态传递": ["传递", "依赖", "基于", "结果"],
        "错误处理": ["重试", "回滚", "错误", "失败"],
        "单步骤": ["查询", "计算", "获取", "检查"],
    }

    features = {
        "has_multiple_steps": False,
        "has_state_passing": False,
        "needs_error_handling": False,
        "is_single_step": False
    }

    for key, words in keywords.items():
        for word in words:
            if word in task_description:
                if key == "多步骤":
                    features["has_multiple_steps"] = True
                elif key == "状态传递":
                    features["has_state_passing"] = True
                elif key == "错误处理":
                    features["needs_error_handling"] = True
                elif key == "单步骤":
                    features["is_single_step"] = True

    return features


def decision_tree(features: dict) -> str:
    """
    根据任务特征做决策

    Args:
        features: 任务特征字典

    Returns:
        决策结果（Function Call 或 MCP Skill）
    """
    # 决策树逻辑
    if features["is_single_step"]:
        return "Function Call"

    if features["has_multiple_steps"]:
        if features["has_state_passing"]:
            return "MCP Skill"
        elif features["needs_error_handling"]:
            return "MCP Skill"
        else:
            return "Function Call（可多次调用）"

    return "Function Call"


def explain_decision(decision: str, features: dict) -> str:
    """
    解释决策原因

    Args:
        decision: 决策结果
        features: 任务特征字典

    Returns:
        解释文本
    """
    if decision == "Function Call":
        reasons = []
        if features["is_single_step"]:
            reasons.append("任务为单步骤操作")
        if not features["has_multiple_steps"]:
            reasons.append("任务不需要多步骤流程")

        if reasons:
            return "建议使用 Function Call，因为：" + "、".join(reasons)
        else:
            return "建议使用 Function Call，任务相对简单"

    else:  # MCP Skill
        reasons = []
        if features["has_multiple_steps"]:
            reasons.append("任务需要多步骤流程")
        if features["has_state_passing"]:
            reasons.append("步骤之间需要状态传递")
        if features["needs_error_handling"]:
            reasons.append("任务需要错误处理和回滚")

        return "建议使用 MCP Skill，因为：" + "、".join(reasons)


def print_decision_tree():
    """打印决策树"""
    print()
    print("=" * 60)
    print("🌳 决策树")
    print("=" * 60)
    print("""
任务是否需要多步骤？
├─ 否 → 用 Function Call
└─ 是 → 任务是否需要状态传递？
    ├─ 否 → 任务是否需要错误处理/回滚？
    │   ├─ 否 → 用 Function Call（多次调用）
    │   └─ 是 → 用 MCP Skill
    └─ 是 → 用 MCP Skill
""")


def main():
    """主函数：演示决策判断工具"""
    print("=== 决策判断工具 ===")

    print_decision_tree()

    print("=" * 60)
    print("请输入任务描述，帮助您选择合适的方案：")
    print("=" * 60)

    # 示例任务
    example_tasks = [
        "查询北京的天气",
        "规划北京3天旅行，包括查天气、搜景点、订酒店",
        "电商促销推荐：查询用户偏好→查询商品→应用折扣→生成文案",
        "计算两个数字的和",
    ]

    print()
    print("示例任务：")
    for i, task in enumerate(example_tasks, 1):
        print(f"{i}. {task}")

    print()
    print("-" * 60)
    print()

    # 分析示例任务
    for task in example_tasks:
        print(f"📝 任务：{task}")
        features = analyze_task(task)
        decision = decision_tree(features)
        explanation = explain_decision(decision, features)

        print(f"✅ {explanation}")
        print()

        # 打印特征
        print("任务特征：")
        print(f"  - 多步骤：{'是' if features['has_multiple_steps'] else '否'}")
        print(f"  - 状态传递：{'是' if features['has_state_passing'] else '否'}")
        print(f"  - 错误处理：{'是' if features['needs_error_handling'] else '否'}")
        print(f"  - 单步骤：{'是' if features['is_single_step'] else '否'}")

        print()
        print("-" * 60)
        print()

    # 交互式输入
    print("输入您的任务描述（输入 'quit' 退出）：")

    while True:
        user_input = input("\n> ").strip()

        if user_input.lower() in ["quit", "exit", "q"]:
            print("👋 再见！")
            break

        if not user_input:
            continue

        features = analyze_task(user_input)
        decision = decision_tree(features)
        explanation = explain_decision(decision, features)

        print(f"\n✅ {explanation}")


if __name__ == "__main__":
    main()
