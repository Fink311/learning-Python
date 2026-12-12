import numpy as np
import matplotlib.pyplot as plt


def B1():
    days = np.arange(1, 15)
    temp_day = np.array(
        [5.1, 6.3, 4.8, 7.2, 9.5, 8.1, 6.7, 5.9, 7.4, 8.8, 10.2, 9.1, 7.5, 6.2]
    )
    temp_night = np.array(
        [-1.2, 0.3, -2.1, 1.5, 3.8, 2.4, 0.9, -0.4, 1.8, 3.2, 4.6, 2.9, 1.1, -0.3]
    )

    mean_day = temp_day.mean()
    mean_night = temp_night.mean()
    frost_nights = np.sum(temp_night < 0)
    print(f"Задание 1: количество ночей с температурой ниже нуля = {frost_nights}")

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(
        days,
        temp_day,
        color="tab:orange",
        linestyle="-",
        marker="o",
        linewidth=2,
        label="Днём (14:00)",
    )
    ax.plot(
        days,
        temp_night,
        color="tab:blue",
        linestyle="--",
        marker="s",
        linewidth=2,
        label="Ночью (02:00)",
    )

    ax.axhline(
        mean_day,
        color="tab:orange",
        linestyle=":",
        linewidth=1.5,
        label=f"Средняя днём ({mean_day:.1f} °C)",
    )
    ax.axhline(
        mean_night,
        color="tab:blue",
        linestyle=":",
        linewidth=1.5,
        label=f"Средняя ночью ({mean_night:.1f} °C)",
    )
    ax.axhline(
        0,
        color="gray",
        linestyle="-",
        linewidth=1,
        alpha=0.8,
        label="Граница мороза (0 °C)",
    )

    ax.set_title("Температура воздуха: день и ночь (за 14 дней)")
    ax.set_xlabel("День")
    ax.set_ylabel("Температура, °C")
    ax.set_xticks(days)
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(loc="upper left")

    fig.tight_layout()
    fig.savefig("weather.png", dpi=150)
    plt.show()


def B2():
    days = np.arange(1, 15)
    screen_time = np.array(
        [4.5, 5.2, 5.8, 4.9, 6.1, 6.8, 7.2, 7.5, 8.1, 7.8, 8.5, 9.0, 9.3, 9.7]
    )
    battery = np.array([58, 52, 48, 55, 42, 38, 33, 29, 22, 25, 18, 14, 11, 8])

    mean_screen = screen_time.mean()
    mean_battery = battery.mean()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

    # Левая панель: экранное время
    ax1.plot(
        days,
        screen_time,
        color="tab:purple",
        marker="o",
        linewidth=2,
        label="Экранное время",
    )
    ax1.axhline(
        mean_screen,
        color="gray",
        linestyle="--",
        linewidth=1.5,
        label=f"Среднее = {mean_screen:.1f} ч",
    )
    ax1.set_title("Экранное время за 14 дней")
    ax1.set_xlabel("День")
    ax1.set_ylabel("Время, ч")
    ax1.set_ylim(0, 11)
    ax1.set_xticks(days)
    ax1.grid(True, linestyle="--", alpha=0.5)
    ax1.legend(loc="upper left")

    # Правая панель: заряд батареи
    ax2.plot(
        days, battery, color="tab:green", marker="s", linewidth=2, label="Заряд батареи"
    )
    ax2.axhline(
        mean_battery,
        color="gray",
        linestyle="--",
        linewidth=1.5,
        label=f"Среднее = {mean_battery:.1f}%",
    )
    ax2.set_title("Заряд батареи к концу дня")
    ax2.set_xlabel("День")
    ax2.set_ylabel("Заряд, %")
    ax2.set_ylim(0, 100)
    ax2.set_xticks(days)
    ax2.grid(True, linestyle="--", alpha=0.5)
    ax2.legend(loc="upper right")

    fig.tight_layout()
    fig.savefig("phone.png", dpi=150)
    plt.show()


def B3():
    names = [
        "Маргарита Мания",
        "Пепперони-Парад",
        "Гавайский Хаос",
        "Четыре Сыра и Слёзы",
        "Веганский Бунт",
    ]
    sales = np.array([23, 45, 56, 78, 32])
    x = np.arange(len(names))

    winner_idx = np.argmax(sales)

    colors = ["#6baed6" if i != winner_idx else "#ff7f0e" for i in range(len(names))]
    edge_colors = [
        "#2171b5" if i != winner_idx else "#b24700" for i in range(len(names))
    ]

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(
        x, sales, width=0.55, color=colors, edgecolor=edge_colors, linewidth=1.5
    )

    for bar in bars:
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            height + 1.5,
            f"{height}",
            ha="center",
            va="bottom",
            fontweight="bold",
        )

    ax.set_title("Битва пиццерий: продажи за неделю", fontsize=14, fontweight="bold")
    ax.set_xlabel("Пиццерия", fontsize=11)
    ax.set_ylabel("Продано пицц, шт.", fontsize=11)
    ax.set_xticks(x)
    ax.set_xticklabels(names, rotation=15)
    ax.set_ylim(0, 90)
    ax.grid(axis="y", linestyle="--", alpha=0.5)

    fig.tight_layout()
    fig.savefig("pizzeria.png", dpi=150)
    plt.show()


def B4():
    labels = [
        "Спасает мир",
        "Восстанавливает суперсилы во сне",
        "Играет в кибер-квесты",
        "Другое",
    ]
    hours = [8, 7, 5, 4]
    colors = ["#FF0000", "#008000", "#0000FF", "#FFFF00"]

    fig, ax = plt.subplots(figsize=(7, 7))
    ax.pie(
        hours,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90,
        colors=colors,
        wedgeprops={"edgecolor": "white", "linewidth": 1.5},
    )
    ax.axis("equal")
    ax.set_title("День супергероя Алексея", fontsize=14, fontweight="bold")

    fig.tight_layout()
    fig.savefig("superhero.png", dpi=150)
    plt.show()


def B5():
    c = 300000.0
    n = 1.5
    v = c / n

    dist = np.array([100, 500, 1000, 3000, 5000, 10000])
    ping = np.array([1.8, 5.9, 11.5, 32.5, 53.0, 104.2])

    dist_theory = np.linspace(0, 10500, 200)
    ping_theory = (2 * dist_theory / v) * 1000

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(
        dist,
        ping,
        color="crimson",
        marker="o",
        markersize=7,
        linestyle="None",
        label="Измеренный пинг",
    )
    ax.plot(
        dist_theory,
        ping_theory,
        color="steelblue",
        linestyle="-",
        linewidth=2,
        label="Теоретический пинг",
    )

    ax.set_title("Задержка сигнала в оптоволокне")
    ax.set_xlabel("Расстояние, км")
    ax.set_ylabel("Пинг (RTT), мс")
    ax.set_xticks(dist)
    ax.set_xticklabels([str(d) for d in dist], rotation=30)
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(loc="upper left")

    fig.tight_layout()
    fig.savefig("ping_test.png", dpi=150)
    plt.show()


B5()
