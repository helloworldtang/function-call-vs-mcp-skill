#!/usr/bin/env python3
"""
MCP Skill 示例：促销推荐（Promotion实战）
"""

import json
from typing import List, Dict


# 模拟数据库
class MockDatabase:
    """模拟数据库类"""

    @staticmethod
    def query_user_preferences(user_id: int) -> List[Dict]:
        """查询用户购买偏好"""
        user_data = {
            1001: [
                {"category": "电子产品", "avg_price": 500, "count": 5},
                {"category": "数码配件", "avg_price": 100, "count": 8},
                {"category": "办公用品", "avg_price": 50, "count": 12},
            ],
            1002: [
                {"category": "服装鞋帽", "avg_price": 300, "count": 10},
                {"category": "美妆护肤", "avg_price": 200, "count": 6},
            ],
        }

        return user_data.get(user_id, [])

    @staticmethod
    def query_products(category: str) -> List[Dict]:
        """查询指定分类的商品"""
        products_data = {
            "电子产品": [
                {"id": 1, "name": "蓝牙耳机", "price": 399},
                {"id": 2, "name": "移动电源", "price": 199},
                {"id": 3, "name": "充电器", "price": 89},
            ],
            "数码配件": [
                {"id": 4, "name": "数据线", "price": 29},
                {"id": 5, "name": "手机壳", "price": 39},
            ],
            "办公用品": [
                {"id": 6, "name": "笔记本", "price": 15},
                {"id": 7, "name": "签字笔", "price": 5},
            ],
            "服装鞋帽": [
                {"id": 8, "name": "T恤", "price": 99},
                {"id": 9, "name": "牛仔裤", "price": 199},
            ],
            "美妆护肤": [
                {"id": 10, "name": "面膜", "price": 89},
                {"id": 11, "name": "洗面奶", "price": 59},
            ],
        }

        return products_data.get(category, [])


def query_active_promotions() -> List[Dict]:
    """查询当前可用的促销活动"""
    return [
        {"id": 1, "type": "discount", "value": 0.8, "desc": "8折优惠券"},
        {"id": 2, "type": "discount", "value": 0.9, "desc": "9折优惠券"},
        {"id": 3, "type": "threshold", "value": 200, "threshold": 100, "desc": "满100减20"},
        {"id": 4, "type": "threshold", "value": 50, "threshold": 50, "desc": "满50减10"},
    ]


def calculate_discount(items: List[Dict], promotions: List[Dict]) -> List[Dict]:
    """
    计算优惠后的价格

    Args:
        items: 商品列表
        promotions: 促销活动列表

    Returns:
        折扣后的商品列表
    """
    discounted_items = []

    for item in items:
        original_price = item["price"]
        best_discount = 0

        # 找出最优惠的折扣
        for promo in promotions:
            if promo["type"] == "discount":
                discount_price = original_price * promo["value"]
                best_discount = max(best_discount, original_price - discount_price)
            elif promo["type"] == "threshold" and original_price >= promo["threshold"]:
                best_discount = max(best_discount, promo["value"])

        discounted_items.append({
            "id": item["id"],
            "name": item["name"],
            "original_price": original_price,
            "discount": best_discount,
            "final_price": original_price - best_discount
        })

    # 按折扣力度排序
    discounted_items.sort(key=lambda x: x["discount"], reverse=True)

    return discounted_items[:5]  # 返回前5个最优惠的


def generate_promo_text(items: List[Dict], user_name: str = "亲") -> str:
    """
    生成促销推荐文案

    Args:
        items: 商品列表
        user_name: 用户称呼

    Returns:
        推荐文案
    """
    if not items:
        return f"{user_name}，暂时没有合适的优惠商品推荐哦~"

    text = f"🎉 {user_name}，为您精选以下优惠商品：\n\n"

    for i, item in enumerate(items[:3], 1):
        discount_percent = int(item["discount"] / item["original_price"] * 100)

        text += (
            f"{i}. {item['name']}\n"
            f"   原价：¥{item['original_price']}\n"
            f"   优惠：¥{item['discount']}（{discount_percent}% off）\n"
            f"   现价：¥{item['final_price']}\n\n"
        )

    text += "🔥 活动火热进行中，赶紧下单吧！"

    return text


def promotion_recommendation(user_id: int) -> dict:
    """
    促销推荐工作流（MCP Skill）

    工作流步骤：
    1. 查询用户购买偏好（SQL）
    2. 根据偏好查询商品
    3. 查询可用促销（MCP）
    4. 计算优惠价格
    5. 生成推荐文案

    Args:
        user_id: 用户ID

    Returns:
        促销推荐结果
    """
    print(f"🛒 开始生成用户 {user_id} 的促销推荐...")
    print()

    # 步骤1：查询用户购买偏好
    print("步骤1：查询用户购买偏好（SQL）")
    user_preferences = MockDatabase.query_user_preferences(user_id)
    print(f"✅ 用户偏好：")
    for pref in user_preferences:
        print(f"   - {pref['category']}（平均价格：¥{pref['avg_price']}，购买次数：{pref['count']}）")
    print()

    if not user_preferences:
        return {"error": "暂无用户偏好数据"}

    # 步骤2：根据偏好查询商品
    print("步骤2：查询相关商品")
    all_items = []
    for pref in user_preferences:
        items = MockDatabase.query_products(pref["category"])
        all_items.extend(items)
    print(f"✅ 找到 {len(all_items)} 个相关商品")
    print()

    # 步骤3：查询可用促销
    print("步骤3：查询可用促销活动")
    promotions = query_active_promotions()
    print(f"✅ 可用促销活动：")
    for promo in promotions:
        print(f"   - {promo['desc']}")
    print()

    # 步骤4：计算优惠价格
    print("步骤4：计算优惠后的价格")
    discounted_items = calculate_discount(all_items, promotions)
    print(f"✅ 计算完成，共 {len(discounted_items)} 个优惠商品")
    print()

    # 步骤5：生成推荐文案
    print("步骤5：生成推荐文案")
    promo_text = generate_promo_text(discounted_items)
    print("✅ 推荐文案生成完成")
    print()

    return {
        "user_id": user_id,
        "recommendations": discounted_items,
        "promo_text": promo_text
    }


def print_recommendation(result: dict):
    """打印促销推荐结果"""
    print("=" * 60)
    print("📣 促销推荐")
    print("=" * 60)
    print()
    print(result["promo_text"])
    print()
    print("=" * 60)
    print(f"共推荐 {len(result['recommendations'])} 个优惠商品")
    print("=" * 60)


def main():
    """主函数：演示 MCP Skill 促销推荐"""
    print("=== MCP Skill 示例：促销推荐工作流 ===\n")

    # 示例1：用户1001
    result = promotion_recommendation(1001)

    if "error" in result:
        print(f"❌ 生成失败：{result['error']}")
        return

    print_recommendation(result)

    print()
    print("-" * 60)
    print()

    # 示例2：用户1002
    result = promotion_recommendation(1002)

    if "error" in result:
        print(f"❌ 生成失败：{result['error']}")
        return

    print_recommendation(result)


if __name__ == "__main__":
    main()
