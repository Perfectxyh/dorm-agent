"""
报修工单管理 MCP Server

提供报修工单的创建、查询和管理功能，供 Coze 智能体调用。
"""

import json
import sys
import uuid
from datetime import datetime

# 模拟工单数据
tickets_db = []
ticket_id_counter = 0

REPAIR_CATEGORIES = ["水电", "家具", "空调", "门窗", "网络", "其他"]


def handle_request(request: dict) -> dict:
    global ticket_id_counter
    method = request.get("method", "")
    params = request.get("params", {})
    req_id = request.get("id")

    if method == "initialize":
        return {
            "jsonrpc": "2.0", "id": req_id,
            "result": {
                "protocolVersion": "2025-03-26",
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": "repair-ticket-server", "version": "1.0.0"}
            }
        }

    elif method == "tools/list":
        return {
            "jsonrpc": "2.0", "id": req_id,
            "result": {
                "tools": [
                    {
                        "name": "create_ticket",
                        "description": "创建报修工单",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "student_name": {"type": "string", "description": "学生姓名"},
                                "room": {"type": "string", "description": "寝室号，如 A1-302"},
                                "category": {
                                    "type": "string",
                                    "description": "报修类别",
                                    "enum": REPAIR_CATEGORIES
                                },
                                "description": {"type": "string", "description": "问题描述"},
                                "phone": {"type": "string", "description": "联系电话"}
                            },
                            "required": ["student_name", "room", "category", "description"]
                        }
                    },
                    {
                        "name": "query_ticket",
                        "description": "查询报修工单状态",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "ticket_id": {"type": "string", "description": "工单编号"},
                                "room": {"type": "string", "description": "按寝室号查询"}
                            }
                        }
                    },
                    {
                        "name": "get_categories",
                        "description": "获取报修类别列表",
                        "inputSchema": {"type": "object", "properties": {}}
                    }
                ]
            }
        }

    elif method == "tools/call":
        tool_name = params.get("name", "")
        args = params.get("arguments", {})

        if tool_name == "create_ticket":
            ticket_id_counter += 1
            ticket = {
                "ticket_id": f"REP-{datetime.now().strftime('%Y%m%d')}-{ticket_id_counter:04d}",
                "student_name": args.get("student_name", ""),
                "room": args.get("room", ""),
                "category": args.get("category", ""),
                "description": args.get("description", ""),
                "phone": args.get("phone", ""),
                "status": "已提交",
                "created_at": datetime.now().isoformat(),
                "expected_fix_time": "24小时内"
            }
            tickets_db.append(ticket)
            return {
                "jsonrpc": "2.0", "id": req_id,
                "result": {
                    "content": [{
                        "type": "text",
                        "text": json.dumps({
                            "message": "报修工单已成功提交！",
                            "ticket": ticket,
                            "tip": "维修人员将在24小时内联系您，请保持电话畅通。"
                        }, ensure_ascii=False)
                    }]
                }
            }

        elif tool_name == "query_ticket":
            ticket_id = args.get("ticket_id", "")
            room = args.get("room", "")
            results = []
            for t in tickets_db:
                if (ticket_id and t["ticket_id"] == ticket_id) or (room and t["room"] == room):
                    results.append(t)

            if not results:
                return {
                    "jsonrpc": "2.0", "id": req_id,
                    "result": {
                        "content": [{"type": "text", "text": "未找到匹配的工单记录。"}]
                    }
                }

            return {
                "jsonrpc": "2.0", "id": req_id,
                "result": {
                    "content": [{
                        "type": "text",
                        "text": json.dumps({"tickets": results, "count": len(results)}, ensure_ascii=False)
                    }]
                }
            }

        elif tool_name == "get_categories":
            return {
                "jsonrpc": "2.0", "id": req_id,
                "result": {
                    "content": [{
                        "type": "text",
                        "text": json.dumps(REPAIR_CATEGORIES, ensure_ascii=False)
                    }]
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
