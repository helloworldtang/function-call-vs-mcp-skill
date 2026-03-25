#!/usr/bin/env python3
"""
性能测试：Function Call vs MCP Skill
"""

import time
import statistics
from function_call.weather import get_weather
from mcp_skill.promotion import promotion_recommendation


def test_function_call(iterations: int = 100) -> dict:
    """
    测试 Function Call 性能

    Args:
        iterations: 测试次数

    Returns:
        性能数据字典
    """
    print(f"测试 Function Call 性能（{iterations}次）...")
    times = []

    for i in range(iterations):
        start = time.time()
        get_weather("北京")
        end = time.time()
        times.append((end - start) * 1000)  # 转换为毫秒

    return {
        "type": "Function Call",
        "iterations": iterations,
        "total_time_ms": sum(times),
        "avg_time_ms": statistics.mean(times),
        "min_time_ms": min(times),
        "max_time_ms": max(times),
        "median_time_ms": statistics.median(times)
    }


def test_mcp_skill(iterations: int = 100) -> dict:
    """
    测试 MCP Skill 性能

    Args:
        iterations: 测试次数

    Returns:
        性能数据字典
    """
    print(f"测试 MCP Skill 性能（{iterations}次）...")
    times = []

    for i in range(iterations):
        start = time.time()
        promotion_recommendation(1001)
        end = time.time()
        times.append((end - start) * 1000)  # 转换为毫秒

    return {
        "type": "MCP Skill",
        "iterations": iterations,
        "total_time_ms": sum(times),
        "avg_time_ms": statistics.mean(times),
        "min_time_ms": min(times),
        "max_time_ms": max(times),
        "median_time_ms": statistics.median(times)
    }


def print_performance_result(result: dict):
    """
    打印性能测试结果

    Args:
        result: 性能数据字典
    """
    print()
    print("=" * 60)
    print(f"📊 {result['type']} 性能测试结果")
    print("=" * 60)
    print(f"测试次数：{result['iterations']}")
    print(f"总耗时：{result['total_time_ms']:.2f}ms")
    print(f"平均耗时：{result['avg_time_ms']:.2f}ms")
    print(f"最小耗时：{result['min_time_ms']:.2f}ms")
    print(f"最大耗时：{result['max_time_ms']:.2f}ms")
    print(f"中位数耗时：{result['median_time_ms']:.2f}ms")
    print()


def compare_results(fc_result: dict, mcp_result: dict):
    """
    对比 Function Call 和 MCP Skill 的性能

    Args:
        fc_result: Function Call 性能数据
        mcp_result: MCP Skill 性能数据
    """
    print("=" * 60)
    print("📈 性能对比")
    print("=" * 60)

    avg_diff = ((mcp_result['avg_time_ms'] - fc_result['avg_time_ms'])
                 / fc_result['avg_time_ms'] * 100)

    print(f"平均耗时对比：")
    print(f"  Function Call：{fc_result['avg_time_ms']:.2f}ms")
    print(f"  MCP Skill：    {mcp_result['avg_time_ms']:.2f}ms")
    print(f"  差异：        {avg_diff:+.1f}%")
    print()

    if avg_diff > 0:
        print(f"⚠️ MCP Skill 的平均耗时比 Function Call 高 {avg_diff:.1f}%")
        print(f"💡 但 MCP Skill 提供了自动编排、状态管理、错误处理等能力")
    else:
        print(f"✅ 两者性能相当")


def main():
    """主函数：运行性能测试"""
    print("=== Function Call vs MCP Skill 性能测试 ===\n")

    iterations = 100

    # 测试 Function Call
    fc_result = test_function_call(iterations)
    print_performance_result(fc_result)

    # 测试 MCP Skill
    mcp_result = test_mcp_skill(iterations)
    print_performance_result(mcp_result)

    # 对比结果
    compare_results(fc_result, mcp_result)


if __name__ == "__main__":
    main()
