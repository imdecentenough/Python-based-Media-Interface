# Interface.py
# 10/12/2026

# Essentially the main executable of the interface. It first checks if the 
# config is valid, and then opens the program in a window. 
import sys
import parser.ConfigParser as confPars   # config parser
import debug.debugMessages as debug     # debug messages (if debug mode is set to ON, display debug messages. )
import config.Config as conf
import drives.driveChecker as driveCheck
import window.displayWindow as window


syscon:conf = confPars.returnConfigFromFile()

if (type(syscon) != conf.Config):       # testing to see if the syscon is a valid configuration file. 
    sys.exit()

# by this point, we have validated that syscon is a config file. 
debugM = debug.Messages()
if (syscon.returnDebug()): 
    debugM.setEnabled()
    
debugM.print("Successful config parsing, launching application...")
allDrives:list = driveCheck.getOS(debugM)

main_window = window.Window(syscon, debugM)
main_window.run()

