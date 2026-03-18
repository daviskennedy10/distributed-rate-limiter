import time
import redis

class RateLimiter:
    def __init__(self, max_requests=5, window_size=60):
        self.max_requests = max_requests
        self.window_size = window_size
        self.redis = redis.Redis(host='localhost', port=6379, decode_responses=True)

    def is_allowed(self, user_id):
        current_time = time.time()
        key = f"rate_limit:{user_id}"

        # Remove old timestamps
        self.redis.zremrangebyscore(key, 0, current_time - self.window_size)

        # Count current requests
        request_count = self.redis.zcard(key)

        if request_count >= self.max_requests:
            return False

        # Add current request timestamp
        self.redis.zadd(key, {str(current_time): current_time})

        self.redis.expire(key, self.window_size)

        return True