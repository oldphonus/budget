import matplotlib.pyplot as plt
import json

class BudgetPlanner:
    """
    Умный планировщик бюджета. Анализ расходов и доходов.
    Автоматически строит прогноз, визуализирует тренд.
    """
    def __init__(self):
        self.items = []
        self.projection = []

    def add_income(self, amount, category, date):
        self.items.append({"type": "income", "amount": amount, "category": category, "date": date})

    def add_expense(self, amount, category, date):
        self.items.append({"type": "expense", "amount": amount, "category": category, "date": date})

    def calculate_summary(self):
        income = sum(i["amount"] for i in self.items if i["type"] == "income")
        expense = sum(i["amount"] for i in self.items if i["type"] == "expense")
        print(f"Всего доходы: {income}, расходы: {expense}, баланс: {income-expense}")
        return {"income": income, "expense": expense, "balance": income-expense}

    def project_next_month(self):
        summary = self.calculate_summary()
        # Простая модель: доходы плюс 5%, расходы плюс 3%
        projected_income = summary["income"] * 1.05
        projected_expense = summary["expense"] * 1.03
        self.projection = [{"month": "Текущий", **summary},
                           {"month": "Следующий прогноз",
                            "income": projected_income, "expense": projected_expense,
                            "balance": projected_income - projected_expense}]
        print("Проекция бюджета выполнена.")

    def plot_trend(self):
        months = [p["month"] for p in self.projection]
        balances = [p["balance"] for p in self.projection]
        plt.bar(months, balances, color=["green", "blue"])
        plt.title("Тренд бюджета")
        plt.ylabel("Баланс")
        plt.show()

    def export_to_json(self, filename):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump({"items": self.items, "projection": self.projection}, f, ensure_ascii=False, indent=4)
        print(f"Данные сохранены в {filename}")

if __name__ == "__main__":
    planner = BudgetPlanner()
    planner.add_income(80000, "Зарплата", "2025-10-01")
    planner.add_income(10000, "Фриланс", "2025-10-10")
    planner.add_expense(12000, "Продукты", "2025-10-02")
    planner.add_expense(3000, "Транспорт", "2025-10-03")
    planner.calculate_summary()
    planner.project_next_month()
    planner.plot_trend()
    planner.export_to_json("budget_data.json")
