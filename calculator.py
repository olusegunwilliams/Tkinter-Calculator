import tkinter as tk
from tkinter import messagebox

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Calculator")
        self.root.geometry("300x400")

        self.expression = ""
        self.input_text = tk.StringVar()

        # Display screen
        input_frame = self.create_display()
        input_frame.pack(side=tk.TOP)

        # Buttons
        btns_frame = self.create_buttons()
        btns_frame.pack()

    def create_display(self):
        frame = tk.Frame(self.root, bd=0, highlightbackground="black", highlightcolor="black", highlightthickness=1)
        input_field = tk.Entry(frame, font=('arial', 18, 'bold'), textvariable=self.input_text, width=50, bg="#eee", bd=0, justify=tk.RIGHT)
        input_field.grid(row=0, column=0)
        input_field.pack(ipady=10)
        return frame

    def create_buttons(self):
        frame = tk.Frame(self.root)
        
        # Button layout
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3),
        ]

        for (text, row, col) in buttons:
            self.create_button(frame, text, row, col)
            
        return frame

    def create_button(self, frame, text, row, col):
        if text == "=":
            btn = tk.Button(frame, text=text, fg="black", width=10, height=3, bd=0, bg="#eee", cursor="hand2",
                            command=lambda: self.btn_equal())
            btn.grid(row=row, column=col, padx=1, pady=1)
        elif text == "C":
            btn = tk.Button(frame, text=text, fg="black", width=10, height=3, bd=0, bg="#fcc", cursor="hand2",
                            command=lambda: self.btn_clear())
            btn.grid(row=row, column=col, padx=1, pady=1)
        else:
            btn = tk.Button(frame, text=text, fg="black", width=10, height=3, bd=0, bg="#fff", cursor="hand2",
                            command=lambda: self.btn_click(text))
            btn.grid(row=row, column=col, padx=1, pady=1)

    def btn_click(self, item):
        self.expression = self.expression + str(item)
        self.input_text.set(self.expression)

    def btn_clear(self):
        self.expression = ""
        self.input_text.set("")

    def btn_equal(self):
        try:
            result = str(eval(self.expression))
            self.input_text.set(result)
            self.expression = result
        except Exception:
            self.input_text.set("Error")
            self.expression = ""

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
