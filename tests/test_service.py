import unittest
from app.repository import InMemoryProgressRepository
from app.service import GamificationService

class TestGamificationService(unittest.TestCase):
    def setUp(self):
        self.repo = InMemoryProgressRepository()
        self.service = GamificationService(repository=self.repo, xp_per_lesson=10)

    def test_complete_lesson_adds_xp(self):
        result = self.service.complete_lesson("Aqila", "Iqro 1", day_number=1)
        self.assertEqual(result.xp, 10)
        self.assertEqual(result.streak, 1)

    def test_consecutive_days_increase_streak(self):
        self.service.complete_lesson("Aqila", "Iqro 1", day_number=1)
        result = self.service.complete_lesson("Aqila", "Iqro 2", day_number=2)
        self.assertEqual(result.xp, 20)
        self.assertEqual(result.streak, 2)

    def test_skipped_day_resets_streak(self):
        self.service.complete_lesson("Aqila", "Iqro 1", day_number=1)
        self.service.complete_lesson("Aqila", "Iqro 2", day_number=2)
        result = self.service.complete_lesson("Aqila", "Tajwid 1", day_number=5)
        self.assertEqual(result.xp, 30)
        self.assertEqual(result.streak, 1)

    def test_invalid_input_raises_error(self):
        with self.assertRaises(ValueError):
            self.service.complete_lesson("", "Iqro 1", day_number=1)

if __name__ == "__main__":
    unittest.main()
