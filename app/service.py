from .models import UserProgress
from .repository import ProgressRepository

class GamificationService:
    def __init__(self, repository: ProgressRepository, xp_per_lesson: int = 10):
        self.repository = repository
        self.xp_per_lesson = xp_per_lesson

    def complete_lesson(self, username: str, lesson_name: str, day_number: int) -> UserProgress:
        if not username or not username.strip():
            raise ValueError("Nama pengguna tidak boleh kosong.")
        if not lesson_name or not lesson_name.strip():
            raise ValueError("Nama materi tidak boleh kosong.")
        if day_number < 1:
            raise ValueError("Nomor hari harus minimal 1.")

        progress = self.repository.get(username) or UserProgress(username=username)

        if progress.last_day == 0:
            progress.streak = 1
        elif day_number == progress.last_day + 1:
            progress.streak += 1
        elif day_number > progress.last_day + 1:
            progress.streak = 1

        progress.last_day = day_number
        progress.xp += self.xp_per_lesson

        self.repository.save(progress)
        return progress
