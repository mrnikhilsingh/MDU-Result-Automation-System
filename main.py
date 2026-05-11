# main.py
# App entry point, runs GUI

import tkinter as tk
from gui.gui import ResultScraperGUI

if __name__ == "__main__":
    root = tk.Tk()
    app = ResultScraperGUI(root)
    root.mainloop()
