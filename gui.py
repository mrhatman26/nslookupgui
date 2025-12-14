import tkinter as t
from tkinter.ttk import *
from widgets import *
from button_funcs import button_exit, button_about, button_execute, button_copy
class MainWindow(t.Tk):
    def __init__(self, resolution, title):
        t.Tk.__init__(self)
        self.geometry(resolution)
        self.title(title)
        self.resizable(False, False)

class MainApplicationLayout(t.Frame):
    def __init__(self, parent):
        t.Frame.__init__(self)
        self.parent = parent
        #Input Frame
        self.input_frame = Frame(self.parent, True)
        self.address_label = Label(self.input_frame, "URL/Address:")
        self.address_box = Entry(self.input_frame, "center", 40)
        #Output Frame
        self.output_frame = Frame(self.parent, False)
        self.output_label = Label(self.output_frame, "Output:")
        self.output_box = Text(self.output_frame, 60, 20)
        #Buttons Frame
        self.button_frame = Frame(self.parent, False)
        self.copy_button = Button(self.button_frame, "Copy", lambda: button_copy(self.output_box.get_text()), 20)
        self.about_button = Button(self.button_frame, "About", button_about, 20)
        self.exit_button = Button(self.button_frame, "Exit", lambda: button_exit(parent), 20)
        self.lookup_button = Button(self.input_frame, "Lookup", lambda: button_execute(self.address_box.get(), self.output_box, self.copy_button), 20)
        self.parent.protocol("WM_DELETE_WINDOW", lambda: button_exit(parent))
        self.pack_all()        

    def pack_all(self):
        #Input Frame
        self.address_label.pack(side=t.TOP, pady=5)
        self.address_box.pack(padx=5)
        self.lookup_button.pack(side=t.BOTTOM, pady=5)
        self.input_frame.pack(side=t.TOP, pady=5)
        #Output Frame
        self.output_label.pack()
        self.output_box.set_state("disabled")
        self.output_box.pack()
        self.output_frame.pack()
        #Button Frame
        self.copy_button.change_state("disabled")
        self.copy_button.pack(pady=5, padx=5)
        self.about_button.pack(pady=5)
        self.exit_button.pack(pady=5)
        self.button_frame.pack(side=t.BOTTOM)