# Pops up a window that displays some text.

import tkinter as tk
from graphic.buttons import normalButton
from graphic.label import normalLabel

class textWindow:
    def __init__(self, message:str, title:str):
        self.root = tk.Tk()
        self.root.geometry("320x240")
        self.root.title = title

        self.messageLabel = normalLabel(master=self.root, text="This is a text. ")
        self.messageLabel.pack()

        self.exitButton = normalButton(master=self.root, text="Close", command=self.closeWindow)
        self.exitButton.pack()

    def run(self):
        self.root.mainloop()

    def closeWindow(self):
        self.root.destroy()