import tkinter as tk
import math


# ---------- FUNCTIONS ----------

def add_to_screen(value):
    screen.insert(tk.END, value)

def clear_screen():
    screen.delete(0, tk.END)

def backspace():
    current = screen.get()
    screen.delete(0, tk.END)
    screen.insert(0, current[:-1])

def compute():
    try:
        result = eval(screen.get())
        clear_screen()
        screen.insert(0, result)
    except:
        clear_screen()
        screen.insert(0, "Error")

def square():
    try:
        value = float(screen.get())
        result = value ** 2
        clear_screen()
        screen.insert(0, result)
    except:
        clear_screen()
        screen.insert(0, "Error")

def square_root():
    try:
        value = float(screen.get())
        if value < 0:
            raise ValueError
        result = math.sqrt(value)
        clear_screen()
        screen.insert(0, result)
    except:
        clear_screen()
        screen.insert(0, "Error")


# ---------- WINDOW SETUP ----------

root = tk.Tk()
root.title("Pink Calculator")
root.geometry("380x520")
root.configure(bg="white")

# ---------- CENTERING FRAME ----------

container = tk.Frame(root, bg="black")
container.pack(expand=True)

# ---------- BORDER FRAME (THIS IS THE BORDER) ----------

border_frame = tk.Frame(
    container,
    bg="black",
    highlightbackground="deeppink",   # border color
    highlightthickness=3,         # border thickness
    padx=15,                      # space inside border
    pady=15
)
border_frame.pack()

# ---------- DISPLAY ----------

screen = tk.Entry(
    border_frame,
    font=("Arial", 20),
    justify="right",
    bg="black",
    fg="pink",
    insertbackground="pink",
    bd=0
)
screen.grid(row=0, column=0, columnspan=4, padx=10, pady=15)

# ---------- BUTTON STYLE ----------

btn_style = {
    "font": ("Arial", 14),
    "width": 6,
    "height": 2
}

# ---------- BUTTONS ----------

buttons = [
    ('x²',1,0), ('√',1,1), ('%',1,2), ('/',1,3),
    ('7',2,0), ('8',2,1), ('9',2,2), ('*',2,3),
    ('4',3,0), ('5',3,1), ('6',3,2), ('-',3,3),
    ('1',4,0), ('2',4,1), ('3',4,2), ('+',4,3),
    ('.',5,0), ('0',5,1)
]


operators = ['+', '-', '*', '/', '%']

for (text, r, c) in buttons:
    if text == 'x²':
        command = square
        bg_color = "hot pink"
    elif text == '√':
        command = square_root
        bg_color = "hot pink"
    elif text in operators:
        command = lambda x=text: add_to_screen(x)
        bg_color = "hot pink"
    else:
        command = lambda x=text: add_to_screen(x)
        bg_color = "pink"

    tk.Button(
        border_frame,
        text=text,
        command=command,
        bg=bg_color,
        fg="black",
        bd=0,
        **btn_style
    ).grid(row=r, column=c, padx=5, pady=5)


# ---------- SPECIAL BUTTONS ----------

tk.Button(
    border_frame,
    text="C",
    command=clear_screen,
    bg="hot pink",
    fg="black",
    font=("Arial", 14),
    height=2,
    width=6,
    bd=0
).grid(row=5, column=2, padx=5, pady=10)

tk.Button(
    border_frame,
    text="⌫",
    command=backspace,
    bg="hot pink",
    fg="black",
    font=("Arial", 14),
    height=2,
    width=6,
    bd=0
).grid(row=5, column=3, padx=5, pady=10)

tk.Button(
    border_frame,
    text="=",
    command=compute,
    bg="deeppink",
    fg="black",
    font=("Arial", 14),
    height=2,
    bd=0
).grid(row=6, column=1, columnspan=2, sticky="we", padx=5, pady=10)
root.mainloop()
