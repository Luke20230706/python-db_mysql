"""
docker exec -it mysql mysql -u root -p123456
CREATE DATABASE IF NOT EXISTS fastapidb CHARACTER SET utf8;
***ORM需要安装：pip install sqlalchemy[asyncio]  aiomysql***
"""
from sqlalchemy.ext.asyncio import create_async_engine

# 创建数据库异步引擎:-- 登录MySQL
ASYNC_DATABASE_URL = "mysql+aiomysql://root:123456@127.0.0.1:3306/fastapidb?charset=utf8"
async_engine = create_async_engine(
    ASYNC_DATABASE_URL,
    echo=True,
    pool_size=20,
    max_overflow=10,
    pool_recycle=3600,
    pool_pre_ping=True,
)