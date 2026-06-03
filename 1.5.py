import tkinter as tk


def calculate():
    try:
        l = float(entry_length.get())
        w = float(entry_width.get())
        area = l * w
        result = int(area) if area == int(area) else area
        result_label.config(text=f"Площа: {result}", fg="green")
    except ValueError:
        result_label.config(text="Введіть числа!", fg="red")


root = tk.Tk()
root.title("Площа прямокутника")
root.geometry("300x220")
root.resizable(False, False)

tk.Label(root, text="Довжина:", font=("Arial", 12)).pack(pady=(20, 4))
entry_length = tk.Entry(root, font=("Arial", 12), width=15, justify="center")
entry_length.pack()

tk.Label(root, text="Ширина:", font=("Arial", 12)).pack(pady=(10, 4))
entry_width = tk.Entry(root, font=("Arial", 12), width=15, justify="center")
entry_width.pack()
entry_width.bind("<Return>", lambda e: calculate())

tk.Button(root, text="Обчислити", font=("Arial", 11), command=calculate).pack(pady=12)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack()

root.mainloop()
