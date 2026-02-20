from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2


class Help:
    def __init__(self, root):
        self.root = root
        self.root.geometry( "1530x860+0+0" )
        self.root.title("Help Desk")

        # Top img
        img_top = Image.open(
            r"images\help\contact.jpg")
        img_top = img_top.resize((1530, 790), Image.BILINEAR)
        self.photoimg_top = ImageTk.PhotoImage(img_top)

        f_lbl_top = Label(self.root, image=self.photoimg_top)
        f_lbl_top.place(x=0, y=0, width=1530, height=790)

if __name__ == "__main__":
    root = Tk()
    obj = Help(root)
    root.mainloop()
