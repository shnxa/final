import time, json
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

LOG_FILE = "requests.log"

class LoggerMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next): 

        start = time.time() 
        response = await call_next(request)


        entry_data = {
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "ip": request.client.host,
            "duration_ms": round((time.time() - start) * 1000),
        }

    
        with open(LOG_FILE, "a") as f:
            f.write(json.dumps(entry_data) + "\n")
        return response