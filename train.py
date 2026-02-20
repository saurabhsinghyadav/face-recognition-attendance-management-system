from tkinter import *  # It is library used for making GUI application & software
from tkinter import ttk  # for stylying purposes
from PIL import Image, ImageTk  # For opening and displaying image files
from tkinter import messagebox
import cv2
import os
import numpy as np


class Train:
    def __init__(self, root):
        self.root = root
        # self.root.geometry("1920x1080+0+0")
        self.root.geometry("1530x860+0+0")
        self.root.title = ("Train Data")

        # ========== TOP IMAGE ====================
        img_top = Image.open(
            r"images\title.png")
        img_top = img_top.resize((1530, 150), Image.BILINEAR)
        self.photoimg_top = ImageTk.PhotoImage(img_top)

        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=0, width=1530, height=150)

        # =============== Bottom Image ==============
        img_bottom = Image.open(
            r"images\train\Group 71.png")
        img_bottom = img_bottom.resize((680, 500), Image.BILINEAR)
        self.photoimg_bottom = ImageTk.PhotoImage(img_bottom)

        f_lbl = Label(self.root, image=self.photoimg_bottom)
        f_lbl.place(x=100, y=200, width=1300, height=600)

        img8 = Image.open(r"images\train\take sttendance button.png")  # Path of image
        img8 = img8.resize((361, 82))
        self.img_8 = ImageTk.PhotoImage(img8)
        b1 = Button(self.root, image=self.img_8, command=self.train_classifier, borderwidth=0,
                    background="White", activebackground="white", cursor="hand2")
        b1.place(x=570, y=640, width=361, height=82)

        # Back
    def train_classifier(self):

        if os.path.exists("classifier.xml"):
            os.remove("classifier.xml")

        data_dir = ("data")
        path = [os.path.join(data_dir, file)
                for file in os.listdir(data_dir)]

        faces = []
        ids = []

        for image in path:
            img = Image.open(image).convert('L')  # Gray scale Image
            imageNp = np.array(img, dtype='uint8')
            id = int(os.path.split(image)[1].split('.')[1])

            faces.append(imageNp)
            ids.append(id)
            cv2.imshow("Training", imageNp)
            cv2.waitKey(1) == 13
        ids = np.array(ids)

        # ================= Train the Classifier & Save the data ==============
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training datasets completed")


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()