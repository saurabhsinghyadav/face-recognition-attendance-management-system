from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
from time import strftime
from datetime import datetime
import cv2
import os
import numpy as np


class Face_Recognition:
    def __init__(self, root):
        self.root = root
        # self.root.geometry("1920x1080+0+0")
        self.root.geometry("1530x860+0+0")
        self.root.title("Face Recognition System")

        # ========== TOP IMAGE ====================
        img_top = Image.open(
            r"images\title.png")
        img_top = img_top.resize((1530, 150), Image.BILINEAR)
        self.photoimg_top = ImageTk.PhotoImage(img_top)

        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=0, width=1530, height=150)

        # =============== Bottom Image ==============
        img_bottom = Image.open(
            r"images\face_recognition\Group 73.png")
        img_bottom = img_bottom.resize((477, 620), Image.BILINEAR)
        self.photoimg_bottom = ImageTk.PhotoImage(img_bottom)

        f_lbl = Label(self.root, image=self.photoimg_bottom)
        f_lbl.place(x=526, y=180, width=477, height=640)

        # # =========== Button =====================
        # b1_1 = Button(self.root, text="TAKE ATTENDANCE", command=self.face_recog, cursor="hand2", font=(
        #     "arial", 18, "bold"), bg="#2E75E9", fg="white")
        # b1_1.place(x=590, y=700, width=300, height=60)

        img8 = Image.open(r"images\face_recognition\take sttendance button.png")  # Path of image
        img8 = img8.resize((361, 82))
        self.img_8 = ImageTk.PhotoImage(img8)
        b1 = Button(self.root, image=self.img_8, command=self.face_recog, borderwidth=0,
                    background="White", activebackground="white", cursor="hand2")
        b1.place(x=584, y=680, width=361, height=82)

    def mark_attendance(self, i, r, n, d):
        try:
            with open("attendance.csv", "r+", newline="\n") as f:
                myDataList = f.readlines()
                id_list = []
                for line in myDataList:
                    entry = line.strip().split(",")
                    id_list.append(entry[0])  # Only compare with ID
                
                # if ((i not in name_list) and (r not in name_list) and (n not in name_list) and (d not in name_list)):
                if i not in id_list:
                    now = datetime.now()
                    d1 = now.strftime("%d/%m/%Y")
                    dtString = now.strftime("%H:%M:%S")
                    f.write(f"\n{i},{r},{n},{d},{dtString},{d1},Present")
        except FileNotFoundError:
            # File doesn't exist yet, create it and write the first entry
            with open("attendance.csv", "w", newline="\n") as f:
                now = datetime.now()
                d1 = now.strftime("%d/%m/%Y")
                dtString = now.strftime("%H:%M:%S")
                f.write(f"ID,Roll,Name,Department,Time,Date,Status")  # Optional: headers
                f.write(f"\n{i},{r},{n},{d},{dtString},{d1},Present")


    # =========== Face Recognition Function ===============

    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(
                gray_image, scaleFactor, minNeighbors)

            coord = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
                id, predict = clf.predict(gray_image[y:y+h, x:x+w])
                confidence = int((100*(1-predict/300)))

                conn = mysql.connector.connect(
                    host="localhost", username="root", password="S@ur@bh3353", database="face_recognizer")
                my_cursor = conn.cursor()

                my_cursor.execute(
                    f"SELECT Name FROM student WHERE Student_id={id}")
                n = my_cursor.fetchone()
                if n:
                    n = "+".join(n)

                my_cursor.execute(
                    f"SELECT Roll FROM student WHERE Student_id={id}")
                r = my_cursor.fetchone()
                if r:
                    r = "+".join(r)

                my_cursor.execute(
                    f"SELECT Dep FROM student WHERE Student_id={id}")
                d = my_cursor.fetchone()
                if d:
                    d = "+".join(d)

                my_cursor.execute(
                    f"SELECT Student_id FROM student WHERE Student_id={id}")
                i = my_cursor.fetchone()
                if i:
                    i = "+".join(i)

                # if confidence >= 45 and confidence <= 85:  # Adjust these thresholds as needed
                if confidence > 40:
                    cv2.putText(
                        img, f"ID:{i}", (x, y-75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                    cv2.putText(
                        img, f"Roll:{r}", (x, y-55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                    cv2.putText(
                        # (B,G,R)_
                        img, f"Name:{n}", (x, y-30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                    cv2.putText(
                        img, f"Department:{d}", (x, y-5),cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                    self.mark_attendance(i, r, n, d)

                else:
                    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 3)
                    cv2.putText(img, f"Unknown face", (x, y-5),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)

                    coord = [x, y, w, h]
            return coord

        def recognize(img, clf, faceCascade):
            coord = draw_boundary(img, faceCascade, 1.1,
                                  10, (255, 255, 255), "Face", clf)
            return img

        faceCascade = cv2.CascadeClassifier(
            "haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        video_cap = cv2.VideoCapture(0)

        while True:
            ret, img = video_cap.read()

            if not ret:
                break

            img = recognize(img, clf, faceCascade)
            cv2.imshow("Welcome To Face recognition", img)

            if cv2.waitKey(1) == 27:
                break

        video_cap.release()
        cv2.destroyAllWindows()
        messagebox.showinfo("Info", "Attendance marked successfully!")


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()
