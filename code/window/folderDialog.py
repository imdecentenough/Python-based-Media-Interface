from tkinter import filedialog as tkDialog

def openFolder(window):
    # Default Path:
    defaultPath:str = window.config.returnDefaultMusicLocation()

    folder = tkDialog.askdirectory(
        parent=window.root,
        title="Open a Folder", 
        initialdir=defaultPath
    )

    return folder