
import tkinter as tk
from config.Config import Config
from debug.debugMessages import Messages
from graphic.buttons import normalButton
from pathlib import Path                    # So we can verify the user requested file is an actual file
from . import fileDialog
import os
from audio.audioInstance import AudioInstance as audioInstance

class Window:
    def __init__(self, config: Config, debugM: Messages):
        self.config = config
        self.root = tk.Tk()
        self.currentAudioInstance = audioInstance()
        self.debugM = debugM
        self.root.title("SteelSound Interface")

        # dimensions of screen
        width = self.config.returnWidth()
        height = self.config.returnHeight()
        dimensions = f"{width}x{height}"
        self.debugM.print(f"Window: Opening at {dimensions}")
        self.root.geometry(dimensions)

        #the file menu for the window
        self.root.config(menu=self.initialiseFileMenu())

        #Open File Button
        #self.openFileButton = normalButton( master=self.root,text="Open File",command=self.openFileButtonPressed)
        #self.openFileButton.pack(pady=10)

    def run(self):
        self.root.mainloop()

    def openFileButtonPressed(self):
        self.debugM.print("Window: Open File Button was Pressed. ")
        # this has the file path requested. 
        filePath = Path(fileDialog.openFile(self))

        if filePath.is_file():
            self.debugM.print("Window: The requested file was a valid file. ")
            self.debugM.print(f"Window: file path is: {filePath}")
            self.currentAudioInstance = audioInstance()
            self.currentAudioInstance.createAudioInstance(filePath)
            self.currentAudioInstance.printAllMetadata()
        

    def initialiseFileMenu(self):
        menuBar = tk.Menu(self.root)
        menuBar = tk.Menu(self.root)
        fileMenuBar = tk.Menu(menuBar, tearoff=0)
        fileMenuBar.add_command(label="Open File", command=self.openFileButtonPressed)
        fileMenuBar.add_command(label="Open Folder")
        fileMenuBar.add_separator()
        fileMenuBar.add_command(label="Exit", command=self.root.destroy)
        menuBar.add_cascade(label="File", menu=fileMenuBar)
        return menuBar

