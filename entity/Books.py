from sqlalchemy import String, DECIMAL
from sqlalchemy.orm import Mapped, mapped_column

from mysqlbase.MysqlBase import Base


class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, comment="书籍ID")
    bookname: Mapped[str] = mapped_column(String(50), comment="书籍名称")
    author: Mapped[str] = mapped_column(String(50), comment="作者")
    press: Mapped[str] = mapped_column(String(50), comment="出版社")
    price: Mapped[DECIMAL] = mapped_column(DECIMAL(10, 2), comment="价格")