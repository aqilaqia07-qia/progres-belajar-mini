from app.repository import InMemoryProgressRepository
from app.service import GamificationService

def main():
    repo = InMemoryProgressRepository()
    service = GamificationService(repository=repo, xp_per_lesson=15)

    p1 = service.complete_lesson("Aqila", "Iqro 1", day_number=1)
    print(f"Hari 1 -> {p1.username}: {p1.xp} XP, Streak: {p1.streak} hari")

    p2 = service.complete_lesson("Aqila", "Tajwid Dasar", day_number=2)
    print(f"Hari 2 -> {p2.username}: {p2.xp} XP, Streak: {p2.streak} hari")

if __name__ == "__main__":
    main()
