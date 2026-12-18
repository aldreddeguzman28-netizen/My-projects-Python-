import tkinter as tk

def button_click(value):
    current = display_var.get()

    if value == "C":
        display_var.set("0")

    elif value == "=":
        try:
            result = str(eval(current))
            display_var.set(result)
        except Exception:
            display_var.set("Error")

    else:
        if current == "0" or current == "Error":
            display_var.set(value)
        else:
            display_var.set(current + value)

# Create main window
root = tk.Tk()
root.title("Tkinter Calculator")
root.geometry("320x450")
root.resizable(False, False)

# Display
display_var = tk.StringVar(value="0")

display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Arial", 24),
    justify="right",
    bd=10
)
display.pack(fill="x", padx=10, pady=10)

# Button layout
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"]
]

# Create buttons
for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")

    for label in row:
        btn = tk.Button(
            frame,
            text=label,
            font=("Arial", 18),
            command=lambda x=label: button_click(x)
        )
        btn.pack(side="left", expand=True, fill="both", padx=2, pady=2)

root.mainloop()