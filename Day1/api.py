from fastapi import FastAPI

from system_info import get_system_info

app = FastAPI(title="Devops Utilities API")

@app.get("/hello")
def hello():
    return {"message": "Hello, World!"}

@app.get("/metrics")
def metrics():
    """
    This API shows the system metrics like CPU, Memory and Disk usage in percentage.
    
    """
    return {"message": get_system_info()}
    