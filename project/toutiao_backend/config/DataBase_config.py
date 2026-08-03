from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

#数据库URL
ASYNC_DATABASE_URL = "mysql+aiomysql://root:123456@localhost:3306/news_app?charset=utf8mb4"

#创建异步引擎
async_engine = create_async_engine(
    ASYNC_DATABASE_URL,
    pool_size=10,          # 连接池大小
    max_overflow=20,       # 超出连接池允许的最大连接数
    pool_recycle=3600,     # 连接回收时间（秒），避免 MySQL 超时断开
    echo=True             # 是否打印 SQL 日志，开发时可设为 True
)

#创建会话工厂
AsyncSessionLocal = async_sessionmaker(async_engine,class_=AsyncSession,expire_on_commit=False)

#依赖项，用于获取数据库会话
async def get_db():
    async with AsyncSessionLocal() as session:
        async with session.begin():
            yield session