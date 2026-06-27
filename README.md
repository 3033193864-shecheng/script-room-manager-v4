# 剧本杀 & 密室门店综合管理系统

## 项目简介

本系统是面向剧本杀/密室逃脱门店的综合管理平台，覆盖预约、排班、开场、结算、会员、库存、统计等全业务流程。

## 技术栈

### 后端
- **Python 3.10+**
- **Flask 3.1** — Web 框架
- **Flask-SQLAlchemy 3.1** — ORM
- **SQLite** — 开发数据库
- **Jinja2** — 模板引擎

### 前端
- **Vue 3** — SPA 框架
- **Element Plus** — UI 组件库
- **Pinia** — 状态管理
- **Axios** — HTTP 客户端
- **Vite** — 构建工具

## 项目结构

```
script-room-manager/
├── backend/                    # Flask 后端
│   ├── app/
│   │   ├── __init__.py         # 应用工厂 + 蓝图注册
│   │   ├── config.py           # 配置（开发/生产）
│   │   ├── extensions.py       # 扩展实例（db）
│   │   ├── common/             # 公共模块
│   │   │   ├── constants.py    # 业务常量
│   │   │   ├── exceptions.py   # 自定义异常
│   │   │   ├── response.py     # 统一响应封装
│   │   │   └── utils.py        # 工具函数
│   │   ├── models/             # 数据模型（14个）
│   │   ├── modules/            # 业务模块（13个）
│   │   │   ├── auth/           # 认证登录
│   │   │   ├── booking/        # 预约场次
│   │   │   ├── carpool/        # 拼车组队
│   │   │   ├── session/        # 场次运营
│   │   │   ├── schedule/       # 排班管理
│   │   │   ├── settlement/     # 离场结算
│   │   │   ├── review/         # 评价管理
│   │   │   ├── member/         # 会员积分
│   │   │   ├── statistics/     # 营收统计
│   │   │   ├── script/         # 剧本管理
│   │   │   ├── room/           # 房间管理
│   │   │   ├── host/           # DM管理
│   │   │   └── inventory/      # 库存管理
│   │   └── templates/          # Jinja2 模板（34个）
│   ├── scripts/
│   │   ├── init_db.py          # 初始化数据库+种子数据
│   │   ├── generate_mock_data.py # 生成模拟数据
│   │   └── export_report_assets.py # 导出报告数据
│   ├── tests/                  # 单元测试
│   ├── requirements.txt        # Python 依赖
│   └── run.py                  # 启动入口
├── frontend/                   # Vue 3 前端
│   ├── src/
│   │   ├── api/                # API 调用层
│   │   ├── views/              # 页面组件
│   │   ├── router/             # 路由配置
│   │   ├── store/              # 状态管理
│   │   └── App.vue             # 根组件
│   ├── package.json
│   └── vite.config.js
├── uml/                        # UML 建模文件
│   └── source/
│       ├── 02_业务建模/        # 业务用例模型
│       ├── 03_用例建模/        # 系统用例图+用例分析
│       └── 05_系统设计/        # 类图/ER图/架构图/组件图/部署图
├── screenshots/                # 运行截图
└── README.md
```

## 核心业务流程

```
发布剧本 → 创建场次 → 顾客预约/拼车 → DM排班 → 签到开场 → 游戏进行 → 结束结算 → 评价 → 营收统计
```

## 快速启动

### 后端

```bash
cd backend
pip install -r requirements.txt
python scripts/init_db.py      # 初始化数据库 + 种子数据
python run.py                   # 启动服务 http://localhost:5000
```

### 前端（开发模式）

```bash
cd frontend
npm install
npm run dev                     # 启动开发服务器
```

### 生成大量测试数据

```bash
cd backend
python scripts/generate_mock_data.py --count 100
```

## 数据模型

| 模型 | 说明 | 关键字段 |
|------|------|---------|
| Player | 玩家（非会员） | nickname, phone |
| Member | 会员 | name, phone, level, balance, total_points |
| Host | DM/主持人 | name, skill_tags, status |
| Room | 游戏房间 | name, room_type, capacity, status |
| Script | 剧本/密室主题 | title, script_type, player_count, price |
| Session | 游戏场次 | script, room, host, start_time, status |
| Booking | 预约记录 | session, player, player_num, status |
| Team | 拼车队伍 | session, leader, target_num, current_num |
| Schedule | DM排班 | host, room, work_date, shift, status |
| Settlement | 离场结算 | session, total_amount, actual_amount, pay_method |
| Review | 评价 | session, reviewer_name, rating, content |
| Inventory | 库存 | script, item_name, quantity, status |
| Point | 积分流水 | member, change_amount, reason, balance_after |
| Statistics | 日营收统计 | stat_date, session_count, total_revenue |

## MVC 分层

每个业务模块按以下分层组织：

```
module/
├── routes.py       # 路由层：URL 映射 + 请求分发
├── controller.py   # 控制层：参数校验 + 组装
├── service.py      # 业务层：核心业务逻辑
├── repository.py   # 数据层：数据库查询封装
└── schema.py       # 校验层：输入校验 + 序列化
```

## 演示账号

- 用户名：`admin`
- 密码：`admin123`

## 许可证

MIT License
