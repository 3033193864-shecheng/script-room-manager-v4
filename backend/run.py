"""
剧本杀 & 密室门店综合管理系统 - 启动入口

使用方式:
    cd backend
    python run.py

访问地址:
    http://localhost:5000
"""

from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
