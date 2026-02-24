from fastapi import FastAPI, Depends
from sqlalchemy import select
import uvicorn
from contextlib import asynccontextmanager
from engine.MysqlEngine import async_engine
from entity.Books import Book
from mysqlbase.MysqlBase import Base
from session.MysqlSession import get_session


# 获取链接池；开启事务；执行ORM操作
async def create_tables():
    async with async_engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时执行的逻辑
    await create_tables()
    yield
    # 关闭时执行的逻辑（可选）


app = FastAPI(lifespan=lifespan)

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/book/getbooks")
async def get_books(db_session=Depends(get_session)):
    books = await db_session.execute(select(Book))
    return books.scalars().all()


# 在文件末尾添加
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
