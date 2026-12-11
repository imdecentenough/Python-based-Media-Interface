import sys

class Messages():
    enabled:bool = False        # if false, do not run any of the messages. 
    def bootMessage(self):
        if (self.enabled):print("Starting up Media Interface")
    def setEnabled(self):
        self.enabled = True
        print("- DEBUG -")
    def print(self, x):
        if (self.enabled): 
            print(x)