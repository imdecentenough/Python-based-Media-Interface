from tkinter import filedialog as tkFileDialog

def openFile(window):
        # Default path:
        defaultPath:str = window.config.returnDefaultMusicLocation()

        # Default File Extension:
        defaultFileType:str = window.config.returnDefaultFileType()

        # tuple for holding file extensions. 
        fileTypes:tuple 

        match (defaultFileType):
            case "MP3":
                fileTypes = (
                    ("MP3 Audio Files", "*.mp3"),
                    ("WAV Audio Files", "*.wav"), 
                    ("FLAC Audio Files", "*.flac")
                )
            case "WAV":
                fileTypes = (
                    ("WAV Audio Files", "*.wav"),
                    ("MP3 Audio Files", "*.mp3"), 
                    ("FLAC Audio Files", "*.flac")
                )
            case "FLAC":
                fileTypes = (
                    ("FLAC Audio Files", "*.flac"),
                    ("MP3 Audio Files", "*.mp3"),
                    ("WAV Audio Files", "*.wav")
                )
                

        # opens a file dialog window and gets a file path with requested file path. 
        filePath = tkFileDialog.askopenfilename(
            parent=window.root,
            title="Open a file",
            initialdir=defaultPath,
            filetypes=fileTypes
        )

        return filePath