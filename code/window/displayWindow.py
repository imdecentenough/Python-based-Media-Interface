# displayWindow.py
# is the window that is shown to the user. 

from config.Config import Config                        # to retrieve configuration data
from debug.debugMessages import Messages                # to print debug lines to console.
import tkinter as tk                                    # tkinter: main GUI for the application.  
from dataStructure.audioQueue import audioQueue         # is the queue that holds audio instances and paths. 
from audio.audioInstance import AudioInstance           # holds metadata about audio
from audio.musicPlayer import musicPlayer
import debug.debugMenuFunctions as debugMenuFunc        # allows debug specific functions to be run
from window.page.nowPlayingPage import nowPlayingPage
from window.page.libraryPage import libraryPage
from window.page.queuePage import queuePage
from graphic.label import normalLabel
from pathlib import Path
from . import fileDialog, folderDialog
import sys
from parser import ImagePrimaryColourParser as DomColor
import parser.albumArtParser as albumArtParser


class Window:
    def __init__(self, config:Config, debugM:Messages):
        self.config = config 
        self.root = tk.Tk()
        self.debugM = debugM        # debugM.print(str) prints str to command only in debug mode.

        # elements that pertain across pages
        self.currentQueue = audioQueue()
        self.defaultMusicLocation = config.returnDefaultMusicLocation()
        self.currentAM = AudioInstance()
        

        # display data
        self.root.title("SteelSound Interface")         # Window Title
        if self.config.returnFullscreen():              # Fullscreen on Boot
            self.root.attributes("-fullscreen", True)

        # Dimensions
        width = self.config.returnWidth()
        height = self.config.returnHeight()
        dimensions = f"{width}x{height}"
        self.debugM.print(f"Window: Opening at {dimensions}")
        self.root.geometry(dimensions)
        #self.root.resizable(0,0)
        
        # Menu Bar (top if the window)
        self.root.config(menu=self.initialiseMenuBar())

        # nowPlayingPage stuff
        self.libraryPage = libraryPage(root=self.root, config=self.config)
        self.queuePage = queuePage(root=self.root, config=self.config)
        self.nowPlayingPage = nowPlayingPage(self.root, self.config)
        self.nowPlayingPage.displayPage()


        self.musicPlayer = musicPlayer(self.nowPlayingPage.returnVolumeSlider(), self.nowPlayingPage.returnSeekSlider())

    def run(self):
        self.root.mainloop()

    def openFileButtonPressed(self):
            
            self.debugM.print("Window: Open File Button was Pressed. ")
            # this has the file path requested. 
            filePath = Path(fileDialog.openFile(self))
        
            if filePath.is_file():
                self.debugM.print("Window: The requested file was a valid file. ")
                self.debugM.print(f"Window: file path is: {filePath}")
                self.currentAM.createAudioInstance(filePath)
        
                # If there is not a audio instance, use default data. 
                if self.currentAM.isNone():
                    self.currentAM.title = filePath.name
                    self.currentAM.artist = "No Artist"
                    self.currentAM.album = "No Album"

                # Adding song to queue
                self.currentQueue.addToQueue(self.currentAM, filePath)
                self.debugM.print(f"Added {self.currentAM.title} to queue.")

                self.nowPlayingPage.seekSlider.set(0)
                self.musicPlayer.playSingleSong(file_path=filePath)

                self.root.title(self.currentAM.title)

                # func: hide current page

                self.nowPlayingPage.incomingTrack(self.currentAM)
        
                # updating image art
                albumArtPath = albumArtParser.extractAlbumArt(filePath, self.currentAM)
                if albumArtPath is None:
                    defaultAlbumArtPath = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[2])) / "data" / "texture" / "defaultAlbumArt.png"
                    self.nowPlayingPage.setTrackAlbumArt(defaultAlbumArtPath)
                    self.root.configure(bg="white")
                    self.nowPlayingPage.resetColourTheme()
                else:
                    self.nowPlayingPage.setTrackAlbumArt(albumArtPath)
                    self.setColourTheme(albumArtPath)       # Changing backgrounds for everything (window, labels)

    def openFolderButtonPressed(self):
        self.debugM.print("Window: Open Folder Button was Pressed. ")
        folderRequested = Path(folderDialog.openFolder(self))
        print(folderRequested)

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
        self.nowPlayingPage.setColourTheme(blackText, domColor)

    def nowPlayingPage(self):
        self.libraryPage.undisplayPage()
        self.queuePage.undisplayPage()
        self.nowPlayingPage.displayPage()

    def libraryPage(self):
        self.nowPlayingPage.undisplayPage()
        self.queuePage.undisplayPage()
        self.libraryPage.displayPage()

    def queuePage(self):
        self.nowPlayingPage.undisplayPage()
        self.libraryPage.undisplayPage()
        self.queuePage.displayPage()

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
        fileMenuBar.add_command(label="**Extract Disc")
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
        menuMenuBar.add_command(label="Now Playing", command=self.nowPlayingPage)
        menuMenuBar.add_command(label="Queue", command=self.queuePage)
        menuMenuBar.add_command(label="Library", command=self.libraryPage)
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


