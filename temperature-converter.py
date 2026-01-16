import tkinter as tk

# ---------- FUNCTIONS ----------

def convert():
    try:
        value = float(entry.get())
        from_unit = from_var.get()
        to_unit = to_var.get()

        if from_unit == to_unit:
            result = value

        elif from_unit == "Celsius" and to_unit == "Fahrenheit":
            result = (value * 9/5) + 32

        elif from_unit == "Fahrenheit" and to_unit == "Celsius":
            result = (value - 32) * 5/9

        elif from_unit == "Celsius" and to_unit == "Kelvin":
            result = value + 273.15

        elif from_unit == "Kelvin" and to_unit == "Celsius":
            result = value - 273.15

        elif from_unit == "Fahrenheit" and to_unit == "Kelvin":
            result = (value - 32) * 5/9 + 273.15

        elif from_unit == "Kelvin" and to_unit == "Fahrenheit":
            result = (value - 273.15) * 9/5 + 32

        result_label.config(text=f"{result:.2f} {to_unit}")

    except:
        result_label.config(text="Error")


# ---------- WINDOW SETUP ----------

root = tk.Tk()
root.title("Pink Temperature Converter")
root.geometry("380x420")
root.configure(bg="white")

# ---------- CENTERING FRAME ----------

container = tk.Frame(root, bg="black")
container.pack(expand=True)

# ---------- BORDER FRAME ----------

border_frame = tk.Frame(
    container,
    bg="black",
    highlightbackground="deeppink",
    highlightthickness=3,
    padx=20,
    pady=20
)
border_frame.pack()

# ---------- TITLE ----------

title = tk.Label(
    border_frame,
    text="Temperature Converter",
    font=("Arial", 16, "bold"),
    bg="black",
    fg="pink"
)
title.grid(row=0, column=0, columnspan=2, pady=15)

# ---------- INPUT ----------

# ---------- ENTRY BORDER ----------

entry_border = tk.Frame(
    border_frame,
    bg="black",
    highlightbackground="deeppink",
    highlightthickness=2,
    padx=5,
    pady=5
)
entry_border.grid(row=1, column=0, columnspan=2, pady=15)

entry = tk.Entry(
    entry_border,
    font=("Arial", 16),
    justify="center",
    bg="black",
    fg="pink",
    insertbackground="pink",
    bd=0,
    width=18
)
entry.pack()


# ---------- UNIT SELECTION ----------

units = ["Celsius", "Fahrenheit", "Kelvin"]

from_var = tk.StringVar(value="Celsius")
to_var = tk.StringVar(value="Fahrenheit")

from_menu = tk.OptionMenu(border_frame, from_var, *units)
from_menu.config(bg="hot pink", fg="black", bd=0, width=15)
from_menu.grid(row=2, column=0, pady=10, padx=5)

to_menu = tk.OptionMenu(border_frame, to_var, *units)
to_menu.config(bg="hot pink", fg="black", bd=0, width=15)
to_menu.grid(row=2, column=1, pady=10, padx=5)

# ---------- CONVERT BUTTON ----------

convert_btn = tk.Button(
    border_frame,
    text="Convert",
    command=convert,
    bg="deeppink",
    fg="black",
    font=("Arial", 14),
    height=2,
    width=20,
    bd=0
)
convert_btn.grid(row=3, column=0, columnspan=2, pady=20)

# ---------- RESULT DISPLAY ----------

result_label = tk.Label(
    border_frame,
    text="Result",
    font=("Arial", 14),
    bg="black",
    fg="pink"
)
result_label.grid(row=4, column=0, columnspan=2, pady=10)

root.mainloop()
