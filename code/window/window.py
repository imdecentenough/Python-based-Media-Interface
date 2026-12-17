
import tkinter as tk
from config.Config import Config
from debug.debugMessages import Messages
import debug.debugMenuFunctions as debugMenuFunc
from graphic.label import normalLabel, boldLabel
from graphic.slider import normalSlider
from pathlib import Path                    # So we can verify the user requested file is an actual file
from . import fileDialog, folderDialog
from parser import ImagePrimaryColourParser as DomColor
import os, sys, math
from audio.audioInstance import AudioInstance as audioInstance
from audio.musicPlayer import musicPlayer
from PIL import Image, ImageTk
import parser.albumArtParser as albumArtParser
from dataStructure.audioQueue import audioQueue
from .textWindow import textWindow

class Window:
    def __init__(self, config: Config, debugM: Messages):
        self.config = config
        self.root = tk.Tk()

        self.currentQueue = audioQueue()
        self.lastLocation = config.returnDefaultMusicLocation()
        self.currentAudioInstance = audioInstance()
        self.debugM = debugM
        self.root.title("SteelSound Interface")
        if self.config.returnFullscreen():
            self.root.attributes("-fullscreen", True)

        # dimensions of screen
        width = self.config.returnWidth()
        height = self.config.returnHeight()
        dimensions = f"{width}x{height}"
        
        self.debugM.print(f"Window: Opening at {dimensions}")
        self.root.geometry(dimensions)
        #self.root.resizable(0,0)

        #the file menu for the window
        self.root.config(menu=self.initialiseMenuBar())
            # Images

        # Album Image
        
        self.trackAlbumArt = self.setDefaultAlbumArtToMain()

        # Label for Album Art
        self.trackAlbumArtLabel = tk.Label(master=self.root, image=self.trackAlbumArt)
        self.trackAlbumArtLabel.pack(pady=(20, 0))

            # Labels

        # Label for Track Name
        self.trackTitleLabel = boldLabel(master=self.root, text="No Track Title")
        self.trackTitleLabel.pack()

        # Label for Artist Name
        self.trackArtistLabel = normalLabel(master=self.root, text="No Artist")
        self.trackArtistLabel.pack()

        # Label for Album Name
        self.trackAlbumLabel = normalLabel(master=self.root, text="No Album")
        self.trackAlbumLabel.pack()

        # volume slider
        self.volumeSlider = normalSlider(master=self.root, length=float(self.config.returnWidth() / 2))

        # Music Player - IMPORTANT! -
        self.musicPlayer = musicPlayer(self.volumeSlider)

    def run(self):
        self.root.mainloop()

    def setDefaultAlbumArtToMain(self):
        defaultAlbumArtPath = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[2])) / "data" / "texture" / "defaultAlbumArt.png"
        return self.setAlbumArt(defaultAlbumArtPath)

    def setAlbumArt(self, path:Path):
        if path.is_file():
            self.debugM.print(f"Window: {path} exists and is found. ")
            art = Image.open(path)
            twoThirdsHeight = math.ceil((self.config.returnHeight() / 3 ) * 2)
            if twoThirdsHeight > self.config.returnWidth():
                twoThirdsHeight = self.config.returnWidth() - 20
            art = art.resize((twoThirdsHeight, twoThirdsHeight), Image.Resampling.LANCZOS)
            img = ImageTk.PhotoImage(art)
            return img
        else:
            self.debugM.print("Window: Cannot find album art. ")

    def openFileButtonPressed(self):
        self.debugM.print("Window: Open File Button was Pressed. ")
        # this has the file path requested. 
        filePath = Path(fileDialog.openFile(self))

        if filePath.is_file():
            self.debugM.print("Window: The requested file was a valid file. ")
            self.debugM.print(f"Window: file path is: {filePath}")
            self.currentAudioInstance = audioInstance()
            self.currentAudioInstance.createAudioInstance(filePath)

            # If there is not a audio instance, use default data. 
            if self.currentAudioInstance.isNone():
                self.currentAudioInstance.title = filePath.name
                self.currentAudioInstance.artist = "No Artist"
                self.currentAudioInstance.album = "No Album"

            # Adding song to queue
            self.currentQueue.addToQueue(self.currentAudioInstance, filePath)
            self.debugM.print(f"Added {self.currentAudioInstance.title} to queue.")

            self.musicPlayer.playSingleSong(file_path=filePath)

            self.trackTitleLabel.updateText(self.currentAudioInstance.title)
            self.trackArtistLabel.updateText(self.currentAudioInstance.artist)
            self.trackAlbumLabel.updateText(self.currentAudioInstance.returnAlbumAndYear())

            # updating image art
            albumArtPath = albumArtParser.extractAlbumArt(filePath, self.currentAudioInstance)
            if albumArtPath is None:
                self.trackAlbumArt = self.setDefaultAlbumArtToMain()
                self.resetColourTheme()
            else:
                self.trackAlbumArt = self.setAlbumArt(albumArtPath)
                self.trackAlbumArtLabel.config(image=self.trackAlbumArt)
                self.setColourTheme(albumArtPath)       # Changing backgrounds for everything (window, labels)

    def openFolderButtonPressed(self):
        self.debugM.print("Window: Open Folder Button was Pressed. ")
        folderRequested = Path(folderDialog.openFolder(self))
        print(folderRequested)

    def resetColourTheme(self):
        self.trackTitleLabel.configure(fg="black", bg="white")
        self.trackArtistLabel.configure(fg="black", bg="white")
        self.trackAlbumLabel.configure(fg="black", bg="white")
        self.root.configure(bg="White")


    def setColourTheme(self, albumArtPath:str):
        domColor = DomColor.getDomColor(albumArtPath)
        blackText:bool = True

        # Determining if colour is best for white or black text.
        # #4F4F4F is the best colour i would choose for white text. 

        domColorRedHex = domColor[1:3]          # Red Values
        domColorGreenHex = domColor[3:5]        # Green Values
        domColorBlueHex = domColor[5:7]         # Blue Values


        if (domColorRedHex[0].isdigit() and domColorGreenHex[0].isdigit() and domColorBlueHex[0].isdigit()):
            if int(domColorGreenHex[0]) < 6 and int(domColorRedHex[0]) < 6 and int(domColorBlueHex[0]) < 6:
                blackText = False


        self.root.configure(bg=domColor)
        self.trackTitleLabel.configure(bg=domColor)
        self.trackAlbumLabel.configure(bg=domColor)
        self.trackArtistLabel.configure(bg=domColor)
        self.volumeSlider.configure(bg=domColor)

        if blackText is False:
            self.trackTitleLabel.configure(fg="white")
            self.trackArtistLabel.configure(fg="white")
            self.trackAlbumLabel.configure(fg="white")
            self.volumeSlider.configure(fg="white")
        else:
            self.trackTitleLabel.configure(fg="black")
            self.trackArtistLabel.configure(fg="black")
            self.trackAlbumLabel.configure(fg="black")
            self.volumeSlider.configure(fg="black")

    def initialiseMenuBar(self):
        menuBar = tk.Menu(self.root)

            # File Menu:
        # Open File
        # Open Folder
        # -----------
        # Play Disc
        # Extract Disc
        # Burn to Disc
        # -----------

        # No asterix means button is operational. 
        # One asterix (*) means button is not fully operational, but is in development. 
        # Two asterix (**) means button does not work. 
        
        fileMenuBar = tk.Menu(menuBar, tearoff=0)
        fileMenuBar.add_command(label="Open File", command=self.openFileButtonPressed)
        fileMenuBar.add_command(label="*Open Folder", command=self.openFolderButtonPressed)
        fileMenuBar.add_separator()
        fileMenuBar.add_command(label="**Play Disc")
        fileMenuBar.add_command(label="**Extract Disc", command=self.extractDiscMenu)
        fileMenuBar.add_command(label="**Burn to Disc")
        fileMenuBar.add_separator()
        fileMenuBar.add_command(label="Exit", command=self.root.destroy)
        menuBar.add_cascade(label="File", menu=fileMenuBar)

            # Menu menu:
        # Queue
        # Library
        # Playlist
        # Notes
        menuMenuBar = tk.Menu(menuBar, tearoff=0)
        menuMenuBar.add_command(label="Now Playing")
        menuMenuBar.add_command(label="Queue")
        menuMenuBar.add_command(label="Library")
        menuMenuBar.add_command(label="Playlist")
        menuMenuBar.add_command(label="Notes")
        menuBar.add_cascade(label="Menu", menu=menuMenuBar)

        # Debug Menu
        if (self.debugM.enabled):
            debugMenuBar = tk.Menu(menuBar, tearoff=0)

            debugMenuBar.add_command(
                label="Get Screen Size",
                command=lambda: debugMenuFunc.returnCurrentScreenSize(self),
            )

            debugMenuBar.add_separator()

            debugMenuBar.add_command(
                label="Clear Cached Album Art",
                command=lambda: debugMenuFunc.clearCachedAlbumArt(self.debugM),
            )
            menuBar.add_cascade(label="Debug", menu=debugMenuBar)

        return menuBar

    def extractDiscMenu(self):

        for widget in self.root.winfo_children():
            if widget.widgetName != "menu":
                widget.destroy()

        self.root.geometry("400x300")

        newWindow = textWindow(message="message", title="testMessageWindow")
        newWindow.run()


