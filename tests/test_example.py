import pytest

from exc_error import MyAnotherThrower
from exc_error.errors import CustomError


def test_my_thrower() -> None:
    with pytest.raises(CustomError) as exc_info:
        MyAnotherThrower("This is a custom error message")
    assert str(exc_info.value) == "This is a custom error message"
