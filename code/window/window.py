
import tkinter as tk
from config.Config import Config
from debug.debugMessages import Messages

class Window:
    def __init__(self, config: Config, debugM: Messages):
        self.config = config
        self.root = tk.Tk()
        self.root.title("SteelSound Interface")

        # dimensions of screen
        width = self.config.returnWidth()
        height = self.config.returnHeight()
        dimensions = f"{width}x{height}"
        debugM.print(f"Window: Opening at {dimensions}")
        self.root.geometry(dimensions)

        #the file menu for the window
        self.root.config(menu=self.initialiseFileMenu())

        label = tk.Label(self.root, text="Hello, Linux!")
        label.pack(pady=20)

    def run(self):
        self.root.mainloop()

    def initialiseFileMenu(self):
        menuBar = tk.Menu(self.root)
        fileMenuBar = tk.Menu(menuBar, tearoff=0)
        fileMenuBar.add_command(label="Open File")
        fileMenuBar.add_command(label="Open Folder")
        fileMenuBar.add_separator()
        fileMenuBar.add_command(label="Exit", command=self.root.destroy)
        menuBar.add_cascade(label="File", menu=fileMenuBar)
        return menuBar

