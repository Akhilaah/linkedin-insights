from abc import ABC, abstractmethod

class StorageBase(ABC):

    @abstractmethod
    def get_page(self, page_id: str):
        pass

    @abstractmethod
    def save_page(self, page: dict):
        pass

    @abstractmethod
    def get_posts(self, page_id: str, skip: int, limit: int):
        pass

    @abstractmethod
    def get_employees(self, page_id: str, skip: int, limit: int):
        pass
