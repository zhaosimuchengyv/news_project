from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config.DataBase_config import async_engine
from routers import news, users, favorite, history, ai_chat
from utils.Exception import register_exception_handler


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("✅ 数据库表已检查/创建（已有表则跳过）")
    yield
    # 关闭时：释放连接池
    await async_engine.dispose()
    print("🛑 数据库连接池已关闭")

app = FastAPI(lifespan=lifespan)
# 注册异常处理函数
register_exception_handler(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
#挂载routers
app.include_router(news.router)
app.include_router(users.router)
app.include_router(favorite.router)
app.include_router(history.router)
app.include_router(ai_chat.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
