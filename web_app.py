import uvicorn
import app.routes.user
import app.routes.dashboard.users

from fastapi import FastAPI


fapp = FastAPI()
fapp.include_router(app.routes.user.api_router, prefix='/api/user', tags=['Auth', 'User'])
fapp.include_router(app.routes.dashboard.users.api_router, prefix='/api/dashboard/users', tags=['Dashboard', 'Users'])


if __name__ == '__main__':
    uvicorn.run("web_app:fapp", host="0.0.0.0", port=8000, loop="uvloop", reload=True)
