"""
Flask 应用工厂

核心职责：
1. 创建 Flask 实例
2. 加载配置
3. 初始化扩展
4. 注册全部业务蓝图
5. 注册全局错误处理
"""

from flask import Flask, render_template
from app.config import config
from app.common.exceptions import BusinessException


def create_app():
    """创建并配置 Flask 应用实例"""

    # 1. 创建 Flask 实例
    app = Flask(__name__)

    # 2. 加载配置
    app.config.from_object(config)

    # 3. 初始化扩展
    from app.extensions import db
    db.init_app(app)

    # 4. 注册蓝图
    register_blueprints(app)

    # 5. 注册全局错误处理
    register_error_handlers(app)

    # 6. 根路由 — 首页
    @app.route('/')
    def index():
        return '<h1>剧本杀 & 密室门店综合管理系统</h1><p>系统运行正常 ✅</p>'

    # 7. 建表（开发环境自动创建）
    with app.app_context():
        from app.models import (Player, Member, Host, Room, Script, Session,
                                Booking, Team, Schedule, Review, Inventory,
                                Settlement, Point, Statistics)
        db.create_all()

    return app


def register_blueprints(app):
    """注册所有业务模块的蓝图"""

    from app.modules.booking.routes import booking_bp
    app.register_blueprint(booking_bp, url_prefix='/booking')

    from app.modules.carpool.routes import carpool_bp
    app.register_blueprint(carpool_bp, url_prefix='/carpool')

    from app.modules.schedule.routes import schedule_bp
    app.register_blueprint(schedule_bp, url_prefix='/schedule')

    from app.modules.session.routes import session_bp
    app.register_blueprint(session_bp, url_prefix='/session')

    from app.modules.settlement.routes import settlement_bp
    app.register_blueprint(settlement_bp, url_prefix='/settlement')

    from app.modules.review.routes import review_bp
    app.register_blueprint(review_bp, url_prefix='/review')

    from app.modules.member.routes import member_bp
    app.register_blueprint(member_bp, url_prefix='/member')

    from app.modules.statistics.routes import statistics_bp
    app.register_blueprint(statistics_bp, url_prefix='/statistics')

    from app.modules.auth.routes import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    from app.modules.script.routes import script_bp
    app.register_blueprint(script_bp, url_prefix='/script')

    from app.modules.room.routes import room_bp
    app.register_blueprint(room_bp, url_prefix='/room')

    from app.modules.host.routes import host_bp
    app.register_blueprint(host_bp, url_prefix='/host')

    from app.modules.inventory.routes import inventory_bp
    app.register_blueprint(inventory_bp, url_prefix='/inventory')


def register_error_handlers(app):
    """注册全局错误处理器"""

    @app.errorhandler(404)
    def page_not_found(e):
        """
        404 页面不存在错误处理
        
        如果是 AJAX 请求，返回 JSON 格式的错误信息
        否则返回 HTML 页面
        """
        from flask import request
        if request.headers.get('Accept', '').find('application/json') != -1 \
           or request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return {
                'code': 404,
                'message': '页面不存在',
                'data': None
            }, 404
        return render_template('errors/404.html', error=e), 404

    @app.errorhandler(500)
    def internal_server_error(e):
        """
        500 内部服务器错误处理
        
        如果是 AJAX 请求，返回 JSON 格式的错误信息
        否则返回 HTML 页面
        """
        from flask import request
        if request.headers.get('Accept', '').find('application/json') != -1 \
           or request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return {
                'code': 500,
                'message': '服务器内部错误，请稍后重试',
                'data': None
            }, 500
        return render_template('errors/500.html', error=e), 500

    @app.errorhandler(BusinessException)
    def handle_business_exception(e):
        """
        业务异常统一处理
        
        Args:
            e: BusinessException 实例
        """
        from flask import request
        if request.headers.get('Accept', '').find('application/json') != -1 \
           or request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return {
                'code': e.code,
                'message': e.message,
                'data': None
            }, e.code if e.code >= 400 else 400
        
        # 对于非 AJAX 请求，使用 flash 消息提示
        from flask import flash, redirect, url_for
        flash(e.message)
        return redirect(url_for('index'))

    @app.errorhandler(405)
    def method_not_allowed(e):
        """405 方法不允许错误处理"""
        from flask import request
        if request.headers.get('Accept', '').find('application/json') != -1 \
           or request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return {
                'code': 405,
                'message': '请求方法不允许',
                'data': None
            }, 405
        return render_template('errors/405.html', error=e), 405

    @app.errorhandler(403)
    def forbidden(e):
        """403 禁止访问错误处理"""
        from flask import request
        if request.headers.get('Accept', '').find('application/json') != -1 \
           or request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return {
                'code': 403,
                'message': '禁止访问',
                'data': None
            }, 403
        return render_template('errors/403.html', error=e), 403
