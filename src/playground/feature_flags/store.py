"""In-memory flag storage with a lock for concurrent readers."""
from __future__ import annotations

from threading import RLock
from typing import Iterable

from .errors import FlagNotFound
from .models import Flag


class FlagStore:
    """Small thread-safe store; callers can swap it for a database later."""

    def __init__(self, flags: Iterable[Flag] = ()) -> None:
        self._flags: dict[str, Flag] = {}
        self._lock = RLock()
        for flag in flags:
            self.put(flag)

    def put(self, flag: Flag) -> None:
        flag.validate()
        with self._lock:
            self._flags[flag.key] = flag

    def get(self, key: str) -> Flag:
        with self._lock:
            try:
                return self._flags[key]
            except KeyError:
                raise FlagNotFound(key) from None

    def delete(self, key: str) -> None:
        with self._lock:
            if key not in self._flags:
                raise FlagNotFound(key)
            del self._flags[key]

    def snapshot(self) -> tuple[Flag, ...]:
        with self._lock:
            return tuple(self._flags[key] for key in sorted(self._flags))
