import random
from collections import Counter
import matplotlib.pyplot as plt

# Кількість симуляцій
N = 1000000

# Зберігаємо результати
results = []

for _ in range(N):
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2
    results.append(total)

# Підрахунок кількостей
counts = Counter(results)

# Розрахунок ймовірностей
probabilities_mc = {sum_: count / N * 100 for sum_, count in sorted(counts.items())}

# Аналітичні ймовірності
probabilities_analytic = {
    2: 2.78, 3: 5.56, 4: 8.33, 5: 11.11,
    6: 13.89, 7: 16.67, 8: 13.89, 9: 11.11,
    10: 8.33, 11: 5.56, 12: 2.78
}

# Вивід таблиці
print("Сума | Монте-Карло % | Аналітичне %")
print("-----------------------------------")
for sum_ in range(2, 13):
    mc_prob = round(probabilities_mc.get(sum_, 0), 2)
    analytic_prob = probabilities_analytic[sum_]
    print(f"{sum_:>4} | {mc_prob:>12} | {analytic_prob:>12}")

# Побудова графіку
plt.figure(figsize=(10,6))
plt.bar(probabilities_mc.keys(), probabilities_mc.values(), alpha=0.6, label='Монте-Карло')
plt.plot(list(probabilities_analytic.keys()), list(probabilities_analytic.values()), 'ro-', label='Аналітичне', linewidth=2)
plt.xlabel("Сума на кубиках")
plt.ylabel("Ймовірність (%)")
plt.title(f"Ймовірності сум при киданні двох кубиків (N={N})")
plt.xticks(range(2,13))
plt.legend()
plt.grid(axis='y')
plt.show()