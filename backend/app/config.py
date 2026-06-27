"""
全局配置文件

开发环境直接使用 DevelopmentConfig 即可。
如果将来部署到服务器，新增一个 ProductionConfig 类覆盖关键配置。
"""

import os

# 项目根目录：backend/  (config.py 在 app/ 下，所以向上一层)
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


class DevelopmentConfig:
    """开发环境配置"""

    # Flask 密钥（用于 session 加密等），正式环境必须更换
    SECRET_KEY = 'dev-secret-key-change-in-production'

    # SQLite 数据库文件路径
    # 文件会生成在 backend/instance/script_room.db
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASE_DIR, 'instance', 'script_room.db')

    # 关闭 SQLAlchemy 修改追踪（节省内存，避免警告）
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # 调试模式
    DEBUG = True


# 当前使用的配置（后续可扩展为从环境变量切换）
config = DevelopmentConfig
