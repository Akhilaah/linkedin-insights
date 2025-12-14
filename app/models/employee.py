from datetime import datetime
from typing import Optional

class Employee:
    def __init__(
        self,
        page_id: str,
        name: str,
        designation: Optional[str],
        profile_url: Optional[str]
    ):
        self.page_id = page_id
        self.name = name
        self.designation = designation
        self.profile_url = profile_url
        self.created_at = datetime.utcnow()

    def to_dict(self):
        return self.__dict__
