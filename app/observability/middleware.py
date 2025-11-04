import time
from fastapi import Request
from starlette.responses import Response

# Базовый middleware, меряет время запроса
# Сюда легко встанут логи/метрики/трейсинг впоследствие
async def timing_middleware(request: Request, call_next):
    start = time.perf_counter()
    response: Response = await call_next(request)
    duration_ms = (time.perf_counter() - start) * 1000
    response.headers['X-Process-Time-ms'] = f"{duration_ms:.2f}"
    return response
