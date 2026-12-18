from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.email import router as email_router
from app.routes.password import router as password_router
from app.routes.mobile import router as mobile_router
from app.routes.username import router as username_router

app = FastAPI(title="Breach & Mobile Info")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(email_router, prefix="/check", tags=["email"])
app.include_router(password_router, prefix="/check", tags=["password"])
app.include_router(mobile_router, prefix="/check", tags=["mobile"])
app.include_router(username_router, prefix="/check", tags=["username"])

@app.get("/")
def root():
    return {"status": "ok"}