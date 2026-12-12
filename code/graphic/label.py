import tkinter as tk

# label.py
# 12/12/2026
# This class handles custom label formatting. 

class normalLabel(tk.Label):
    def __init__(self, master, text):
        super().__init__(
            # custom label parameters
            master, 
            text=text,
            fg="black",
            font=("Helvetica", 11, "normal"),
            bd=0,
            padx=20,
            pady=10,
        )

    def updateText(self, text):
        self.config(text=text)
        self.update()

class boldLabel(tk.Label):
    def __init__(self, master, text):
        super().__init__(
            # custom label parameters
            master, 
            text=text,
            fg="black",
            font=("Helvetica", 14, "bold"),
            bd=0,
            padx=20,
            pady=10,
        )

    def updateText(self, text):
        self.config(text=text)
        self.update()
