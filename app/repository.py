from abc import ABC, abstractmethod
from typing import Optional
from .models import UserProgress

class ProgressRepository(ABC):
    @abstractmethod
    def get(self, username: str) -> Optional[UserProgress]:
        pass

    @abstractmethod
    def save(self, progress: UserProgress) -> None:
        pass

class InMemoryProgressRepository(ProgressRepository):
    def __init__(self):
        self._data = {}

    def get(self, username: str) -> Optional[UserProgress]:
        return self._data.get(username)

    def save(self, progress: UserProgress) -> None:
        self._data[progress.username] = progress
