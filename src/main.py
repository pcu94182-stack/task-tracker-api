import os.path
from pathlib import Path

import uvicorn
from fastapi import FastAPI, HTTPException
from starlette.requests import Request
from starlette.responses import JSONResponse

from src.api import users, tasks
from src.api import auth
from src.api import projects

app = FastAPI()


@app.middleware("http")
async def check_locker(request: Request, call_next):
    path = Path(__file__).parent.parent / "maintance.lock"
    if os.path.exists(path):
        return JSONResponse(status_code=503,content={"state":"Сайт на технических работах"})
    else:
        response = await call_next(request)
        return response
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(projects.router)
app.include_router(tasks.router)
if __name__ == '__main__':
    uvicorn.run(app)