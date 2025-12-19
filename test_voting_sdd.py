# test_voting_sdd.py

import json
import re
import pytest
from Voting import VotingSystem


def load_scenarios(path="voting_sdd.json"):
    """Загружает сценарии из JSON."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["scenarios"]


@pytest.mark.parametrize("scenario", load_scenarios())
def test_voting_sdd_scenarios(scenario):
    system = VotingSystem()
    for condition in scenario.get("given", []):
        if "Создано голосование" in condition:
            question_part = condition.split("'")[1]
            options_part = condition.split("вариантами")[1]
            options = [opt.strip(" '") for opt in options_part.split(",")]
            system.create_poll(question_part, options)
    action = scenario["when"]
    try:
        if "голосуют за" in action:
            # Извлекаем все слова в кавычках
            quoted = re.findall(r"'([^']+)'", action)
            # Последний элемент — это вариант ("Синий")
            *users, option = quoted
            for user in users:
                system.vote(list(system.polls.keys())[0], option)
        elif "голосует за" in action:
            quoted = re.findall(r"'([^']+)'", action)
            user, option = quoted
            system.vote(list(system.polls.keys())[0], option)
    except ValueError as e:
        caught_error = str(e)
    else:
        caught_error = None
    for expected in scenario.get("then", []):
        if "получает" in expected:
            parts = expected.split("'")
            option = parts[1]
            expected_votes = int(expected.split()[-2])
            results = system.count_votes(list(system.polls.keys())[0])
            assert results[option] == expected_votes, (
                f"Ожидалось {expected_votes} голосов за {option}, "
                f"но получено {results[option]}"
            )
        elif "ошибку" in expected:
            expected_error = expected.split("'")[1]
            assert caught_error is not None, "Ошибка не была вызвана"
            assert expected_error in caught_error, (
                f"Ожидалось сообщение '{expected_error}', "
                f"но получено '{caught_error}'"
            )
