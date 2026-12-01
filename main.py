from tkinter import *
from tkinter import ttk
from tkinter import filedialog
from PIL import Image, ImageTk
from image import WMImage

recent_dir = ""

def pick_file(img_obj):
    global recent_dir
    if recent_dir:
        initial_dir = recent_dir
    else:
        initial_dir = "." # Starts in the current working directory

    file_path = filedialog.askopenfilename(
        title="Select an image file",
        initialdir=initial_dir,  
        filetypes=(
            ("Image files", "*.jpg *.jpeg *.png *.gif"),
            ("All files", "*.*")
        )
    )
    
    # askopenfilename returns an empty string "" if the user cancels
    if file_path:
        # Remember the currently selected directory for subsequent image selections
        recent_dir = file_path

        img_obj.loc.set(file_path)
        img_obj.label.config(text=f"Selected: {file_path}")
        
        # Resize window to fit updated content
        root.geometry("")

root = Tk()
root.title("Watermark-it")
root.geometry("640x480+2500+300")
root.minsize(640, 480)

frm = ttk.Frame(root, padding=20)

img = WMImage(frm)
wm = WMImage(frm)

find_img_btn = ttk.Button(frm, text="Find an image to modify", command=lambda: pick_file(img), padding=10)
find_wm_btn = ttk.Button(frm, text="Find a watermark image", command=lambda: pick_file(wm), padding=10)

welcome_label = ttk.Label(frm, text="Welcome!")
quit_button = ttk.Button(frm, text="Quit", command=root.destroy)

frm.grid(row=0, column=0)
welcome_label.grid(column=0, row=0, columnspan=3, pady=(0,30))
img.grid(column=0, row=1)
wm.grid(column=2, row=1)
find_img_btn.grid(column=0, row=2)
find_wm_btn.grid(column=2, row=2)
quit_button.grid(column=1, row=10, pady=(50,0))


root.mainloop()