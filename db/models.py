from datetime import datetime
from xml.dom.minidom import Comment

from sqlalchemy import (String,Text,Integer,ForeignKey,DateTime,Boolean,Table,Column)
from sqlalchemy.orm import Mapped, mapped_column,relationship, DeclarativeBase


class Base(DeclarativeBase):
    pass

post_tags = Table(
    "post_tags",
    Base.metadata,
    Column("post_id", ForeignKey("posts.id", ondelete="CASCADE"), primary_key=True),
    Column("tag_id", ForeignKey("tags.id", ondelete="CASCADE"), primary_key=True),
)



class TimeStampMixin:
    created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
    updated_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow,onupdate=datetime.utcnow)



class User(Base,TimeStampMixin):
    __tablename__ = "users"

    id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    username:Mapped[str]=mapped_column(String(50),unique=True,nullable=False,index=True)
    email:Mapped[str]=mapped_column(String(100),unique=True,nullable=False,index=True)
    hashed_password:Mapped[str]=mapped_column(String(500),nullable=False)

    first_name:Mapped[str | None]=mapped_column(String(50),nullable=True)
    last_name:Mapped[str | None]=mapped_column(String(50),nullable=True)
    bio:Mapped[str | None]=mapped_column(Text,nullable=True)
    image:Mapped[str | None]=mapped_column(String(250),nullable=True)

    is_active:Mapped[bool]=mapped_column(Boolean,default=True)
    is_staff:Mapped[bool]=mapped_column(Boolean,default=True)

    posts:Mapped[list["Post"]]=relationship("Post",back_populates="author",cascade="all, delete")
    comments:Mapped[list["comment"]]=relationship("Comment",back_populates="user",cascade="all,delete")
    likes:Mapped[list["Like"]]=relationship("Like",back_populates="user",cascade="all,delete")

    def __repr__(self):
        return f"<User id={self.id} username={self.username}>"



class Category(Base, TimeStampMixin):
    __tablename__ = 'categories'

    id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    name:Mapped[str]=mapped_column(String(100),unique=True,nullable=False)
    slug:Mapped[str]=mapped_column(String(100),unique=True,nullable=False,index=True)

    posts:Mapped[list["Post"]]=relationship("Post",back_populates="category")

    def __repr__(self):
        return f"<Category id={self.id} name={self.name}>"



class Tag(Base):
    __tablename__ = "tags"

    id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    name:Mapped[str]=mapped_column(String(50),unique=True,nullable=False)
    slug:Mapped[str]=mapped_column(String(70),unique=True,nullable=False)

    posts:Mapped[list["Post"]]=relationship("Post",secondary=post_tags,back_populates="tags")

    def __repr__(self):
        return f"<Tag id={self.id} name={self.name}>"



class Post(Base,TimeStampMixin):
    __tablename__ = "posts"

    id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    title:Mapped[str]=mapped_column(String(250),nullable=False,index=True)
    slug:Mapped[str]=mapped_column(String(150),unique=True,nullable=False,index=True)
    content:Mapped[str]=mapped_column(Text,nullable=False)
    image:Mapped[str | None]=mapped_column(String(250),nullable=True)
    view_count:Mapped[int]=mapped_column(Integer,default=0)
    iis_published:Mapped[bool]=mapped_column(Boolean,default=True)
    author_id:Mapped[int]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"))
    category_id:Mapped[int | None]=mapped_column(ForeignKey("categories.id",ondelete="SET NULL"),nullable=True)
    author:Mapped["User"]=relationship("User",back_populates="posts")
    category:Mapped["Category"]=relationship("Category",back_populates="posts")
    comments:Mapped[list["Comment"]]=relationship("Comment",back_populates="posts",cascade="all,delete")
    likes:Mapped[list["Like"]]=relationship("Like",back_populates="posts",cascade="all,delete")
    tags:Mapped[list["Tag"]]=relationship("Tag",secondary=post_tags,back_populates="posts")

    def __repr__(self):
        return f"<Post id={self.id} title={self.title}>"



class Comment(Base,TimeStampMixin):
    __tablename__ = "comments"

    id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    content:Mapped[str]=mapped_column(Text,nullable=False)
    user_id:Mapped[int]=mapped_column(ForeignKey("user.id",ondelete="CASCADE"))
    post_id:Mapped[int]=mapped_column(ForeignKey("posts.id",ondelete="CASCADE"))
    user:Mapped["User"]=relationship("User",back_populates="comments")
    post:Mapped["Post"]=relationship("Post",back_populates="comments")

    def __repr__(self):
        return f"<Comment id={self.id}>"



class Like(Base):
    __tablename__ = "likes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    post_id: Mapped[int] = mapped_column(ForeignKey("posts.id", ondelete="CASCADE"))

    user: Mapped["User"] = relationship("User", back_populates="likes")
    post: Mapped["Post"] = relationship("Post", back_populates="likes")

    def __repr__(self):
        return f"<Like id={self.id}>"














