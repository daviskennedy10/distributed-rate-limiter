from fastapi import FastAPI
from pydantic import BaseModel
from rate_limiter import RateLimiter

app = FastAPI()

rate_limiter = RateLimiter(max_requests=5, window_size=60)

class RequestData(BaseModel):
    user_id: str

@app.post("/request")
async def handle_request(data: RequestData):  # async now
    allowed = rate_limiter.is_allowed(data.user_id)

    if allowed:
        return {"status": "allowed"}
    else:
        return {"status": "rate_limited"}
