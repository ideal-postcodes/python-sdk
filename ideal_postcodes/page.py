"""A list result with the paging fields its envelope carries."""

from __future__ import annotations

from collections.abc import Iterable


def _count(value: object) -> int | None:
    return value if isinstance(value, int) and not isinstance(value, bool) else None


class Page[T](list[T]):
    """A result list with its envelope's paging fields. Each reads None when the API omits it.

    total: results across every page. page: this page, counted from 0. limit: the page size.
    Slicing or concatenating returns a plain list without them.
    """

    total: int | None
    page: int | None
    limit: int | None

    def __init__(
        self, items: Iterable[T] = (), *, total: object = None, page: object = None, limit: object = None
    ) -> None:
        super().__init__(items)
        self.total = _count(total)
        self.page = _count(page)
        self.limit = _count(limit)
