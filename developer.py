from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np


class Developer:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x860+0+0")
        self.root.title("Developers")
 
        img3=Image.open(r"images\developer\developer.jpg")
        img3 = img3.resize((1530, 790), Image.BILINEAR)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=0, width=1530, height=790)

if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()
