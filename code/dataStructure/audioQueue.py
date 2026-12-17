# audioQueue.py
# 13/12/2026
# is essentially a linked list that stores all songs to be played. 

from audio.audioInstance import AudioInstance
from pathlib import Path

class audioQueue():
    def __init__(self):
        self.audioInstanceQueue:list[AudioInstance] = []
        self.audioPathQueue:list[Path] = []

    def addToQueue(self, audioI:AudioInstance, path:Path):
        self.audioInstanceQueue.append(audioI)
        self.audioPathQueue.append(path)

    def resetAndAddToQueue(self, audioI:AudioInstance, path:Path):
        self.audioInstanceQueue.clear()
        self.audioPathQueue.clear()
        self.addToQueue(audioI=audioI, path=path)

    def printAudioInstanceQueue(self):
        for index, instance in enumerate(self.audioInstanceQueue):
            print(f"{index}: {instance.title} | {instance.artist} | {instance.album}")

    def printAudioPathQueue(self):
        for index, path in enumerate(self.audioPathQueue):
            print(f"{index}: {path}")

    def returnAudioPathQueue(self):
        return self.audioPathQueue

    