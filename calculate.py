import tkinter as tk


# =====================================================
# КАЛЬКУЛЯТОР — ТОЛЬКО ИНТЕРФЕЙС (без логики)
# КАЖДАЯ КНОПКА — ОТДЕЛЬНАЯ СТРОКА
# =====================================================

root = tk.Tk()
root.title("Калькулятор")
root.geometry("300x400")
root.resizable(False, False)
root.configure(bg="#1c1c1c")

expression = []

# ---------- Поле для ввода/вывода ----------
label_var = tk.StringVar()
label_var.set("0")

label = tk.Label(
    root,
    textvariable=label_var,
    font=("Arial", 24, "bold"),
    bg="#2c2c2c",
    fg="white",
    bd=0,
    justify="right",
)
label.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=8, pady=(20, 10))
label.config(relief="flat", highlightthickness=0)


# ---------- Рамка для кнопок ----------
frame_buttons = tk.Frame(root, bg="#1c1c1c")
frame_buttons.grid(row=1, column=0, columnspan=4, sticky="nsew", padx=8, pady=10)


# =====================================================
# КНОПКИ — КАЖДАЯ ОТДЕЛЬНАЯ СТРОКА
# =====================================================

# ---- РЯД 1: C, ±, %, ÷ ----
button_clear = tk.Button(
    frame_buttons,
    text="C",
    font=("Arial", 18, "bold"),
    bg="#e74c3c",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#c0392b",
    activeforeground="white",
    width=5,
    height=2,
)
button_clear.grid(row=0, column=0, padx=3, pady=3, sticky="nsew")

button_plus_minus = tk.Button(
    frame_buttons,
    text="±",
    font=("Arial", 18, "bold"),
    bg="#5d5d5d",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#4a4a4a",
    activeforeground="white",
    width=5,
    height=2,
)
button_plus_minus.grid(row=0, column=1, padx=3, pady=3, sticky="nsew")

button_percent = tk.Button(
    frame_buttons,
    text="%",
    font=("Arial", 18, "bold"),
    bg="#5d5d5d",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#4a4a4a",
    activeforeground="white",
    width=5,
    height=2,
)
button_percent.grid(row=0, column=2, padx=3, pady=3, sticky="nsew")

button_divide = tk.Button(
    frame_buttons,
    text="÷",
    font=("Arial", 18, "bold"),
    bg="#f39c12",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#e67e22",
    activeforeground="white",
    width=5,
    height=2,
)
button_divide.grid(row=0, column=3, padx=3, pady=3, sticky="nsew")


# ---- РЯД 2: 7, 8, 9, × ----
button_7 = tk.Button(
    frame_buttons,
    text="7",
    font=("Arial", 18, "bold"),
    bg="#3a3a3a",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#4a4a4a",
    activeforeground="white",
    width=5,
    height=2,
)
button_7.grid(row=1, column=0, padx=3, pady=3, sticky="nsew")

button_8 = tk.Button(
    frame_buttons,
    text="8",
    font=("Arial", 18, "bold"),
    bg="#3a3a3a",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#4a4a4a",
    activeforeground="white",
    width=5,
    height=2,
)
button_8.grid(row=1, column=1, padx=3, pady=3, sticky="nsew")

button_9 = tk.Button(
    frame_buttons,
    text="9",
    font=("Arial", 18, "bold"),
    bg="#3a3a3a",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#4a4a4a",
    activeforeground="white",
    width=5,
    height=2,
)
button_9.grid(row=1, column=2, padx=3, pady=3, sticky="nsew")

button_multiply = tk.Button(
    frame_buttons,
    text="×",
    font=("Arial", 18, "bold"),
    bg="#f39c12",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#e67e22",
    activeforeground="white",
    width=5,
    height=2,
)
button_multiply.grid(row=1, column=3, padx=3, pady=3, sticky="nsew")


# ---- РЯД 3: 4, 5, 6, − ----
button_4 = tk.Button(
    frame_buttons,
    text="4",
    font=("Arial", 18, "bold"),
    bg="#3a3a3a",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#4a4a4a",
    activeforeground="white",
    width=5,
    height=2,
)
button_4.grid(row=2, column=0, padx=3, pady=3, sticky="nsew")

button_5 = tk.Button(
    frame_buttons,
    text="5",
    font=("Arial", 18, "bold"),
    bg="#3a3a3a",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#4a4a4a",
    activeforeground="white",
    width=5,
    height=2,
)
button_5.grid(row=2, column=1, padx=3, pady=3, sticky="nsew")

button_6 = tk.Button(
    frame_buttons,
    text="6",
    font=("Arial", 18, "bold"),
    bg="#3a3a3a",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#4a4a4a",
    activeforeground="white",
    width=5,
    height=2,
)
button_6.grid(row=2, column=2, padx=3, pady=3, sticky="nsew")

button_subtract = tk.Button(
    frame_buttons,
    text="−",
    font=("Arial", 18, "bold"),
    bg="#f39c12",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#e67e22",
    activeforeground="white",
    width=5,
    height=2,
)
button_subtract.grid(row=2, column=3, padx=3, pady=3, sticky="nsew")


# ---- РЯД 4: 1, 2, 3, + ----
button_1 = tk.Button(
    frame_buttons,
    text="1",
    font=("Arial", 18, "bold"),
    bg="#3a3a3a",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#4a4a4a",
    activeforeground="white",
    width=5,
    height=2,
)
button_1.grid(row=3, column=0, padx=3, pady=3, sticky="nsew")

button_2 = tk.Button(
    frame_buttons,
    text="2",
    font=("Arial", 18, "bold"),
    bg="#3a3a3a",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#4a4a4a",
    activeforeground="white",
    width=5,
    height=2,
)
button_2.grid(row=3, column=1, padx=3, pady=3, sticky="nsew")

button_3 = tk.Button(
    frame_buttons,
    text="3",
    font=("Arial", 18, "bold"),
    bg="#3a3a3a",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#4a4a4a",
    activeforeground="white",
    width=5,
    height=2,
)
button_3.grid(row=3, column=2, padx=3, pady=3, sticky="nsew")

button_add = tk.Button(
    frame_buttons,
    text="+",
    font=("Arial", 18, "bold"),
    bg="#f39c12",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#e67e22",
    activeforeground="white",
    width=5,
    height=2,
)
button_add.grid(row=3, column=3, padx=3, pady=3, sticky="nsew")


# ---- РЯД 5: 0 (широкая), ,, = ----
button_0 = tk.Button(
    frame_buttons,
    text="0",
    font=("Arial", 18, "bold"),
    bg="#3a3a3a",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#4a4a4a",
    activeforeground="white",
    width=12,
    height=2,
)
button_0.grid(row=4, column=0, columnspan=2, padx=3, pady=3, sticky="nsew")

button_comma = tk.Button(
    frame_buttons,
    text=",",
    font=("Arial", 18, "bold"),
    bg="#3a3a3a",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#4a4a4a",
    activeforeground="white",
    width=5,
    height=2,
)
button_comma.grid(row=4, column=2, padx=3, pady=3, sticky="nsew")

button_equal = tk.Button(
    frame_buttons,
    text="=",
    font=("Arial", 18, "bold"),
    bg="#f39c12",
    fg="white",
    bd=0,
    relief="flat",
    activebackground="#e67e22",
    activeforeground="white",
    width=5,
    height=2,
)
button_equal.grid(row=4, column=3, padx=3, pady=3, sticky="nsew")


# ---------- Настройка весов для растягивания ----------
for i in range(5):
    frame_buttons.grid_rowconfigure(i, weight=1)
for i in range(4):
    frame_buttons.grid_columnconfigure(i, weight=1)

root.grid_rowconfigure(0, weight=1)
root.grid_rowconfigure(1, weight=4)
root.grid_columnconfigure(0, weight=1)

#------------- Логика ----------#

def change_the_inscription(event, n):
    current = label_var.get()
    if current == "0":                                  # меняет надпись(label)
        label_var.set(n)
    else:
        label_var.set(current + n)
    expression.append(n)
    print(expression)


def show(event):
    global expression
    result = ''
    for i in expression:
        result += str(i)
    result = eval(result)
    print(result)                                      # Выводит результат
    label_var.set(result)
    expression = []
    expression.append(result)


def clear(event):
    label_var.set("0")
    expression.clear()                                # стирает надпись и очищает expression




button_1.bind('<Button-1>', lambda x: change_the_inscription(None, "1"))
button_2.bind('<Button-1>', lambda x: change_the_inscription(None, "2"))
button_3.bind('<Button-1>', lambda x: change_the_inscription(None, "3"))
button_4.bind('<Button-1>', lambda x: change_the_inscription(None, "4"))
button_5.bind('<Button-1>', lambda x: change_the_inscription(None, "5"))
button_6.bind('<Button-1>', lambda x: change_the_inscription(None, "6"))
button_7.bind('<Button-1>', lambda x: change_the_inscription(None, "7"))
button_8.bind('<Button-1>', lambda x: change_the_inscription(None, "8"))
button_9.bind('<Button-1>', lambda x: change_the_inscription(None, "9"))
button_0.bind('<Button-1>', lambda x: change_the_inscription(None, "0"))
button_add.bind('<Button-1>', lambda x: change_the_inscription(None, "+"))
button_subtract.bind('<Button-1>', lambda x: change_the_inscription(None, "-"))
button_divide.bind('<Button-1>', lambda x: change_the_inscription(None, "/"))
button_multiply.bind('<Button-1>', lambda x: change_the_inscription(None, "*"))
button_comma.bind('<Button-1>', lambda x: change_the_inscription(None, "."))
button_clear.bind('<Button-1>', lambda x: clear(None))
button_equal.bind('<Button-1>', show)
# ---------- Запуск ----------
root.mainloop()