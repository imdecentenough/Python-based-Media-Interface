from mutagen import File 
from pathlib import Path
from audio.audioInstance import AudioInstance
import sys
import hashlib # hashing album covers for easy lookup. 

# albumArtParser.py
# 12/12/2026
# This class handles receiving the album art contained within a MP3/FLAC. 

def extractAlbumArt(path, AudioInstance:AudioInstance):
    # returns an image usable in window.py
    outputPath = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[2])) / "data" / "cachedAlbumArt"

    # checks if the image already exists, and if so, return it. 
    hashValue = f"{AudioInstance.artist}{AudioInstance.album}"              # string format: artistNameAlbumName
    hashValue = hashlib.sha256(hashValue.encode("utf-8")).hexdigest()       # hashes the string in sha256. same result each time. 
    hashValue = f"{hashValue}.jpg"
    outputPath = Path(f"{outputPath}/{hashValue}")
    if (outputPath.is_file() == True):
        return outputPath


    audio = File(path)
    imageData = None
    audioFileType = Path(path).suffix
    match(audioFileType):
        case ".wav" | ".WAV" :
            # User has uploaded a WAV. 
            return None
        
        case ".mp3" | ".MP3" :
            # User has uploaded a MP3. 
            if hasattr(audio, "tags") and audio.tags:
                for key in audio.tags.keys():
                    if key.startswith("APIC"):
                        imageData = audio.tags[key].data
                        break

        case ".flac" | ".FLAC" :
            # user has uploaded a FLAC.
                if not imageData and hasattr(audio, "pictures") and audio.pictures:
                    imageData = audio.pictures[0].data

    if imageData:
        with open(outputPath, "wb") as img_file:
            img_file.write(imageData)
        return outputPath
    else:
        #No embedded album art was found. 
        return None

    

