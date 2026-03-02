import tkinter as tk
from logic import add, subtract, multiply, divide

def calculate(operation):
    try:
        a = float(entry1.get())
        b = float(entry2.get())

        if operation == "add":
            result.set(add(a, b))
        elif operation == "sub":
            result.set(subtract(a, b))
        elif operation == "mul":
            result.set(multiply(a, b))
        elif operation == "div":
            result.set(divide(a, b))

    except ValueError as e:
        result.set(str(e))

root = tk.Tk()
root.title("Structured Calculator")

entry1 = tk.Entry(root)
entry1.pack()

entry2 = tk.Entry(root)
entry2.pack()

result = tk.StringVar()

tk.Button(root, text="Add", command=lambda: calculate("add")).pack()
tk.Button(root, text="Subtract", command=lambda: calculate("sub")).pack()
tk.Button(root, text="Multiply", command=lambda: calculate("mul")).pack()
tk.Button(root, text="Divide", command=lambda: calculate("div")).pack()

tk.Label(root, textvariable=result).pack()

root.mainloop()