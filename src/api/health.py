import time
START_TIME = time.time()

def health_status():
    return {
        "status": "ok",
        "uptime_sec": int(time.time() - START_TIME)
    }