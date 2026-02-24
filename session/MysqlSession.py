from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import sessionmaker
from engine.MysqlEngine import async_engine

AsyncDBSession=sessionmaker(
    bind=async_engine,  # 绑定数据库
    class_=AsyncSession,         # 指定会话类
    expire_on_commit=False,  # 设置会话对象提交后是否自动过期
    autoflush=False  # 可选：禁用自动刷新
)

async def get_session():
    async with AsyncDBSession() as session:
        try:
            yield session
            await session.commit()
        except Exception as e:
            await session.rollback()
        finally:
            await session.close()