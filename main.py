import tkinter as t
from tkinter.ttk import *
from gui import MainWindow, MainApplicationLayout
if __name__ == "__main__":
    window = MainWindow("640x570", "NSLookup GUI")
    MainApplicationLayout(window).pack()
    window.mainloop()
