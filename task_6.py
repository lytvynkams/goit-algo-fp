items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

# Жадібний алгоритм

def greedy_algorithm(items, budget):
    sorted_items = sorted(
        items.items(),
        key=lambda x: x[1]["calories"] / x[1]["cost"],
        reverse=True
    )

    selected_items = []
    total_cost = 0
    total_calories = 0

    for name, info in sorted_items:
        if total_cost + info["cost"] <= budget:
            selected_items.append(name)
            total_cost += info["cost"]
            total_calories += info["calories"]

    return selected_items, total_cost, total_calories


# Динамічне програмування

def dynamic_programming(items, budget):
    names = list(items.keys())
    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        item = names[i - 1]
        cost = items[item]["cost"]
        calories = items[item]["calories"]

        for b in range(budget + 1):
            if cost <= b:
                dp[i][b] = max(
                    dp[i - 1][b],
                    dp[i - 1][b - cost] + calories
                )
            else:
                dp[i][b] = dp[i - 1][b]

    selected_items = []
    b = budget

    for i in range(n, 0, -1):
        if dp[i][b] != dp[i - 1][b]:
            item = names[i - 1]
            selected_items.append(item)
            b -= items[item]["cost"]

    selected_items.reverse()

    total_cost = sum(items[item]["cost"] for item in selected_items)
    total_calories = dp[n][budget]

    return selected_items, total_cost, total_calories


# Приклад запуску

if __name__ == "__main__":
    budget = 100

    greedy_result = greedy_algorithm(items, budget)
    dp_result = dynamic_programming(items, budget)

    print("Жадібний алгоритм:")
    print(greedy_result)

    print("\nДинамічне програмування:")
    print(dp_result)