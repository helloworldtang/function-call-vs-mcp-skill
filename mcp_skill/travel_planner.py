#!/usr/bin/env python3
"""
MCP Skill 示例：旅行规划工作流
"""

from function_call.weather import get_weather, format_weather_result
from function_call.search import search_attractions, search_hotels
from typing import List, Dict


def generate_itinerary(
    destination: str,
    days: int,
    weather: dict,
    attractions: List[Dict],
    hotels: List[Dict]
) -> dict:
    """
    生成旅行行程

    Args:
        destination: 目的地
        days: 天数
        weather: 天气信息
        attractions: 景点列表
        hotels: 酒店列表

    Returns:
        行程安排字典
    """
    itinerary = {
        "destination": destination,
        "days": days,
        "weather": weather,
        "daily_plan": []
    }

    # 每天安排2-3个景点
    attractions_per_day = min(3, len(attractions) // days + 1)

    for day in range(days):
        day_plan = {
            "day": day + 1,
            "attractions": attractions[day * attractions_per_day:(day + 1) * attractions_per_day],
            "hotel": hotels[0] if hotels else None,
            "weather_tip": get_weather_tip(weather)
        }
        itinerary["daily_plan"].append(day_plan)

    return itinerary


def get_weather_tip(weather: dict) -> str:
    """根据天气给出行程建议"""
    if "error" in weather:
        return "请关注天气变化"

    condition = weather.get("condition", "")
    if condition in ["晴", "多云"]:
        return "适合户外活动"
    elif condition in ["雷阵雨", "雨"]:
        return "准备雨具，安排室内活动"
    else:
        return "注意保暖"


def travel_planner(destination: str, days: int) -> dict:
    """
    旅行规划工作流（MCP Skill）

    工作流步骤：
    1. 查询目的地天气
    2. 搜索热门景点
    3. 搜索酒店
    4. 生成行程

    Args:
        destination: 目的地城市
        days: 旅行天数

    Returns:
        旅行规划结果
    """
    print(f"🗺️ 开始规划 {destination} {days}天行程...")
    print()

    # 步骤1：查询目的地天气
    print("步骤1：查询天气")
    weather = get_weather(destination)
    print(f"✅ 天气信息：{format_weather_result(weather)}")
    print()

    if "error" in weather:
        return {"error": f"无法获取 {destination} 的天气信息"}

    # 步骤2：查询热门景点
    print("步骤2：查询热门景点")
    attractions = search_attractions(destination)
    print(f"✅ 找到 {len(attractions)} 个景点：")
    for i, attr in enumerate(attractions[:5], 1):
        print(f"   {i}. {attr['name']}（{attr['rating']}⭐）")
    print()

    # 步骤3：查询酒店
    print("步骤3：查询酒店")
    hotels = search_hotels(destination, days)
    print(f"✅ 找到 {len(hotels)} 家酒店：")
    for i, hotel in enumerate(hotels[:3], 1):
        print(f"   {i}. {hotel['name']}（¥{hotel['price']}/晚）")
    print()

    # 步骤4：生成行程
    print("步骤4：生成行程")
    itinerary = generate_itinerary(destination, days, weather, attractions, hotels)
    print("✅ 行程生成完成")
    print()

    return itinerary


def print_itinerary(itinerary: dict):
    """打印旅行行程"""
    print("=" * 60)
    print(f"🎯 {itinerary['destination']} {itinerary['days']}天旅行行程")
    print("=" * 60)
    print()

    for plan in itinerary["daily_plan"]:
        print(f"第{plan['day']}天")
        print(f"  🏨 酒店：{plan['hotel']['name'] if plan['hotel'] else '待定'}")
        print(f"  🎡 景点：")
        for attr in plan["attractions"]:
            print(f"     - {attr['name']}（{attr['rating']}⭐）")
        print(f"  🌡️ 天气建议：{plan['weather_tip']}")
        print()


def main():
    """主函数：演示 MCP Skill 旅行规划"""
    print("=== MCP Skill 示例：旅行规划工作流 ===\n")

    # 示例：规划北京3天行程
    destination = "北京"
    days = 3

    itinerary = travel_planner(destination, days)

    if "error" in itinerary:
        print(f"❌ 规划失败：{itinerary['error']}")
        return

    print_itinerary(itinerary)


# 模拟函数（实际项目中应该调用真实API）
def search_attractions(city: str) -> List[Dict]:
    """搜索城市热门景点（模拟）"""
    attractions_data = {
        "北京": [
            {"name": "故宫博物院", "rating": 4.8, "type": "文化"},
            {"name": "长城", "rating": 4.9, "type": "历史"},
            {"name": "天安门广场", "rating": 4.7, "type": "地标"},
            {"name": "颐和园", "rating": 4.6, "type": "园林"},
            {"name": "天坛公园", "rating": 4.5, "type": "文化"},
            {"name": "国家博物馆", "rating": 4.8, "type": "文化"},
        ],
        "上海": [
            {"name": "外滩", "rating": 4.7, "type": "地标"},
            {"name": "东方明珠", "rating": 4.6, "type": "地标"},
            {"name": "豫园", "rating": 4.5, "type": "园林"},
            {"name": "南京路", "rating": 4.6, "type": "商业"},
        ]
    }

    return attractions_data.get(city, [])


def search_hotels(city: str, days: int) -> List[Dict]:
    """搜索酒店（模拟）"""
    hotels_data = {
        "北京": [
            {"name": "北京饭店", "price": 800, "rating": 4.5},
            {"name": "王府井大酒店", "price": 650, "rating": 4.4},
            {"name": "北京希尔顿酒店", "price": 1200, "rating": 4.8},
        ],
        "上海": [
            {"name": "上海和平饭店", "price": 1000, "rating": 4.7},
            {"name": "外滩茂悦大酒店", "price": 1500, "rating": 4.8},
            {"name": "上海浦东香格里拉", "price": 1800, "rating": 4.9},
        ]
    }

    return hotels_data.get(city, [])


if __name__ == "__main__":
    main()
