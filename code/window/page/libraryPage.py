# libraryPage.py
# displays the user's current music collection and allows selection of songs. 

from config.Config import Config            # importing user preferences
from graphic.buttons import normalButton, driveSelectButtonSmall

class libraryPage():
    def __init__(self, root, config:Config):
        self.root = root
        self.config = config
        self.button = driveSelectButtonSmall(master=root, text="C:/")

    def displayPage(self):
        self.root.grid_columnconfigure(0, weight=0)
        self.button.grid( row=0, column=0, sticky="e", padx=(6, 5), pady=(20, 0))

    def undisplayPage(self):
        self.button.grid_forget()