
import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Python Calculator")
root.geometry("320x450")
root.resizable(False, False)

# Display screen
expression = ""

display = tk.Entry(
    root,
    font=("Arial", 22),
    justify="right",
    borderwidth=5
)
display.pack(fill="both", padx=10, pady=15, ipady=10)


# Button click function
def button_click(value):
    global expression

    if value == "C":
        expression = ""
        display.delete(0, tk.END)

    elif value == "=":
        try:
            result = eval(expression)
            display.delete(0, tk.END)
            display.insert(tk.END, str(result))
            expression = str(result)

        except Exception:
            display.delete(0, tk.END)
            display.insert(tk.END, "Error")
            expression = ""

    else:
        expression += str(value)
        display.delete(0, tk.END)
        display.insert(tk.END, expression)


# Calculator buttons
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", ".", "+"],
    ["="]
]

# Create buttons
for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")

    for item in row:
        button = tk.Button(
            frame,
            text=item,
            font=("Arial", 18),
            command=lambda x=item: button_click(x)
        )
        button.pack(
            side="left",
            expand=True,
            fill="both",
            padx=3,
            pady=3
        )

# Run application
root.mainloop()
