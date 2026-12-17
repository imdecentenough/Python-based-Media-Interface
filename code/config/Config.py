import sys

class Config():
    # objects
    screenWidth = 1920
    screenHeight = 1080
    fullscreen = False
    mode = "dark"
    debug:bool = False
    triedDebug:bool = False
    defaultMusicLocation:str 
    defaultFileType:str
    dominantColour:str

    # set methods
    def setWidth(self, w):
        width = int(w)
        self.screenWidth = width
    def setHeight(self, h):
        height = int(h)
        self.screenHeight = height
    def setFullScreen(self, s):
        if (s == "true"):
              self.fullscreen = True
        else: self.fullscreen = False
    def setMode(self, m): self.mode = m
    def setDefault(self, m): self.defaultMusicLocation = m
    def setdebug(self, hex):
        if (self.triedDebug == False):
            text:str = "I'll follow you down 'til the sound of my voice will haunt you" # god i love silver springs
            hextext:str = text.encode("utf-8").hex()
            if (hextext == hex):
                self.debug = True
            self.triedDebug = True
    def setDefaultFileType(self, m): self.defaultFileType = m
    def setDomColor(self, d:str):    self.dominantColour = d
    
    # def return methods
    def returnWidth(self):                  return self.screenWidth
    def returnHeight(self):                 return self.screenHeight
    def returnFullscreen(self):             return self.fullscreen
    def returnMode(self):                   return self.mode
    def returnDebug(self):                  return self.debug
    def returnDefaultMusicLocation(self):   return self.defaultMusicLocation
    def returnDefaultFileType(self):        return self.defaultFileType
    def returnDomColor(self):               return self.dominantColour



    