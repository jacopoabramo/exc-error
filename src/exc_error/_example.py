from mypy_extensions import trait

from exc_error.errors import CustomError


@trait
class MyThrower:
    def __init__(self, message: str) -> None:
        self.message = message
        raise CustomError(message)


class MyAnotherThrower(MyThrower):
    def __init__(self, message: str) -> None:
        super().__init__(message)
