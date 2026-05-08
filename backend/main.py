from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config.database import engine, Base
from .auth import auth_router

# 创建数据库表
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Case Generate Platform API", version="1.0.0")

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该设置具体的前端域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(auth_router)

@app.get("/")
def root():
    return {"message": "Welcome to AI Case Generate Platform API"}