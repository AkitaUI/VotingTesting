from behave import given, when, then
from Voting import VotingSystem

@given('голосование "{question}" с вариантами {options}')
@given('активное голосование "{question}" с вариантами {options}')
def step_create_poll(context, question, options):
    """Создаёт новое голосование с указанными вариантами."""
    context.system = VotingSystem()
    clean_options = [opt.strip().strip('"') for opt in options.split(',')]
    context.poll_id = context.system.create_poll(question, clean_options)


@when('участник "{user}" голосует за "{option}"')
def step_user_votes(context, user, option):
    try:
        context.system.vote(context.poll_id, option)
        context.vote_error = None
    except ValueError as e:
        context.vote_error = str(e)

@then('в результатах у варианта "{option}" должен быть {count:d} голос')
def step_check_vote_count(context, option, count):
    results = context.system.count_votes(context.poll_id)
    assert option in results, f'Вариант "{option}" отсутствует в голосовании'
    assert results[option] == count, (
        f'Ожидалось {count} голос(ов) за "{option}", '
        f'но получено {results[option]}'
    )


@then('система должна выдать ошибку "{message}"')
def step_check_error_message(context, message):
    assert context.vote_error is not None, "Ошибка не была вызвана"
    assert message in context.vote_error, (
        f'Ожидалось сообщение "{message}", '
        f'но получено "{context.vote_error}"'
    )
