from datetime import datetime
from typing import Optional

class Post:
    def __init__(
        self,
        page_id: str,
        content: str,
        likes: int,
        comments_count: int,
        posted_at: Optional[datetime]
    ):
        self.page_id = page_id
        self.content = content
        self.likes = likes
        self.comments_count = comments_count
        self.posted_at = posted_at
        self.created_at = datetime.utcnow()

    def to_dict(self):
        return self.__dict__
