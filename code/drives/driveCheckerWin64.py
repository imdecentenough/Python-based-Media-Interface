import ctypes
import string


def getDrives():
    # returns a list, where every index is a letter (A -> Z) corresponding
    # to the drive (ie, drives[5] = E drive, and if drives[3] = 5, E is a CD rom drive. )
    drives = []

    # 0 = unknown
    # 1 = No root Directrory 
    # 2 = Removable Drive, like USB or Floppy
    # 3 = Fixed Drive, like internal HDD or SSD. 
    # 4 = Network / Remote Drive
    # 5 = Optical Disc Drive
    # 6 = RAM disk

    # Get bitmask of all active drives

    for letter in string.ascii_uppercase:
            drive_path = f"{letter}:\\"
            drive_type = ctypes.windll.kernel32.GetDriveTypeW(drive_path)
            drives.append(drive_type)
            x = f"{drive_path}:{drive_type}"

    return drives