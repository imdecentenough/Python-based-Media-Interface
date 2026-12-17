# queuePage.py
# displays the user's currently playing queue and all songs in it. 

from config.Config import Config
from graphic.label import boldLabel

class queuePage():
    def __init__(self, root, config:Config):
        self.root = root
        self.config = config
        self.label = boldLabel(master=self.root, text="queue page")

    def displayPage(self):
        self.root.grid_columnconfigure(0, weight=0)
        self.label.grid( row=0, column=0, sticky="e", padx=(6, 5), pady=(20, 0))
    
    def undisplayPage(self):
        self.label.grid_forget()    