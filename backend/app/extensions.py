"""
第三方扩展初始化

原则：在这里创建扩展实例（但不初始化），
在 app/__init__.py 的 create_app() 中调用 db.init_app(app) 完成绑定。

这样做是为了避免循环引用：
- models 需要引用 db
- __init__.py 需要引用 models
- 如果 db 定义在 __init__.py 里就会循环
"""

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
