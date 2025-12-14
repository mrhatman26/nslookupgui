import tkinter as t
import sys, subprocess, pyperclip, traceback
from tkinter.ttk import *
from tkinter import filedialog as f
from misc import *

def button_exit(window):
    if ask_question("Exit?", "Are you sure you want to exit?") is True:
        window.destroy()
        sys.exit()
    else:
        return

def button_file_select(widget_output_entry, output_entry):
    file = t.filedialog.askdirectory()
    output_entry.change_state('normal')
    print(file)
    widget_output_entry.delete(0, "end")
    if file is None and file != "":
        widget_output_entry.insert(0, "C:/")
    else:
        widget_output_entry.insert(0, str(file))
    output_entry.change_state('disabled')

def button_execute(address, output_box, copy_button):
    copy_button.change_state("disabled")
    try:
        address = address.strip()
        if address.isspace() or address == "":
            output_box.set_state("normal")
            output_box.clear()
            output_box.set_text("Please enter an address.")
            output_box.set_state("disabled")
            show_error("Empty Address", "Please enter an address.")
        else:
            command = "nslookup " + address
            print(command)
            output = subprocess.run(command, stdout=subprocess.PIPE)
            output = str(output.stdout.decode()).strip()
            output = output.replace("\\r", "\r").replace("\\t", "\t")
            output_box.set_state("normal")
            output_box.clear()
            output_box.set_text(output)
            output_box.set_state("disabled")
            copy_button.change_state("normal")
    except Exception as e:
        show_error("Command Error", "The following error occured during execution of nslookup:\n\n" + traceback.format_exc())
        
def button_copy(output):
    pyperclip.copy(output)
    show_message("Output Copied", "The output of nslookup has been copied to your clipboard.")

def button_about(): #TBD
    message = "This was a program made by MrHatman26, AKA nobody important."
    message = message + "\n\nWhat is this?: This is a tool to give the nslookup program a GUI."
    message = message + "\n\nThis program was made using Python and uses the following libraries:\n-tkinter: For the GUI\n-sys: For exiting the program\n-subprocess: To run nslookup.\npyperclip: To copy nslookup output the the clipboard.\ntraceback: To print errors."
    message = message + "\n\nCurrent Version: 1.0.0"
    #This is a stupid way to do messages, but whatever
    show_message("About", message)