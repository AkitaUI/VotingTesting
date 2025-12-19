class VotingSystem:
    def __init__(self):
        self.polls = {}
        self.next_poll_id = 1

    def create_poll(self, question, options):
        if not options or len(options) < 2:
            raise ValueError("Необходимо минимум два варианта ответа.")

        poll_id = self.next_poll_id
        self.next_poll_id += 1
        self.polls[poll_id] = {
            "question": question,
            "options": {opt: 0 for opt in options}
        }
        return poll_id

    def vote(self, poll_id, option):
        if poll_id not in self.polls:
            raise ValueError("Голосование не найдено.")

        if option not in self.polls[poll_id]["options"]:
            raise ValueError("Такого варианта нет в данном голосовании.")

        self.polls[poll_id]["options"][option] += 1

    def count_votes(self, poll_id):
        if poll_id not in self.polls:
            raise ValueError("Голосование не найдено.")
        return self.polls[poll_id]["options"].copy()

    def show_results(self, poll_id):
        if poll_id not in self.polls:
            raise ValueError("Голосование не найдено.")

        poll = self.polls[poll_id]
        print(f"\nРезультаты голосования #{poll_id}: {poll['question']}")
        total_votes = sum(poll["options"].values())
        if total_votes == 0:
            print("Пока никто не проголосовал.")
            return

        for option, votes in poll["options"].items():
            percent = (votes / total_votes) * 100
            print(f"{option}: {votes} голос(ов) ({percent:.1f}%)")


if __name__ == "__main__":
    system = VotingSystem()
    poll_id = system.create_poll("Какой язык программирования вы предпочитаете?",
                                 ["Python", "Java", "C++", "JavaScript"])

    system.vote(poll_id, "JavaScript")
    system.vote(poll_id, "Python")
    system.vote(poll_id, "Java")
    system.vote(poll_id, "Java")
    system.vote(poll_id, "C++")
    system.vote(poll_id, "C++")
    system.vote(poll_id, "JavaScript")
    system.vote(poll_id, "C++")
    system.vote(poll_id, "C++")
    system.vote(poll_id, "Java")
    system.vote(poll_id, "JavaScript")
    system.vote(poll_id, "Python")
    system.vote(poll_id, "JavaScript")

    system.show_results(poll_id)
