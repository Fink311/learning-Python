import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


def B1():
    t = np.linspace(0, 2 * np.pi, 250)
    x = 16 * (np.sin(t) ** 3)
    y = 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_xlim(-20, 20)
    ax.set_ylim(-20, 16)
    ax.set_aspect("equal")
    ax.axis("off")

    line, = ax.plot([], [], color="red", linewidth=2.5)
    dot, = ax.plot([], [], "ro", markersize=8)

    def update(frame):
        n = frame + 1
        line.set_data(x[:n], y[:n])
        dot.set_data([x[n - 1]], [y[n - 1]])
        return line, dot

    ani = FuncAnimation(fig, update, frames=250, interval=30, repeat=False)
    plt.show()
    return ani

def B2():
    xs, ys = [0.0], [0.0]

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.set_title("Случайное блуждание")
    ax.grid(True, linestyle="--", alpha=0.4)

    line, = ax.plot([], [], color="blue", linewidth=1, alpha=0.8)
    dot, = ax.plot([], [], "ro", markersize=7)

    def update(frame):
        xs.append(xs[-1] + np.random.uniform(-1, 1))
        ys.append(ys[-1] + np.random.uniform(-1, 1))
        line.set_data(xs, ys)
        dot.set_data([xs[-1]], [ys[-1]])
        ax.set_xlim(min(xs) - 1, max(xs) + 1)
        ax.set_ylim(min(ys) - 1, max(ys) + 1)
        return line, dot

    ani = FuncAnimation(fig, update, frames=200, interval=40, repeat=False)
    plt.show()
    return ani

def B3():
    x = np.linspace(0, 20, 400)
    R = -2 * (x ** 2) + 40 * x
    peak_idx = int(np.argmax(R))

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x, R, color="steelblue", alpha=0.2, linewidth=2)
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 220)
    ax.set_title("Выручка от лимонада")
    ax.set_xlabel("Цена за стакан, x")
    ax.set_ylabel("Выручка R(x)")
    ax.grid(True, linestyle="--", alpha=0.4)

    line, = ax.plot([], [], color="red", linewidth=2.5)
    dot, = ax.plot([], [], "ro", markersize=9)
    info_text = ax.text(0.03, 0.92, "", transform=ax.transAxes, fontsize=11)

    def update(frame):
        n = frame + 1
        line.set_data(x[:n], R[:n])
        dot.set_data([x[frame]], [R[frame]])
        info_text.set_text(f"цена = {x[frame]:5.1f}   выручка = {R[frame]:6.1f}")
        if frame >= peak_idx:
            dot.set_color("green")
            dot.set_markersize(11)
            ani.event_source.stop()
        return line, dot, info_text

    ani = FuncAnimation(fig, update, frames=len(x), interval=25, repeat=False)
    plt.show()
    return ani

def B4():
    S = np.linspace(2, 8, 400)
    C = 12 / S

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(S, C, color="saddlebrown", alpha=0.25, linewidth=2)
    ax.axvline(0, ls="--", color="red")
    ax.text(0.2, 6.3, "S → 0:\nкофе → ∞", color="red", fontsize=9)

    ax.set_xlim(0, 8.5)
    ax.set_ylim(0, 7)
    ax.set_title("Сколько кофе нужно, чтобы выжить")
    ax.set_xlabel("Часы сна S")
    ax.set_ylabel("Чашки кофе C(S)")
    ax.grid(True, linestyle="--", alpha=0.4)

    S_anim = np.linspace(8, 2, 300)
    C_anim = 12 / S_anim

    line, = ax.plot([], [], color="saddlebrown", linewidth=2.5)
    dot, = ax.plot([], [], "o", color="green", markersize=10)
    info_text = ax.text(0.55, 0.92, "", transform=ax.transAxes, fontsize=11)

    def update(frame):
        n = frame + 1
        s_val = S_anim[frame]
        c_val = C_anim[frame]

        line.set_data(S_anim[:n], C_anim[:n])
        dot.set_data([s_val], [c_val])

        if s_val > 5.5:
            dot.set_color("green")
        elif s_val > 3.5:
            dot.set_color("orange")
        else:
            dot.set_color("red")

        info_text.set_text(f"сон = {s_val:4.1f} ч   кофе = {c_val:4.1f}")
        return line, dot, info_text

    ani = FuncAnimation(fig, update, frames=len(S_anim), interval=30, repeat=False)
    plt.show()
    return ani

def B5():
    t_stop = 20 * np.log2(1000)
    hours = int(t_stop // 60)
    mins = t_stop % 60
    print(f"Задание 5: 1000 бактерий достигается за {t_stop:.2f} мин ({hours} ч {mins:.1f} мин)")

    t = np.linspace(0, t_stop, 400)
    N = 2 ** (t / 20)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Левая панель: обычная шкала
    ax1.plot(t, N, color="green", alpha=0.2, linewidth=2)
    ax1.axhline(1000, ls="--", color="red")
    ax1.set_xlim(0, t_stop * 1.02)
    ax1.set_ylim(0, 1150)
    ax1.set_title("Обычная шкала: «незаметно → БУМ!»")
    ax1.set_xlabel("Минуты")
    ax1.set_ylabel("Бактерий")
    ax1.grid(True, linestyle="--", alpha=0.4)

    # Правая панель: логарифмическая шкала
    ax2.plot(t, N, color="green", alpha=0.2, linewidth=2)
    ax2.axhline(1000, ls="--", color="red")
    ax2.set_yscale("log")
    ax2.set_xlim(0, t_stop * 1.02)
    ax2.set_ylim(1, 1500)
    ax2.set_title("Лог-шкала: ровная прямая")
    ax2.set_xlabel("Минуты")
    ax2.set_ylabel("Бактерий (log)")
    ax2.grid(True, which="both", linestyle="--", alpha=0.4)

    line1, = ax1.plot([], [], color="green", linewidth=2)
    dot1, = ax1.plot([], [], "go", markersize=7)
    txt1 = ax1.text(0.04, 0.88, "", transform=ax1.transAxes, fontsize=10)

    line2, = ax2.plot([], [], color="green", linewidth=2)
    dot2, = ax2.plot([], [], "go", markersize=7)
    txt2 = ax2.text(0.04, 0.88, "", transform=ax2.transAxes, fontsize=10)

    last_frame = len(t) - 1

    def update(frame):
        n = frame + 1
        line1.set_data(t[:n], N[:n])
        dot1.set_data([t[n - 1]], [N[n - 1]])
        txt1.set_text(f"t = {t[n - 1]:5.1f} мин\nN = {N[n - 1]:6.0f}")

        line2.set_data(t[:n], N[:n])
        dot2.set_data([t[n - 1]], [N[n - 1]])
        txt2.set_text(f"t = {t[n - 1]:5.1f} мин\nN = {N[n - 1]:6.0f}")

        if frame == last_frame:
            dot1.set_color("red")
            dot1.set_markersize(11)
            dot2.set_color("red")
            dot2.set_markersize(11)
            fig.suptitle(f"Порог 1000 бактерий достигнут за {t_stop:.1f} мин ({hours} ч {mins:.1f} мин)", fontweight="bold")

        return line1, dot1, txt1, line2, dot2, txt2

    ani = FuncAnimation(fig, update, frames=len(t), interval=20, repeat=False)
    fig.tight_layout()
    plt.show()
    return ani

def B6():
    # T(t) = 20 + 70 * exp(-0.05 * t)
    # 20 + 70 * exp(-0.05 * t) = 40  =>  t = -ln(20/70) / 0.05 ≈ 25.06 мин
    t = np.linspace(0, 27, 350)
    T = 20 + 70 * np.exp(-0.05 * t)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(t, T, color="tan", alpha=0.45, linewidth=2)
    ax.axhline(40, ls="--", color="orange", linewidth=1.2)
    ax.text(0.5, 41.5, "питьевая 40°C", color="orange", fontsize=9)
    ax.axhline(20, ls="--", color="blue", linewidth=1.2)
    ax.text(14.5, 21.5, "комнатная 20°C", color="blue", fontsize=9)

    ax.set_xlim(0, 27.5)
    ax.set_ylim(15, 95)
    ax.set_title("Чай остывает по закону Ньютона")
    ax.set_xlabel("Минуты")
    ax.set_ylabel("Температура, °C")
    ax.grid(True, linestyle="--", alpha=0.4)

    line, = ax.plot([], [], color="red", linewidth=2.2)
    dot, = ax.plot([], [], "ro", markersize=8)
    info_text = ax.text(0.03, 0.88, "", transform=ax.transAxes, fontsize=10)

    def update(frame):
        n = frame + 1
        t_val = t[frame]
        T_val = T[frame]

        line.set_data(t[:n], T[:n])
        dot.set_data([t_val], [T_val])
        info_text.set_text(f"t = {t_val:5.1f} мин\nT = {T_val:5.1f} °C")

        if T_val <= 40.0:
            dot.set_color("green")
            dot.set_markersize(11)
            ani.event_source.stop()

        return line, dot, info_text

    ani = FuncAnimation(fig, update, frames=len(t), interval=25, repeat=False)
    plt.show()
    return ani



B1()