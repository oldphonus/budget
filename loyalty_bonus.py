import json

class LoyaltyBonus:
    """
    Система поощрений для пользователей: начисление бонусов за операции, уровни лояльности.
    """
    def __init__(self):
        self.users = {}
        self.log = []

    def register(self, user):
        if user not in self.users:
            self.users[user] = {"bonus": 0, "level": 1}
            print(f"Новый пользователь: {user}")

    def operation(self, user, amount):
        bonus = int(amount // 1000)  # 1 балл за каждую 1000 рублей
        self.users[user]["bonus"] += bonus
        self.log.append({"user": user, "amount": amount, "bonus": bonus})
        self._update_level(user)

    def _update_level(self, user):
        bonus = self.users[user]["bonus"]
        if bonus > 500:
            self.users[user]["level"] = 3
        elif bonus > 200:
            self.users[user]["level"] = 2

    def bonus_report(self, user):
        print(f"{user}: {self.users[user]['bonus']} баллов, уровень {self.users[user]['level']}")

    def save(self, filename):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.users, f, ensure_ascii=False, indent=2)
        print(f"Данные сохранены в {filename}")

if __name__ == "__main__":
    lb = LoyaltyBonus()
    lb.register("Катя")
    lb.operation("Катя", 23000)
    lb.operation("Катя", 17000)
    lb.bonus_report("Катя")
    lb.save("loyalty.json")
