import redis
redis_client = redis.Redis(
    host="redis-11479.crce220.us-east-1-4.ec2.cloud.redislabs.com",
    port=11479,
    username="default",
    password="YOUR_PASSWORD",
    decode_responses=True,
    ssl=False  # 🔥 IMPORTANT
)