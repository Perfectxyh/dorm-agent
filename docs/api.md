# API 文档

## MCP 工具接口

### 1. 宿舍数据库查询 (dorm_db)

#### query_available_beds
查询各宿舍楼空余床位。

```json
// 请求
{
  "building_id": "A1"  // 可选，不传则查全部
}

// 响应
{
  "query_time": "2026-05-08T12:00:00",
  "buildings": [
    {
      "building": "A栋1号楼",
      "total_beds": 480,
      "occupied": 412,
      "available": 68,
      "occupancy_rate": "85.8%"
    }
  ],
  "total_available": 316
}
```

#### check_in_guide
获取入住流程指引。

```json
// 请求
{
  "building_id": "A1"
}

// 响应
// 返回格式化文本指引
```

#### get_rules
查询宿舍规章制度。

```json
// 请求
{
  "category": "全部"  // 入住/作息/卫生/安全/全部
}
```

### 2. 报修工单管理 (repair_ticket)

#### create_ticket
创建报修工单。

```json
// 请求
{
  "student_name": "张三",
  "room": "A1-302",
  "category": "水电",
  "description": "水龙头漏水",
  "phone": "138****1234"
}

// 响应
{
  "message": "报修工单已成功提交！",
  "ticket": {
    "ticket_id": "REP-20260508-0001",
    "status": "已提交",
    "expected_fix_time": "24小时内"
  }
}
```

#### query_ticket
查询工单状态。

```json
// 请求
{
  "ticket_id": "REP-20260508-0001",
  "room": "A1-302"  // 可选
}
```

#### get_categories
获取报修类别。

```json
// 请求
{}
// 响应
["水电", "家具", "空调", "门窗", "网络", "其他"]
```
