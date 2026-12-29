"""Bounded checks of the original parser's integer validation."""

from campus_events.event_input import SQLITE_MAX_INTEGER, _integer
from campus_events.event_models import EventError


def valid_capacity(value: int) -> int:
    """
    pre: 1 <= value <= SQLITE_MAX_INTEGER
    post: __return__ == value
    """
    return _integer(value, "capacity", minimum=1)


def valid_price(value: int) -> int:
    """
    pre: 0 <= value <= SQLITE_MAX_INTEGER
    post: __return__ == value
    """
    return _integer(value, "price_cents", minimum=0)


def invalid_capacity_rejected(value: int) -> bool:
    """
    pre: value < 1 or value > SQLITE_MAX_INTEGER
    post: __return__
    """
    try:
        _integer(value, "capacity", minimum=1)
    except EventError:
        return True
    return False
