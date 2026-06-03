import tkinter as tk


def convert():
    try:
        c = float(entry.get())
        f = c * 9 / 5 + 32
        result_label.config(text=f"Результат: {f:.1f} °F", fg="green")
    except ValueError:
        result_label.config(text="Введіть число!", fg="red")


root = tk.Tk()
root.title("Конвертер температури")
root.geometry("300x180")
root.resizable(False, False)

tk.Label(root, text="Температура (°C):", font=("Arial", 12)).pack(pady=(20, 4))
entry = tk.Entry(root, font=("Arial", 12), width=15, justify="center")
entry.pack()
entry.bind("<Return>", lambda e: convert())

tk.Button(root, text="Конвертувати", font=("Arial", 11), command=convert).pack(pady=12)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack()

root.mainloop()
