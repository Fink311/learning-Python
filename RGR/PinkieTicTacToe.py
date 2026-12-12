import tkinter as tk
from tkinter import messagebox
from datetime import datetime

root = tk.Tk()
root.title("Крестики-нолики (Pinkie Pie AI)")
root.configure(bg="#FFC0CB")
root.geometry("380x640")

board = ["", "", "", "", "", "", "", "", ""]
game_over = False
player_first = True
human_symbol = "X"
ai_symbol = "O"
buttons = []


def get_winner(b):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    ]
    for a, c, d in wins:
        if b[a] != "" and b[a] == b[c] == b[d]:
            return b[a]
    return None


def minimax(b, depth, is_maximizing, alpha, beta):
    winner = get_winner(b)
    if winner == ai_symbol:
        return 10 - depth
    if winner == human_symbol:
        return depth - 10
    if "" not in b:
        return 0

    if is_maximizing:
        best = -999
        for i in range(9):
            if b[i] == "":
                b[i] = ai_symbol
                score = minimax(b, depth + 1, False, alpha, beta)
                b[i] = ""
                if score > best:
                    best = score
                if best > alpha:
                    alpha = best
                if beta <= alpha:
                    break
        return best

    best = 999
    for i in range(9):
        if b[i] == "":
            b[i] = human_symbol
            score = minimax(b, depth + 1, True, alpha, beta)
            b[i] = ""
            if score < best:
                best = score
            if best < beta:
                beta = best
            if beta <= alpha:
                break
    return best


def save_result(result_text):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    first_turn = "Игрок" if player_first else "Пинки"
    line = (
        f"[{now}] Первый ход: {first_turn} | Результат: {result_text}\n"
    )
    try:
        f = open("tictactoe_results.txt", "a", encoding="utf-8")
        f.write(line)
        f.close()
    except OSError:
        pass

def show_stats():
    try:
        f = open("tictactoe_results.txt", "r", encoding="utf-8")
        lines = f.readlines()
        f.close()
    except OSError:
        messagebox.showinfo("Статистика", "Пока не сыграно ни одной партии!")
        return

    if len(lines) == 0:
        messagebox.showinfo("Статистика", "Пока не сыграно ни одной партии!")
        return

    ai_wins = 0
    player_wins = 0
    draws = 0
    for line in lines:
        if "Победа Пинки" in line:
            ai_wins += 1
        elif "Победа игрока" in line:
            player_wins += 1
        elif "Ничья" in line:
            draws += 1

    messagebox.showinfo(
        "Статистика",
        f"Всего: {len(lines)} | Пинки: {ai_wins} | "
        f"Ты: {player_wins} | Ничьих: {draws}",
    )

def highlight_win_line():
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    ]
    for a, c, d in wins:
        if board[a] != "" and board[a] == board[c] == board[d]:
            buttons[a].config(bg="#FF99CC")
            buttons[c].config(bg="#FF99CC")
            buttons[d].config(bg="#FF99CC")
            break

def check_end_conditions():
    global game_over
    winner = get_winner(board)
    if winner is not None:
        game_over = True
        highlight_win_line()
        if winner == ai_symbol:
            status_label.config(text="Пинки выиграла!")
            speech_label.config(text="I won!")
            save_result("Победа Пинки")
        else:
            status_label.config(text="Вы победили!")
            save_result("Победа игрока")
        return True

    if "" not in board:
        game_over = True
        status_label.config(text="Ничья!")
        save_result("Ничья")
        return True

    return False

def make_move(idx, symbol):
    board[idx] = symbol
    color = "#C71585" if symbol == "X" else "#FF1493"
    buttons[idx].config(text=symbol, fg=color)


def ai_move():
    if game_over:
        return
    best_score = -999
    best_move = None
    if board.count("") == 9:
        best_move = 4
    else:
        for i in range(9):
            if board[i] == "":
                board[i] = ai_symbol
                score = minimax(board, 0, False, -999, 999)
                board[i] = ""
                if score > best_score:
                    best_score = score
                    best_move = i

    if best_move is not None:
        make_move(best_move, ai_symbol)
        if not check_end_conditions():
            status_label.config(text="Ваш ход (" + human_symbol + ")")

def on_cell_click(idx):
    if game_over or board[idx] != "":
        return
    make_move(idx, human_symbol)
    speech_label.config(text="Okie dokie lokie")

    if check_end_conditions():
        return
    status_label.config(text="Ход Пинки...")
    ai_move()

def set_first_turn(is_human_first):
    global player_first
    player_first = is_human_first
    if player_first:
        btn_first_human.config(bg="#FF69B4", fg="white")
        btn_first_ai.config(bg="#FFD1DC", fg="#8B004B")
    else:
        btn_first_human.config(bg="#FFD1DC", fg="#8B004B")
        btn_first_ai.config(bg="#FF69B4", fg="white")
    reset_game()

def reset_game():
    global board, game_over, human_symbol, ai_symbol
    board = ["", "", "", "", "", "", "", "", ""]
    game_over = False
    speech_label.config(text="...")
    for btn in buttons:
        btn.config(text="", bg="#FFD1DC", fg="#8B004B")
    if player_first:
        human_symbol = "X"
        ai_symbol = "O"
        status_label.config(text="Ваш ход (X)")
    else:
        human_symbol = "O"
        ai_symbol = "X"
        status_label.config(text="Ход Пинки (X)")
        ai_move()

# --- ИНТЕРФЕЙС ---
pinkie_frame = tk.Frame(root, bg="#FFF0F5")
pinkie_frame.pack(pady=10, padx=10)

pinkie_img = None
try:
    pinkie_img = tk.PhotoImage(file="pinkie.png").subsample(5, 5)
    img_label = tk.Label(pinkie_frame, image=pinkie_img, bg="#FFF0F5")
except tk.TclError:
    img_label = tk.Label(
        pinkie_frame, text="Pinkie", font=("Arial", 12, "bold"),
        bg="#FFF0F5", fg="#8B004B", width=8, height=4
    )
img_label.pack(side=tk.LEFT, padx=8)

speech_label = tk.Label(
    pinkie_frame, text="...", font=("Arial", 11, "bold"),
    bg="#FFFFFF", fg="#FF1493", width=16, height=3, padx=6, pady=6
)
speech_label.pack(side=tk.LEFT, padx=8)

choice_frame = tk.Frame(root, bg="#FFF0F5")
choice_frame.pack(pady=5)

tk.Label(
    choice_frame, text="Первый ход:", font=("Arial", 10, "bold"),
    bg="#FFF0F5", fg="#8B004B"
).pack(side=tk.LEFT, padx=5)

btn_first_human = tk.Button(
    choice_frame, text="Я (X)", font=("Arial", 10, "bold"),
    bg="#FF69B4", fg="white", padx=8, pady=2,
    command=lambda: set_first_turn(True)
)
btn_first_human.pack(side=tk.LEFT, padx=3)

btn_first_ai = tk.Button(
    choice_frame, text="Пинки (X)", font=("Arial", 10, "bold"),
    bg="#FFD1DC", fg="#8B004B", padx=8, pady=2,
    command=lambda: set_first_turn(False)
)
btn_first_ai.pack(side=tk.LEFT, padx=3)

status_label = tk.Label(
    root, text="Ваш ход (X)", font=("Arial", 12, "bold"),
    bg="#FFF0F5", fg="#8B004B", pady=6
)
status_label.pack()

board_frame = tk.Frame(root, bg="#FFF0F5")
board_frame.pack(pady=5, padx=15)

for i in range(9):
    btn = tk.Button(
        board_frame, text="", font=("Arial", 22, "bold"),
        bg="#FFD1DC", fg="#8B004B", width=4, height=2,
        command=lambda idx=i: on_cell_click(idx)
    )
    btn.grid(row=i // 3, column=i % 3, padx=5, pady=5)
    buttons.append(btn)

control_frame = tk.Frame(root, bg="#FFF0F5")
control_frame.pack(pady=12)

tk.Button(
    control_frame, text="Ещё разок!", font=("Arial", 11, "bold"),
    bg="#FF69B4", fg="white", padx=16, pady=8,
    command=reset_game
).pack(side=tk.LEFT, padx=8)

tk.Button(
    control_frame, text="Стата", font=("Arial", 11, "bold"),
    bg="#DB7093", fg="white", padx=16, pady=8,
    command=show_stats
).pack(side=tk.LEFT, padx=8)

reset_game()
root.mainloop()