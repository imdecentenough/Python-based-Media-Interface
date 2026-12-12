from pathlib import Path

from tinytag import TinyTag

class AudioInstance:
    isCreated:bool = False
    album = ""
    albumartist = ""
    artist = ""
    disc = 0
    discTotal = 0
    genre = ""
    title = ""
    track = 0
    trackTotal = 0
    year = ""

    def createAudioInstance(self, url: str | Path):
        song = TinyTag.get(str(url))
        # Initialising Values
        self.album = song.album
        self.albumartist = song.albumartist
        self.artist = song.artist
        self.disc = song.disc
        self.discTotal = song.disc_total
        self.genre = song.genre
        self.title = song.title
        self.track = song.track
        self.trackTotal = song.track_total
        self.year = song.year


    def printAllMetadata(self):
        print(self.track)
        print(self.title)
        print(self.artist)

    def returnAlbumAndYear(self):
        if self.year is None:
            return self.album
        else:
            releaseYear = self.year.split("-")
            return f"{self.album} ({releaseYear[0]})"

    def returnAllStringMetadata(self):
        list = [
            self.album,
            self.albumartist,
            self.artist,
            self.genre,
            self.title,
            #self.songFormat
        ]
        return list

    def isNone(self):
        if self.album is None and self.artist is None and self.title is None:
            return True
        else:
            return False

    