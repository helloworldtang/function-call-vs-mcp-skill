#!/usr/bin/env python3
"""
Function Call 示例：计算器
"""

import math


def calculate(operation: str, a: float, b: float = None) -> dict:
    """
    执行数学计算

    Args:
        operation: 操作类型（add, subtract, multiply, divide, power, sqrt）
        a: 第一个操作数
        b: 第二个操作数（部分操作不需要）

    Returns:
        计算结果字典
    """
    try:
        if operation == "add":
            result = a + b
        elif operation == "subtract":
            result = a - b
        elif operation == "multiply":
            result = a * b
        elif operation == "divide":
            if b == 0:
                return {"error": "除数不能为0"}
            result = a / b
        elif operation == "power":
            result = a ** b
        elif operation == "sqrt":
            if a < 0:
                return {"error": "负数不能开平方根"}
            result = math.sqrt(a)
        else:
            return {"error": f"不支持的操作：{operation}"}

        return {"result": result}

    except Exception as e:
        return {"error": str(e)}


def format_calculation_result(operation: str, result: dict) -> str:
    """
    格式化计算结果

    Args:
        operation: 操作类型
        result: 结果字典

    Returns:
        格式化的字符串
    """
    if "error" in result:
        return f"❌ {result['error']}"

    # 操作符号映射
    operation_symbols = {
        "add": "+",
        "subtract": "-",
        "multiply": "×",
        "divide": "÷",
        "power": "^",
        "sqrt": "√"
    }

    symbol = operation_symbols.get(operation, operation)

    if operation == "sqrt":
        return f"√{result['operand']:.2f} = {result['result']:.4f}"

    return f"{result['a']:.2f} {symbol} {result['b']:.2f} = {result['result']:.4f}"


def main():
    """主函数：演示 Function Call 计算器"""
    print("=== Function Call 示例：计算器 ===\n")

    # 示例1：加法
    print("加法：")
    result = calculate("add", 10, 5)
    result["a"] = 10
    result["b"] = 5
    print(format_calculation_result("add", result))
    print()

    # 示例2：除法
    print("除法：")
    result = calculate("divide", 20, 4)
    result["a"] = 20
    result["b"] = 4
    print(format_calculation_result("divide", result))
    print()

    # 示例3：开平方根
    print("开平方根：")
    result = calculate("sqrt", 16)
    result["operand"] = 16
    print(format_calculation_result("sqrt", result))
    print()

    # 示例4：除以0（错误处理）
    print("除以0（错误处理）：")
    result = calculate("divide", 10, 0)
    print(format_calculation_result("divide", result))


if __name__ == "__main__":
    main()
