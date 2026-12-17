# musicPlayer.py
# class for holding everything relating to the audio player. 

from audio.audioPlayer import Player
from pathlib import Path
from graphic.slider import normalSlider 

class musicPlayer():
    def __init__(self, volumeSlider:normalSlider, seekSlider:normalSlider):
        self.audioPlayer = Player()
        self._playing:bool = False

        self.volumeSlider:normalSlider = volumeSlider
        self.volumeSlider.setSlideCallback(self.onVolumeSlide)
        self.volumeFloat:float = 0.5

        self.seekSlider:normalSlider = seekSlider
        self.seekSlider.setSlideCallback(self.scrub)

        self.audioPlayer.setVolume(self.volumeFloat)

    def onVolumeSlide(self, value):
        self.volumeFloat = float(value) / 100.0
        self.audioPlayer.setVolume(self.volumeFloat)

    def loadQueue(self, fileList:list[Path]):
        for path in fileList:
            self.player.enqueue(file_path=path)

        self._playing:bool = False
        self.mainButtonPressed()

    def addToCurrentQueue(self, file_path:Path):
        self.audioPlayer.enqueue(file_path=file_path)

    def startNewQueueAndPlay(self, fileList:list[Path]):
        self.audioPlayer.clear()
        self.audioPlayer.loadQueue(self, fileList)

    def mainButtonPressed(self):
        if self._playing:
            # pause the song. 
            self.audioPlayer.pauseSong()
            self._playing = False
        else:
            # resume the song
            self.audioPlayer.resumeSong()
            self._playing = True 

    def isCurrentlyPlaying(self):
        return self._playing

    def isSelfPlayerPlaying(self):
        return self.audioPlayer.IsPlaying()

    def playSingleSong(self, file_path:Path):
        self.audioPlayer.clear()
        self.audioPlayer.enqueue(file_path=file_path)
        self.audioPlayer.resumeSong()

    def scrub(self, value):
        scrubSpot = float(value) / 100.0
        self.audioPlayer.scrub(scrubSpot)

    def onAudioSeekbarMovement(self, time:float, duration:float):
        # time is the audio player's position in the song. 
        toSetSeekbarTo:float = time / duration
        self.seekSlider.set(toSetSeekbarTo)
    