# mainAudioPage.py
# handles the elements and functions of the main audio page

from graphic.label import boldLabel, normalLabel        # for displaying a custom label
from graphic.slider import normalSlider                 # for displaying a custom slider
import tkinter as tk                                    # image element specifically
from pathlib import Path                        
from audio.audioInstance import AudioInstance           # holds metadata about audio
import sys, math
from PIL import Image, ImageTk                          # For displaying images
from config.Config import Config
from parser import ImagePrimaryColourParser as DomColor

class nowPlayingPage():
    def __init__(self, root, config:Config):
        self.root = root
        self.config = config
        self.trackAlbumArt = self.setDefaultAlbumArtToMain()                        # Album Image
        self.trackAlbumArtLabel = tk.Label(
             master=root, image=self.trackAlbumArt)   # Label for Album Art

        self.twoThirdsHeight = math.ceil((self.config.returnHeight() / 3 ) * 2) # used for calculation of art width
        
        self.trackTitleLabel = boldLabel(master=root, text="No Track Title")        # Label for Track Name
        self.trackArtistLabel = normalLabel(master=root, text="No Artist")          # Label for Artist Name
        self.trackAlbumLabel = normalLabel(master=root, text="No Album")            # Label for Album Name

        self.volumeSlider = normalSlider(master=root, length=float(config.returnWidth() / 4))            # volume slider
        self.seekSlider = normalSlider(master=root, length=float(self.twoThirdsHeight))              # seekSlider


    def incomingTrack(self, audioinstance:AudioInstance):
        self.displayPage()
        self.trackTitleLabel.updateText(audioinstance.title)
        self.trackArtistLabel.updateText(audioinstance.artist)
        self.trackAlbumLabel.updateText(audioinstance.returnAlbumAndYear())

    def setDefaultAlbumArtToMain(self):
            defaultAlbumArtPath = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[2])) / "data" / "texture" / "defaultAlbumArt.png"
            return self.setAlbumArt(defaultAlbumArtPath)

    def setAlbumArt(self, path:Path):
            if path.is_file():
                art = Image.open(path)
                if self.twoThirdsHeight > self.config.returnWidth():
                    self.twoThirdsHeight = self.config.returnWidth() - 20
                art = art.resize((self.twoThirdsHeight, self.twoThirdsHeight), Image.Resampling.LANCZOS)
                return ImageTk.PhotoImage(art)
            return None

    def setTrackAlbumArt(self, path:Path):
            albumArt = self.setAlbumArt(path)
            if albumArt is not None:
                self.trackAlbumArt = albumArt
                self.trackAlbumArtLabel.config(image=self.trackAlbumArt)
                return True
            return False

    def displayPage(self):
        self.root.grid_columnconfigure(0, weight=0)
        self.root.grid_columnconfigure(1, weight=1)
        self.trackAlbumArtLabel.grid(
            row=0, column=0, rowspan=4, sticky="nw",
            padx=(20, 6), pady=(20, 0)
        )
        self.trackTitleLabel.grid(
            row=0, column=1, sticky="w", padx=(6, 5), pady=(20, 0)
        )
        self.trackArtistLabel.grid(
            row=1, column=1, sticky="w", padx=(6, 5)
        )
        self.trackAlbumLabel.grid(
            row=2, column=1, sticky="w", padx=(6, 5)
        )
        self.volumeSlider.grid(
            row=4, column=0, sticky="nw",
            padx=(20, 6), pady=(20, 0)
        )
        self.seekSlider.grid(
            row=4, column=1, sticky="ew", padx=(6, 10), pady=(10, 0)
        )

    def undisplayPage(self):
        self.trackAlbumArtLabel.grid_forget()
        self.trackTitleLabel.grid_forget()
        self.trackArtistLabel.grid_forget()
        self.trackAlbumLabel.grid_forget()
        self.volumeSlider.grid_forget()
        self.seekSlider.grid_forget()

    def resetColourTheme(self):
            self.trackTitleLabel.configure(fg="black", bg="white")
            self.trackArtistLabel.configure(fg="black", bg="white")
            self.trackAlbumLabel.configure(fg="black", bg="white")

    def setColourTheme(self, blackText:bool, domColor:DomColor):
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

    def returnVolumeSlider(self):
        return self.volumeSlider

    def returnSeekSlider(self):
        return self.seekSlider

