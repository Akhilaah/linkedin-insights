from typing import List, Optional
from datetime import datetime

class Page:
    def __init__(
        self,
        page_id: str,
        name: str,
        url: str,
        description: Optional[str],
        industry: Optional[str],
        website: Optional[str],
        followers: Optional[int],
        head_count: Optional[str],
        profile_picture: Optional[str],
        specialities: List[str]
    ):
        self.page_id = page_id
        self.name = name
        self.url = url
        self.description = description
        self.industry = industry
        self.website = website
        self.followers = followers
        self.head_count = head_count
        self.profile_picture = profile_picture
        self.specialities = specialities
        self.created_at = datetime.utcnow()

    def to_dict(self):
        return self.__dict__
