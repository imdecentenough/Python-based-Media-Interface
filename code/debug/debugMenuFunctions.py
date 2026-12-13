from pathlib import Path 
import sys
from debug.debugMessages import Messages as DebugM

def returnCurrentScreenSize(window):
   window.root.update_idletasks()
   screenWidth = window.root.winfo_width()
   screenHeight = window.root.winfo_height()
   window.debugM.print(f"Current screen size: {screenWidth}x{screenHeight}")

def clearCachedAlbumArt(debugM:DebugM):
   # Be sure to run this before pushing a commit - we cant upload copyrighted album art. 
   
   cachedAlbumArtPath = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[2])) / "data" / "cachedAlbumArt"
   # Deletes every file in this directory. Bypasses recycle bin. 
   for item in cachedAlbumArtPath.iterdir():
      if item.is_file():
         debugM.print(f"Deleting {item.name}")
         item.unlink()

