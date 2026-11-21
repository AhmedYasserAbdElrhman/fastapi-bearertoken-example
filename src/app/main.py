from fastapi import FastAPI, Depends
from app.auth.router import router as auth_router
from app.auth.dependencies import verify_api_key

app = FastAPI(dependencies=[Depends(verify_api_key)])
app.include_router(auth_router)
