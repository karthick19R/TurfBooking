import time
from fastapi import Request

async def logger_middleware(request: Request, call_next):
    print(f"started the request flow : {request.method} {request.url.path}")
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
    duration_ms = int(duration * 1000)
    print(
        f"{request.method} {request.url.path} | "
        f"status={response.status_code} | "
        f"{duration_ms}ms"
    )
    return response
