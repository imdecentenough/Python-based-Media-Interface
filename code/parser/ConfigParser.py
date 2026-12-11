from pathlib import Path
import config.Config as Config
import sys

file_path = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[2])) / "data" / "config" / "config.txt"

def throwException(message):
    print("Could not parse configuration file: " + message)

def returnConfigFromFile():
    thisConfig = Config.Config()

    with open(file_path, "r", encoding="utf-8") as configFile:
        content = configFile.read()                         # the config file is the class that holds all the currently set configuration data. 
        splitContentRemovingNewLine = content.split("\n")   # each item in this list is a line in the config file. 
        for str in splitContentRemovingNewLine:             # for every string in the splitContent list, 
            subsplit = str.split("=")                       # create a new list containing two items, the config, and the data set to it. 
            match subsplit[0]:                              # then, run a match for what it is. 
                case "screenWidth":
                    width = subsplit[1]
                    if (width.isnumeric or width < 640 or width > 7680): thisConfig.setWidth(width)
                    else:   throwException("\nWidth is not a valid number between \n640 (480p) and 7680 (8K).")
                case "screenHeight":
                    height = subsplit[1]
                    if (height.isnumeric): thisConfig.setHeight(height)
                    else:  throwException("\nHeight is not a valid number between \n480 (480p) and 4320 (8K).")
                case "fullscreen":
                    fullscreen = subsplit[1]
                    if (fullscreen == "true" or fullscreen == "false"):
                        thisConfig.setFullScreen(fullscreen)
                    else: throwException("\nFullscreen configuration needs to be either 'true' or 'false'.")
                case "debugKey":
                    debugHex = subsplit[1]
                    thisConfig.setdebug(debugHex)
                case "mode":
                    mode = subsplit[1]
                    match mode:
                        case "dark":
                            thisConfig.setMode(mode)
                        case "light":
                            thisConfig.setMode(mode)
                        case _:
                            throwException("\nInvalid Appearance Mode")
                case "defaultMusicLocation":
                    # check if the path is valid:
                    default = Path(subsplit[1])
                    isDefaultValid = default.exists()
                    if (isDefaultValid):
                        thisConfig.setDefault(subsplit[1])
                    else:
                        throwException("Value for defaultMusicLocation is invalid. ")
                case "defaultFileType":
                    leType = subsplit[1]
                    if leType == "MP3" or leType == "WAV" or leType == "FLAC":
                        thisConfig.setDefaultFileType(leType)
                    else:
                        thisConfig.setDefaultFileType("MP3")

        return thisConfig
    
if file_path.is_file():
    returnConfigFromFile()

else:
    print("The configuration file 'config.txt' does not exist, but is required to launch. \n\nPlease reinstall the software. ")
    sys.exit()




