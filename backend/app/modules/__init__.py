"""
业务模块包

本系统包含以下业务模块：

1. auth - 用户认证模块
   - 登录/登出功能
   
2. host - DM/主持人管理模块
   - DM的增删改查、状态切换
   
3. room - 房间管理模块
   - 游戏房间的增删改查、状态切换
   
4. script - 剧本管理模块
   - 剧本/密室主题的增删改查
   
5. member - 会员管理模块
   - 会员的增删改查、充值、积分管理
   
6. booking - 预约管理模块
   - 预约创建、签到、取消
   
7. session - 场次运营模块
   - 场次创建、开场、结束
   
8. schedule - 排班管理模块
   - DM排班的创建、签到、完成
   
9. carpool - 拼车组队模块
   - 发起拼车、加入拼车、满员处理
   
10. settlement - 结算管理模块
    - 离场结算、积分计算
    
11. review - 评价管理模块
    - 顾客评价的提交和查询
    
12. inventory - 库存管理模块
    - 剧本道具库存的增删改查
    
13. statistics - 营收统计模块
    - 营收数据分析、报表

每个模块遵循 MVC 架构：
- repository.py - 数据访问层
- service.py - 业务逻辑层  
- controller.py - 控制层
- schema.py - 数据校验/序列化
- routes.py - 路由层（已存在）
"""

# 导入所有模块以确保蓝图正确注册
__all__ = [
    'auth',
    'host',
    'room',
    'script',
    'member',
    'booking',
    'session',
    'schedule',
    'carpool',
    'settlement',
    'review',
    'inventory',
    'statistics',
]
