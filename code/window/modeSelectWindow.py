# modeSelectWindow.py
# pops up when the config has not specified a display mode (remote-friendly or pc-friendly) to run in .
# added 19/12/2026
from config.Config import Config                        # to retrieve configuration data
from debug.debugMessages import Messages                # to print debug lines to console.

class Window:
    def __init__(self, config:Config, debugM:Messages):
        # initialiser
