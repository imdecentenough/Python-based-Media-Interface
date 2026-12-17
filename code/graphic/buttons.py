import customtkinter as ctk # This is the library that supports custom modifications to tkinter objects. 
import tkinter as tk        # standard tkinter library

class normalButton(tk.Button):
    # this class handles all styling and hover logic inside a custom button. 
    # the window only has to pass text and callback functions. 
    def __init__(self, master, text, command=None, **kwargs):
        super().__init__(
            master,
            text=text,
            command=command,
            bg="#777777",
            fg="white",                       # text colour
            activebackground="#646464",
            activeforeground="#FFFFFF",         # colour to change to once clicked on
            font=("Helvetica", 11, "bold"),
            bd=0,
            padx=20,
            pady=10,
            cursor="hand2",
            **kwargs  # Allows passing extra standard tk.Button arguments if needed
        )
        self.default_bg = "#777777"
        self.hover_bg = "#9B9B9B"              # color for hovering over the button

        # Bind hover states internally
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)

    def _on_enter(self, event):
        self.config(bg=self.hover_bg)

    def _on_leave(self, event):
        self.config(bg=self.default_bg)

class driveSelectButtonSmall(tk.Button):
    # for library page, selecting this opens the page for the drive song selection. 
    def __init__(self, master, text, command=None, **kwargs):
        super().__init__(
            master,
            text=text,
            command=command,
            bg="#000000",
            fg="white",                       # text colour
            activebackground="#4D4D4D",
            activeforeground="#FFFFFF",         # colour to change to once clicked on
            font=("Helvetica", 9, "bold"),
            bd=0,
            padx=5,
            pady=5,
            cursor="hand2",
            **kwargs  # Allows passing extra standard tk.Button arguments if needed
        )
        self.default_bg = "#000000"
        self.hover_bg = "#1B1B1B"              # color for hovering over the button

        # Bind hover states internally
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)

    def _on_enter(self, event):
        self.config(bg=self.hover_bg)

    def _on_leave(self, event):
        self.config(bg=self.default_bg)