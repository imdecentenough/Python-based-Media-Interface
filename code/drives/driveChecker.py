

import platform
import drives.driveCheckerWin64 as win64
import debug.debugMessages as debugM

def getOS(debug:debugM.Messages):
    # returns the operating system used. 
    os = platform.system()
    debug.print(f"UsrOS Check:   User is using {os}")
    allDrives:list = getDrives(os, debug)
    return allDrives

def getDrives(x, debug:debugM.Messages):
    # gets a list of all drives and their types. 
    debug.print("Drive Check:   Checking all drives...")
    allDrives:list
    match x:
        case "Windows":
            # user is using a windows operating system. 
            allDrives = win64.getDrives()

            for index, driveType in enumerate(allDrives):
                if (driveType != 1):
                    indexLetter = chr(ord('A') + index)
                    driveTypeReason:str = "Unknown"
                    match (driveType):
                        case 1: driveTypeReason = "No Root Directory, or Doesn't Exist"
                        case 2: driveTypeReason = "Removable Drive"
                        case 3: driveTypeReason = "Fixed Drive"
                        case 4: driveTypeReason = "Network or Remote Drive"
                        case 5: driveTypeReason = "Optical Disc Drive"
                        case 6: driveTypeReason = "RAM disk"
                    debug.print(f"Drive Check:   drive {indexLetter} has type {driveType} : {driveTypeReason}")

    return allDrives
    
