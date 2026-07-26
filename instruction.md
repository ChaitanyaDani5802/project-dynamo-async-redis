# Cache Invalidation Issue in User Service

The FastAPI application in `/app` contains a race condition under concurrent requests.

Currently, cache invalidation runs before the database transaction completes. As a result, incoming concurrent read requests read stale data from the database and write it back into Redis.

## Objective
Update `app/cache.py` so that database writes and cache invalidations happen in the correct sequence, ensuring consistent reads across all concurrent requests.