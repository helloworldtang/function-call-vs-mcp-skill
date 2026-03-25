#!/usr/bin/env python3
"""
Function Call 示例：查询天气
"""

import requests
import json

def get_weather(city: str) -> dict:
    """
    查询指定城市的天气

    Args:
        city: 城市名称

    Returns:
        天气信息字典
    """
    # 模拟天气API调用
    weather_data = {
        "北京": {"temp": 25, "condition": "晴", "humidity": 45},
        "上海": {"temp": 28, "condition": "多云", "humidity": 60},
        "广州": {"temp": 32, "condition": "雷阵雨", "humidity": 80},
        "深圳": {"temp": 31, "condition": "多云", "humidity": 75},
    }

    if city not in weather_data:
        return {"error": f"不支持城市：{city}"}

    return {
        "city": city,
        "temp": weather_data[city]["temp"],
        "condition": weather_data[city]["condition"],
        "humidity": weather_data[city]["humidity"]
    }


def format_weather_result(weather: dict) -> str:
    """
    格式化天气查询结果

    Args:
        weather: 天气信息字典

    Returns:
        格式化的字符串
    """
    if "error" in weather:
        return f"⚠️ {weather['error']}"

    return (
        f"📍 {weather['city']}\n"
        f"🌡️ 温度：{weather['temp']}°C\n"
        f"☁️ 天气：{weather['condition']}\n"
        f"💧 湿度：{weather['humidity']}%"
    )


def main():
    """主函数：演示 Function Call 查询天气"""
    print("=== Function Call 示例：查询天气 ===\n")

    # 示例1：查询北京天气
    print("查询北京天气：")
    weather = get_weather("北京")
    print(format_weather_result(weather))
    print()

    # 示例2：查询上海天气
    print("查询上海天气：")
    weather = get_weather("上海")
    print(format_weather_result(weather))
    print()

    # 示例3：查询不存在的城市
    print("查询不存在的城市：")
    weather = get_weather("火星")
    print(format_weather_result(weather))


if __name__ == "__main__":
    main()
