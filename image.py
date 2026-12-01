from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk, ImageOps

class WMImage():
    def __init__(self, parent):
        self.parent = parent
        self.frame = ttk.Frame(self.parent)
        # self.frame.grid_propagate(False) # Disallow the widget to increase the size of its parent
        self.label = ttk.Label(self.frame, text="No file selected")
        self.label.grid_propagate(False)
        self.img = ImageTk.PhotoImage("RGB", size=(10,10))
        self.display = ttk.Label(self.frame, image=self.img)
        self.display.grid_propagate(False)
        self.loc = StringVar()
        self.loc.trace_add("write", callback=self.getImage)

    def grid(self, row=0, column=0):
        # Add 5 to the label row number to ensure it is below the image, and 
        # leaves room for expansion later.
        self.frame.grid(column=column, row=row)
        # self.display.grid(column=column, row=row)
        # self.label.grid(column=column, row=row + 5)
        self.display.grid(column=0, row=0)
        self.label.grid(column=0, row=5)

    def getImage(self, *args):
        img = Image.open(self.label.getvar(args[0]))
        imgobj = self.sizeImage(img)
        self.img = ImageTk.PhotoImage(imgobj)
        self.display.configure(image=self.img)
        # self.display.image = imgobj

    def sizeImage(self, imgobj):
        # Get top level window, for size extraction
        # Check window size vs. image size and resize if necessary
        # width = self.parent.winfo_width() // 2
        # height = self.parent.winfo_height()
        self.parent.update_idletasks()
        width = self.frame.winfo_width()
        height = self.frame.winfo_height()

        return ImageOps.contain(imgobj, size=(width, height))