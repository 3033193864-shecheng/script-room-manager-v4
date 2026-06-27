# 剧本杀 & 密室门店综合管理系统 - 后端

## 技术栈

- **框架**: Flask 3.x
- **ORM**: Flask-SQLAlchemy 3.x
- **数据库**: SQLite（开发环境）
- **Python**: 3.10+

无额外第三方依赖，纯 Flask + SQLAlchemy 标准组合。

## 项目结构

```
backend/
├── app/
│   ├── __init__.py          # Flask 应用工厂（create_app）
│   ├── config.py            # 全局配置
│   ├── extensions.py        # 扩展初始化（db 等）
│   ├── common/              # 公共组件
│   │   ├── constants.py     # 常量定义
│   │   ├── exceptions.py    # 自定义异常（BusinessException/NotFoundError/ValidationError）
│   │   ├── response.py      # 统一响应格式
│   │   └── utils.py         # 工具函数
│   ├── models/              # 数据模型（14个）
│   │   ├── base.py          # BaseMixin（id/created_at/updated_at + save/delete）
│   │   ├── player.py        # 玩家
│   │   ├── member.py        # 会员
│   │   ├── host.py          # DM/主持人
│   │   ├── room.py          # 房间
│   │   ├── script.py        # 剧本
│   │   ├── session.py       # 场次
│   │   ├── booking.py       # 预约
│   │   ├── team.py          # 拼车
│   │   ├── schedule.py      # 排班
│   │   ├── review.py        # 评价
│   │   ├── inventory.py     # 库存
│   │   ├── settlement.py    # 结算
│   │   ├── point.py         # 积分流水
│   │   └── statistics.py    # 营收统计
│   ├── modules/             # 业务模块（MVC四层）
│   │   ├── auth/            # 认证
│   │   ├── booking/         # 预约管理
│   │   ├── carpool/         # 拼车管理
│   │   ├── host/            # DM管理
│   │   ├── inventory/       # 库存管理
│   │   ├── member/          # 会员管理
│   │   ├── review/          # 评价管理
│   │   ├── room/            # 房间管理
│   │   ├── schedule/        # 排班管理
│   │   ├── script/          # 剧本管理
│   │   ├── session/         # 场次管理
│   │   ├── settlement/      # 结算管理
│   │   └── statistics/      # 营收统计
│   └── routes.py            # 原始路由（Jinja2模板渲染）
├── templates/               # Jinja2 模板
├── scripts/
│   ├── init_db.py           # 初始化数据库 + 种子数据
│   ├── generate_mock_data.py # 生成大量模拟数据
│   └── export_report_assets.py # 导出报告素材
├── tests/
│   ├── conftest.py          # 测试夹具
│   ├── test_models.py       # 模型单元测试（14个模型）
│   └── test_routes.py       # 路由集成测试
├── run.py                   # 启动入口
└── instance/                # SQLite 数据库文件目录
```

## 每个模块的 MVC 四层

| 层 | 文件 | 职责 |
|----|------|------|
| Repository | `repository.py` | 数据访问，封装 SQLAlchemy 查询 |
| Service | `service.py` | 业务逻辑，调用 Repository |
| Controller | `controller.py` | 请求处理，调用 Service 返回响应 |
| Schema | `schema.py` | 参数校验与序列化规则 |
| Routes | `routes.py` | URL 路由注册（Blueprint） |

## 快速开始

```bash
# 安装依赖
pip install Flask Flask-SQLAlchemy

# 初始化数据库（建表+种子数据）
python scripts/init_db.py

# 启动服务
python run.py
```

服务启动后访问 http://localhost:5000

## API 接口

所有模块的 RESTful API 挂载在 `/api/` 前缀下，例如：

| 模块 | 路由前缀 | 说明 |
|------|----------|------|
| auth | `/api/auth` | 登录认证 |
| script | `/api/scripts` | 剧本 CRUD |
| room | `/api/rooms` | 房间 CRUD |
| host | `/api/hosts` | DM 管理 |
| session | `/api/sessions` | 场次管理 |
| booking | `/api/bookings` | 预约管理 |
| carpool | `/api/carpools` | 拼车管理 |
| schedule | `/api/schedules` | 排班管理 |
| settlement | `/api/settlements` | 结算管理 |
| review | `/api/reviews` | 评价管理 |
| member | `/api/members` | 会员管理 |
| inventory | `/api/inventories` | 库存管理 |
| statistics | `/api/statistics` | 营收统计 |

## 全局错误处理

- `404` → 资源不存在
- `500` → 服务器内部错误
- `BusinessException` → 业务异常（含自定义 code 和 message）
- `NotFoundError` → 资源不存在（code=404）
- `ValidationError` → 参数校验失败（code=400）

所有错误统一返回 JSON 格式：`{"code": xxx, "message": "xxx", "data": null}`

## 测试

```bash
# 运行全部测试
python -m pytest tests/ -v

# 仅运行模型测试
python -m pytest tests/test_models.py -v

# 仅运行路由测试
python -m pytest tests/test_routes.py -v
```

## 数据库

详见 `../database/notes.md`，包含完整的表结构说明和 ER 关系。
