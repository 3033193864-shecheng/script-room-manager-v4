"""自定义异常"""


class BusinessException(Exception):
    """业务异常"""
    def __init__(self, message='操作失败', code=-1):
        self.message = message
        self.code = code
        super().__init__(self.message)


class NotFoundError(BusinessException):
    """资源不存在"""
    def __init__(self, message='资源不存在'):
        super().__init__(message, code=404)


class ValidationError(BusinessException):
    """参数校验失败"""
    def __init__(self, message='参数校验失败'):
        super().__init__(message, code=400)
