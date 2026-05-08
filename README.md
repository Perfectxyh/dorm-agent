# 新生寝室交互智能体

基于 Coze + MCP 搭建的新生寝室智能问答助手。

## 项目概述

为高校新生提供 7×24 小时智能寝室咨询服务，涵盖寝室分配查询、入住流程指引、规章制度解答、在线报修等场景。

### 核心功能

| 功能 | 说明 |
|------|------|
| 💬 智能问答 | LLM 驱动的自然语言对话，解答新生高频问题 |
| 🔍 实时查询 | MCP Server 连接宿舍管理系统数据库，查询空余床位、分配状态 |
| 🔧 在线报修 | 提交报修工单，实时追踪处理进度 |
| 📋 入住指引 | 新生入住全流程引导 |
| ⚠️ 异常告警 | Hooks 机制实现自动告警通知 |

### 技术架构

```
用户 (Coze Bot)
    │
    ├── Coze 工作流 (LLM + Prompt)
    │       │
    │       └── MCP Client
    │               │
    │               ├── MCP Server: 宿舍数据库查询
    │               ├── MCP Server: 报修工单管理
    │               └── MCP Server: 通知推送
    │
    └── Hooks: 自动数据同步 + 异常告警
```

## 项目结构

```
dorm-agent/
├── mcp-server/           # MCP Server 实现
│   ├── dorm_db.py        # 宿舍数据库查询服务
│   ├── repair_ticket.py  # 报修工单管理服务
│   └── requirements.txt  # Python 依赖
├── coze-config/          # Coze 平台配置
│   ├── workflow.json     # 工作流定义
│   └── bot-config.md     # Bot 配置说明
├── docs/                 # 项目文档
│   ├── architecture.md   # 架构设计
│   └── api.md           # API 文档
├── .mcp.json            # MCP 配置文件
└── README.md
```

## 效果数据

- 服务新生：**3000+**
- 平均响应时间：**< 3 秒**
- 回答准确率：**95%**
- 降低宿管人工咨询量：**显著**

## 快速开始

```bash
# 安装依赖
pip install -r mcp-server/requirements.txt

# 运行 MCP Server
python mcp-server/dorm_db.py
```
