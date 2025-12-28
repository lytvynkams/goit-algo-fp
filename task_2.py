import matplotlib.pyplot as plt
import math


def draw_tree(x, y, angle, length, depth):
    if depth == 0:
        return

    # Обчислюємо нову точку
    x_new = x + length * math.cos(angle)
    y_new = y + length * math.sin(angle)

    # Малюємо гілку
    plt.plot([x, x_new], [y, y_new], color='darkred', linewidth=1)

    # Рекурсивно малюємо дві гілки
    draw_tree(x_new, y_new, angle + math.pi / 6, length * 0.7, depth - 1)
    draw_tree(x_new, y_new, angle - math.pi / 6, length * 0.7, depth - 1)


def main():
    depth = int(input("Введіть рівень рекурсії (рекомендовано 8–12): "))

    plt.figure(figsize=(8, 10))
    draw_tree(0, 0, math.pi / 2, 1, depth)

    plt.axis('off')
    plt.title("Фрактал «Дерево Піфагора»")
    plt.show()


if __name__ == "__main__":
    main()