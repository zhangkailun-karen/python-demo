import inspect
from typing import Any, cast

from fastapi import FastAPI

from app.core.middleware import response, process_time, cors

MIDDLEWARES = [response.MIDDLEWARE, process_time.MIDDLEWARE, cors.MIDDLEWARE]


def register_middleware(app: FastAPI) -> None:
    for callable_obj, kwargs in MIDDLEWARES:
        if inspect.isclass(callable_obj):
            app.add_middleware(cast(Any, callable_obj), **kwargs)
        else:
            app.middleware("http")(callable_obj)
