# 定义模型- 用户实体类
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from mysqlbase.MysqlBase import Base


class Users(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, comment="用户ID")
    username: Mapped[str] = mapped_column(String(50), comment="用户名")
    password: Mapped[str] = mapped_column(String(100), comment="密码")
    phone: Mapped[str] = mapped_column(String(11), comment="手机号")
    email: Mapped[str] = mapped_column(String(500), comment="邮箱")
