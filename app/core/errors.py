class AppError(Exception):
    def __init__(self, message: str = ""):
        self.message = message
        super().__init__(self.message)


class ConflictError(AppError):
    pass


class UnauthorizedError(AppError):
    pass


class ForbiddenError(AppError):
    pass


class NotFoundError(AppError):
    pass


class ExternalServiceError(AppError):
    pass
