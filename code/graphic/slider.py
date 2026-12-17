# slider.py
# creates a custom slider object to be used in a tkinter window

import tkinter as tk

class normalSlider(tk.Scale):
    def onSlide(self, value):
        if self.slideCallback is not None:
            self.slideCallback(value)

    def setSlideCallback(self, callback):
        self.slideCallback = callback
        
    def __init__(self, master, length:float):
        self.slideCallback = None

        super().__init__(
            master=master, 
            from_=0,
            to=100,
            orient="horizontal",
            length=length,
            tickinterval=0,
            command=self.onSlide,
            showvalue=False
        )
        self.set(50)



