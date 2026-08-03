from typing import Any

from fastapi.encoders import jsonable_encoder
from starlette.responses import JSONResponse


def success_response(message: str = "success", data: Any = None):
    content = {
        "code": 200,
        "message": message,
        "data": data
    }
    # 返回成功响应
    return JSONResponse(content = jsonable_encoder(content))