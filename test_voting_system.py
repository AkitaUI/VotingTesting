import unittest
from Voting import VotingSystem

class TestVotingSystem(unittest.TestCase):

    def setUp(self):
        self.system = VotingSystem()
        self.poll_id = self.system.create_poll(
            "Ваш любимый цвет?",
            ["Красный", "Синий", "Зелёный"]
        )
    # --- Тест корректного подсчёта голосов ---
    def test_vote_counting(self):
        self.system.vote(self.poll_id, "Красный")
        self.system.vote(self.poll_id, "Красный")
        self.system.vote(self.poll_id, "Синий")

        results = self.system.count_votes(self.poll_id)
        self.assertEqual(results["Красный"], 2)
        self.assertEqual(results["Синий"], 1)
        self.assertEqual(results["Зелёный"], 0)
    # --- Тест: голосование в несуществующем голосовании ---
    def test_vote_invalid_poll(self):
        with self.assertRaises(ValueError) as context:
            self.system.vote(999, "Красный")
        self.assertIn("Голосование не найдено", str(context.exception))
    # --- Тест: голос за несуществующий вариант ---
    def test_vote_invalid_option(self):
        with self.assertRaises(ValueError) as context:
            self.system.vote(self.poll_id, "Жёлтый")
        self.assertIn("Такого варианта нет", str(context.exception))
    # --- Тест: создание голосования с недостаточным количеством вариантов ---
    def test_create_poll_with_one_option(self):
        with self.assertRaises(ValueError) as context:
            self.system.create_poll("Любите Python?", ["Да"])
        self.assertIn("Необходимо минимум два варианта", str(context.exception))
    # --- Тест: подсчёт голосов для несуществующего голосования ---
    def test_count_votes_invalid_poll(self):
        with self.assertRaises(ValueError):
            self.system.count_votes(1234)


if __name__ == '__main__':
    unittest.main()
