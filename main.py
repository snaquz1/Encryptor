import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.geometry("300x300")
root.title("Шифратор")
root.eval("tk::PlaceWindow . center")
entry = tk.Entry(root)
entry.pack(pady=50)
entry.bind("<Control-v>", lambda e: entry.event_generate("<<Paste>>"))
entry.bind("<Control-V>", lambda e: entry.event_generate("<<Paste>>"))


def encrypt():
    path = entry.get()
    if not path:
        messagebox.showerror("Ошибка", "Введите путь к файлу")
    with open(path, "rb") as f:
        data = bytearray(f.read())
    for i in range(len(data)):
        data[i] = ~data[i] & 0xff
    with open(path, "wb") as f:
        f.write(data)
        f.close()
        messagebox.showinfo("Успех", f"Файл {path} зашифрован")

tk.Button(root, text="Зашифровать", command=encrypt).pack()

root.mainloop()