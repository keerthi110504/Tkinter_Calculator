import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.configure(bg="#1E1E2F")
root.resizable(True, False)

expression = ""

entry = tk.Entry(root,
                 font=("Times New Roman", 23),
                 bg="#2C2C3E",
                 fg="white",
                 bd=0,
                 justify="right")
entry.grid(row=0, column=0, columnspan=4, pady=5)


def press(val):
    global expression
    if val == "x":
        val = "*"
    expression += val
    entry.delete(0, tk.END)
    entry.insert(tk.END, expression)


def calc():
    global expression
    try:
        result = str(eval(expression))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
        expression = result
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")
        expression = ""


def clear():
    global expression
    expression = ""
    entry.delete(0, tk.END)


buttons = [
    "7","8","9","/",
    "4","5","6","x",
    "1","2","3","-",
    "0",".","=","+"
]

r = 1
c = 0

for b in buttons:
    cmd = calc if b == "=" else lambda x=b: press(x)

    btn_color = "#FF9500" if b in "+-x/=" else "#F5F5F5"
    text_color = "white" if b in "+-x/=" else "black"

    tk.Button(root,
              text=b,
              command=cmd,
              font=("Times New Roman", 13),
              width=5,
              height=2,
              bg=btn_color,
              fg=text_color,
              bd=0).grid(row=r, column=c, padx=3, pady=3)

    c += 1
    if c == 4:
        r += 1
        c = 0

tk.Button(root,
          text="C",
          command=clear,
          font=("Times New Roman", 13),
          width=22,
          height=2,
          bg="#E63946",
          fg="white").grid(row=r, column=0, columnspan=4, pady=5)

root.mainloop()
