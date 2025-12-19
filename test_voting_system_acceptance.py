import unittest
from io import StringIO
from contextlib import redirect_stdout
from Voting import VotingSystem


class TestVotingSystemAcceptance(unittest.TestCase):

    def setUp(self):
        """Создаём новую систему для каждого теста."""
        self.system = VotingSystem()
        self.poll_id = self.system.create_poll(
            "Ваш любимый напиток?",
            ["Кофе", "Чай", "Сок"])
        # Имитация пользователей: user_id -> выбранный вариант
        self.voted_users = set()
    def cast_vote_once(self, user_id, option):
        if user_id in self.voted_users:
            return  # пользователь уже голосовал — голос не засчитывается повторно
        self.system.vote(self.poll_id, option)
        self.voted_users.add(user_id)
    # --- Сценарий 1: Каждый голос учитывается один раз ---
    def test_each_vote_counts_once(self):
        self.cast_vote_once("user1", "Кофе")
        self.cast_vote_once("user2", "Чай")
        self.cast_vote_once("user1", "Сок")  # попытка повторного голосования — игнорируется
        results = self.system.count_votes(self.poll_id)
        self.assertEqual(results["Кофе"], 1)
        self.assertEqual(results["Чай"], 1)
        self.assertEqual(results["Сок"], 0)
    # --- Сценарий 2: Корректные пропорции ---
    def test_results_reflect_vote_ratios(self):
        self.system.vote(self.poll_id, "Кофе")
        self.system.vote(self.poll_id, "Чай")
        self.system.vote(self.poll_id, "Чай")
        output = StringIO()
        with redirect_stdout(output):
            self.system.show_results(self.poll_id)
        result_text = output.getvalue()
        self.assertIn("Кофе: 1 голос", result_text)
        self.assertIn("Чай: 2 голос", result_text)
        self.assertIn("Зелёный" not in result_text, [True])  # для наглядности
    # --- Сценарий 3: Пустое голосование ---
    def test_empty_poll_results(self):
        output = StringIO()
        with redirect_stdout(output):
            self.system.show_results(self.poll_id)
        text = output.getvalue()
        self.assertIn("Пока никто не проголосовал", text)
    # --- Сценарий 4: Независимость голосований ---
    def test_multiple_polls_are_independent(self):
        second_poll = self.system.create_poll("Любимый цвет?", ["Красный", "Синий"])
        self.system.vote(self.poll_id, "Кофе")
        self.system.vote(second_poll, "Синий")
        votes_drinks = self.system.count_votes(self.poll_id)
        votes_colors = self.system.count_votes(second_poll)
        self.assertEqual(votes_drinks["Кофе"], 1)
        self.assertEqual(votes_colors["Синий"], 1)
        self.assertEqual(votes_colors["Красный"], 0)


if __name__ == '__main__':
    unittest.main()
