from dataclasses import dataclass

@dataclass
class UserProgress:
    username: str
    xp: int = 0
    streak: int = 0
    last_day: int = 0
