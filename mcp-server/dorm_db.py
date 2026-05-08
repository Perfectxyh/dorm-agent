"""
宿舍数据库查询 MCP Server

提供寝室空位查询、分配状态查询等工具，供 Coze 智能体调用。
"""

import json
import sys
from datetime import datetime

# 模拟宿舍数据
MOCK_DORM_DATA = {
    "buildings": [
        {
            "id": "A1", "name": "A栋1号楼",
            "floors": 6, "rooms_per_floor": 20,
            "total_beds": 480, "occupied_beds": 412
        },
        {
            "id": "A2", "name": "A栋2号楼",
            "floors": 6, "rooms_per_floor": 20,
            "total_beds": 480, "occupied_beds": 398
        },
        {
            "id": "B1", "name": "B栋1号楼",
            "floors": 7, "rooms_per_floor": 18,
            "total_beds": 504, "occupied_beds": 387
        },
        {
            "id": "B2", "name": "B栋2号楼",
            "floors": 7, "rooms_per_floor": 18,
            "total_beds": 504, "occupied_beds": 351
        }
    ]
}


def handle_request(request: dict) -> dict:
    method = request.get("method", "")
    params = request.get("params", {})
    req_id = request.get("id")

    if method == "initialize":
        return {
            "jsonrpc": "2.0", "id": req_id,
            "result": {
                "protocolVersion": "2025-03-26",
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": "dorm-db-server", "version": "1.0.0"}
            }
        }

    elif method == "tools/list":
        return {
            "jsonrpc": "2.0", "id": req_id,
            "result": {
                "tools": [
                    {
                        "name": "query_available_beds",
                        "description": "查询各宿舍楼的空余床位",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "building_id": {
                                    "type": "string",
                                    "description": "宿舍楼编号（可选，不传则查全部）"
                                }
                            }
                        }
                    },
                    {
                        "name": "check_in_guide",
                        "description": "获取新生入住流程指引",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "building_id": {
                                    "type": "string",
                                    "description": "分配的宿舍楼编号"
                                }
                            },
                            "required": ["building_id"]
                        }
                    },
                    {
                        "name": "get_rules",
                        "description": "获取宿舍管理规章制度",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "category": {
                                    "type": "string",
                                    "description": "规则类别",
                                    "enum": ["入住", "作息", "卫生", "安全", "全部"]
                                }
                            }
                        }
                    }
                ]
            }
        }

    elif method == "tools/call":
        tool_name = params.get("name", "")
        args = params.get("arguments", {})

        if tool_name == "query_available_beds":
            bld_id = args.get("building_id", "")
            buildings = MOCK_DORM_DATA["buildings"]
            if bld_id:
                buildings = [b for b in buildings if b["id"] == bld_id]

            result = []
            for b in buildings:
                available = b["total_beds"] - b["occupied_beds"]
                result.append({
                    "building": b["name"],
                    "total_beds": b["total_beds"],
                    "occupied": b["occupied_beds"],
                    "available": available,
                    "occupancy_rate": f"{b['occupied_beds']/b['total_beds']*100:.1f}%"
                })

            return {
                "jsonrpc": "2.0", "id": req_id,
                "result": {
                    "content": [{
                        "type": "text",
                        "text": json.dumps({
                            "query_time": datetime.now().isoformat(),
                            "buildings": result,
                            "total_available": sum(b["total_beds"] - b["occupied_beds"] for b in MOCK_DORM_DATA["buildings"])
                        }, ensure_ascii=False)
                    }]
                }
            }

        elif tool_name == "check_in_guide":
            bld_id = args.get("building_id", "未知")
            guide = f"""欢迎入住 {bld_id} 栋！

【入住流程】
1. 到宿管中心领取钥匙和房卡
2. 核对自己的床位号（房号+床位字母 A/B/C/D）
3. 检查宿舍设施是否完好（床、桌、椅、柜、空调）
4. 如有问题请在24小时内通过智能助手报修
5. 办理校园网开通（宿管中心或线上办理）

【温馨提示】
- 贵重物品请妥善保管
- 宿舍门禁时间为 23:00-06:00
- 首次入住可领取宿舍用品包"""
            return {
                "jsonrpc": "2.0", "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": guide}]
                }
            }

        elif tool_name == "get_rules":
            category = args.get("category", "全部")
            rules_db = {
                "入住": "1. 新生凭录取通知书办理入住\n2. 严禁私自调换寝室\n3. 退宿需提前一周申请",
                "作息": "1. 熄灯时间：23:00\n2. 早起时间：06:30\n3. 23:00后禁止大声喧哗",
                "卫生": "1. 每周四下午卫生检查\n2. 垃圾分类投放\n3. 禁止饲养宠物",
                "安全": "1. 禁止使用大功率电器\n2. 离开寝室请断电\n3. 严禁私拉电线",
                "全部": "入住规则：\n1. 新生凭录取通知书办理入住\n2. 严禁私自调换寝室\n3. 退宿需提前一周申请\n\n作息规则：\n1. 熄灯时间：23:00\n2. 早起时间：06:30\n3. 23:00后禁止大声喧哗\n\n卫生规则：\n1. 每周四下午卫生检查\n2. 垃圾分类投放\n3. 禁止饲养宠物\n\n安全规则：\n1. 禁止使用大功率电器\n2. 离开寝室请断电\n3. 严禁私拉电线"
            }
            return {
                "jsonrpc": "2.0", "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": rules_db.get(category, rules_db["全部"])}]
                }
            }

    return {
        "jsonrpc": "2.0", "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"}
    }


def main():
    while True:
        try:
            line = sys.stdin.readline()
            if not line:
                break
            response = handle_request(json.loads(line.strip()))
            sys.stdout.write(json.dumps(response, ensure_ascii=False) + "\n")
            sys.stdout.flush()
        except Exception as e:
            error_response = {
                "jsonrpc": "2.0", "id": None,
                "error": {"code": -32603, "message": str(e)}
            }
            sys.stdout.write(json.dumps(error_response) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
