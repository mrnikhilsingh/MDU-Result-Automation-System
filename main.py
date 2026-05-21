# main.py
# App entry point, runs GUI

import customtkinter as ctk
from gui.gui import ResultScraperGUI

if __name__ == "__main__":
    root = ctk.CTk()
    app = ResultScraperGUI(root)
    root.mainloop()
