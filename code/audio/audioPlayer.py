#audioPlayer.py
#13/12/2026
# Given a path, creates a pyglet player, and plays the file. 

from pathlib import Path
import pyglet

class Player():
    def __init__(self):
        self.player = pyglet.media.Player()

    def enqueue(self, file_path:Path):
        song = pyglet.media.load(filename=str(file_path), streaming=True)
        self.player.queue(song)

    def pauseSong(self):
        self.player.pause()

    def resumeSong(self):
        self.player.play()

    def IsPlaying(self):
        return self.player._playing

    def clear(self):
        self.player.delete()
        self.player = pyglet.media.Player()

    def returnVolume(self):
        # 1.0 = 100%
        return self.player._volume

    def setVolume(self, vol:float):
        self.player.volume = vol

    def scrub(self, scrubSpot:float):
        # scrubspot is between 0.00 and 1.00
        if self.player.source is None:
            return

        songDurationFloat = float(self.player.source.duration)
        seekSpot = songDurationFloat * float(scrubSpot)
        self.player.seek(seekSpot)

    




    

