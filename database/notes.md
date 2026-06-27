# 数据库设计说明

## 概述

本项目使用 **SQLite** 作为数据库引擎，通过 **Flask-SQLAlchemy** ORM 进行数据访问。
共 14 张数据表，覆盖门店运营全流程：剧本管理、场次调度、预约拼车、排班、结算、评价、库存、积分和营收统计。

## 表结构一览

| 序号 | 表名 | 说明 | 关键外键 |
|------|------|------|----------|
| 1 | player | 玩家（非会员顾客） | - |
| 2 | member | 会员（充值消费顾客） | - |
| 3 | host | DM/主持人 | - |
| 4 | room | 游戏房间 | - |
| 5 | script | 剧本/密室主题 | - |
| 6 | session | 游戏场次 | → script, room, host |
| 7 | booking | 预约记录 | → session, player, member, team |
| 8 | team | 拼车队伍 | → session |
| 9 | schedule | DM排班 | → host, room |
| 10 | review | 顾客评价 | → session |
| 11 | inventory | 道具库存 | → script |
| 12 | settlement | 离场结算 | → session |
| 13 | point | 积分流水 | → member |
| 14 | statistics | 日营收统计 | - |

## 核心业务流程

```
创建剧本 → 安排场次(script+room+host) → 玩家预约/拼车 → 开场 → 游戏进行 → 结算离场 → 评价
                                                                    ↓
                                                              营收统计(日汇总)
```

## ER 关系

- **session** 是核心枢纽表，关联剧本、房间、DM 三个维度
- **booking** 通过 player_id / member_id / team_id 三种方式预约，支持散客、会员和拼车
- **team** 挂在 session 下，一个场次可有多个拼车队
- **settlement** 只在场次结束后生成，一个场次一条结算
- **point** 是积分流水表，每笔变动一条记录
- **statistics** 是日汇总表，由系统定时任务或手动触发生成

## 文件说明

| 文件 | 用途 |
|------|------|
| `schema.sql` | 建表 DDL（含索引），SQLite 语法 |
| `seed.sql` | 测试种子数据，可直接导入 |
| `er/` | ER 图（与 uml/source/ 中的 ER 图对应） |

## 使用方式

### 方式一：Python 脚本初始化（推荐）

```bash
cd backend
python scripts/init_db.py
```

此脚本会自动建表并插入种子数据，生成的数据库文件位于 `backend/instance/script_room.db`。

### 方式二：SQL 手动导入

```bash
cd backend
mkdir -p instance
sqlite3 instance/script_room.db < ../database/schema.sql
sqlite3 instance/script_room.db < ../database/seed.sql
```

## 索引策略

为以下高频查询字段建立了索引：

- 手机号（player.phone, member.phone）— 登录/查询
- 状态字段（host.status, room.status, session.status）— 列表筛选
- 外键关联（session.script_id, session.room_id 等）— JOIN 查询
- 日期字段（schedule.work_date, statistics.stat_date）— 范围查询
