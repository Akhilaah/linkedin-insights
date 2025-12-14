from sqlalchemy import Column, String, Integer, ForeignKey #type: ignore
from sqlalchemy.orm import declarative_base #type: ignore

Base = declarative_base()
class Page(Base):
    __tablename__ = "pages"

    page_id = Column(String, primary_key=True, index=True)
    name = Column(String)
    url = Column(String)
    description = Column(String)
    industry = Column(String)

    def to_dict(self):
        return {
            "page_id": self.page_id,
            "name": self.name,
            "url": self.url,
            "description": self.description,
            "industry": self.industry,
        }
class Post(Base):
    __tablename__ = "posts"

    post_id = Column(String, primary_key=True)
    page_id = Column(String, ForeignKey("pages.page_id"))
    content = Column(String)
    likes = Column(Integer)

    def to_dict(self):
        return {
            "post_id": self.post_id,
            "page_id": self.page_id,
            "content": self.content,
            "likes": self.likes,
        }
class Employee(Base):
    __tablename__ = "employees"

    employee_id = Column(String, primary_key=True)
    page_id = Column(String, ForeignKey("pages.page_id"))
    name = Column(String)
    title = Column(String)
   

    def to_dict(self):
        return {
            "employee_id": self.employee_id,
            "page_id": self.page_id,
            "name": self.name,
            "title": self.title,
            
        }
class Follower(Base):
    __tablename__ = "followers"

    follower_id = Column(String, primary_key=True)
    page_id = Column(String, ForeignKey("pages.page_id"))
    name = Column(String)

    def to_dict(self):
        return {
            "follower_id": self.follower_id,
            "page_id": self.page_id,
            "name": self.name,
        }
