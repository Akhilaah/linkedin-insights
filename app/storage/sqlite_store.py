from sqlalchemy.orm import Session  # type: ignore
from app.db.sqlite import SessionLocal
from app.db.models import Page, Post, Employee, Follower


class SQLiteStore:
    def __init__(self):
        pass

    def _get_db(self) -> Session:
        return SessionLocal()

    # ---------- Pages ----------
    def save_page(self, page: dict):
        db = self._get_db()
        obj = Page(
            page_id=page["page_id"],
            name=page.get("name"),
            url=page.get("url"),
            description=page.get("description"),
            industry=page.get("industry"),
        )
        db.merge(obj)
        db.commit()
        db.close()

    def get_page(self, page_id: str):
        db = self._get_db()
        page = db.query(Page).filter(Page.page_id == page_id).first()
        db.close()
        return page.to_dict() if page else None

    def list_pages(self, name=None, industry=None, skip=0, limit=10):
        db = self._get_db()
        query = db.query(Page)

        if name:
            query = query.filter(Page.name.ilike(f"%{name}%"))
        if industry:
            query = query.filter(Page.industry.ilike(f"%{industry}%"))

        pages = query.offset(skip).limit(limit).all()
        db.close()
        return [p.to_dict() for p in pages]

    # ---------- Posts ----------
    def save_posts(self, posts: list):
        db = self._get_db()
        for post in posts:
            db.merge(Post(**post))
        db.commit()
        db.close()

    def get_posts(self, page_id, skip=0, limit=10):
        db = self._get_db()
        posts = (
            db.query(Post)
            .filter(Post.page_id == page_id)
            .offset(skip)
            .limit(limit)
            .all()
        )
        db.close()
        return [p.to_dict() for p in posts]

    # ---------- Employees ----------
    def save_employees(self, employees: list):
        db = self._get_db()
        for emp in employees:
            db.merge(Employee(**emp))
        db.commit()
        db.close()

    def get_employees(self, page_id, skip=0, limit=20):
        db = self._get_db()
        employees = (
            db.query(Employee)
            .filter(Employee.page_id == page_id)
            .offset(skip)
            .limit(limit)
            .all()
        )
        db.close()
        return [e.to_dict() for e in employees]

    # ---------- Followers ----------
    def save_followers(self, followers: list):
        db = self._get_db()
        for f in followers:
            db.merge(Follower(**f))
        db.commit()
        db.close()

    def get_followers(self, page_id, skip=0, limit=10):
        db = self._get_db()
        followers = (
            db.query(Follower)
            .filter(Follower.page_id == page_id)
            .offset(skip)
            .limit(limit)
            .all()
        )
        db.close()
        return [f.to_dict() for f in followers]
