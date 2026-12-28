import json

from fastapi import Request
from fastapi.responses import JSONResponse
from app.core.database import get_session_factory


async def unified_response(request: Request, call_next):
    response = await call_next(request)
    # factory = get_session_factory()
    # async with factory() as sess:
    #     request.state.db = sess
    #     try:
    #         response = await call_next(request)
    #         # 只有成功状态才提交，其余回滚
    #         if 200 <= response.status_code < 300:
    #             await sess.commit()
    #         else:
    #             await sess.rollback()
    #     except Exception:
    #         if sess.is_active:
    #             await sess.rollback()
    #         raise

    print("==== status_code:", response.status_code)
    # print("==== response:", json.loads(response))
    if not request.url.path.startswith("/api/"):
        return response

    if not (200 <= response.status_code < 300):
        return response

    # 204 等无 body 响应也直接放行
    if response.status_code == 204:
        return response

    body = b""
    async for chunk in response.body_iterator:
        body += chunk

    headers = dict(response.headers)
    headers.pop("content-length", None)

    data = json.loads(body) if body else None

    return JSONResponse(
        content={"code": "0", "data": data, "message": "success"},
        status_code=response.status_code,
        headers=headers,
    )


MIDDLEWARE = (unified_response, {})
