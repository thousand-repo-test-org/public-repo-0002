"""Function-level memoization on top of TTLCache."""

import functools

from .cache import TTLCache


def memoize(ttl: float = 300.0, max_size: int = 256):
    cache = TTLCache(max_size=max_size, default_ttl=ttl)

    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            key = (args, tuple(sorted(kwargs.items())))
            return cache.get_or_load(key, lambda: fn(*args, **kwargs))

        wrapper.cache = cache
        return wrapper

    return decorator
