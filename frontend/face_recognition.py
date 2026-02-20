from tkinter import*
import tkinter as tk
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
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
        title_lbl=Label(self.root, text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="darkblue")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
        # First Image
        img=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\4.jpg")
        img=img.resize((650,700),Image.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        
        title_lbl=Label(self.root, image=self.photoimg,text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="blue")
        title_lbl.place(x=0,y=55,width=650,height=700)
        
        # second Image
        img1=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\20.jpg")
        img1=img1.resize((950,700),Image.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        title_lbl=Label(self.root, image=self.photoimg1,text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="darkblue")
        title_lbl.place(x=650,y=55,width=950,height=700)
        
        #button
        b1_1=Button(self.root, text="FACE RECOGNITION",command=self.face_recog, cursor="hand2",font=("times new roman",18,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=350,y=600,width=300,height=40)
        
    #attandance function
    def mark_attendance(self,i,r,n,d):
        with open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\attendance.csv","r+",newline="\n") as f:
            myDataList=f.readlines()
            name_list=[]
            for line in myDataList:
                entry=line.split((","))
                name_list.append(entry[0])
            if((r not in name_list) and( n not in name_list) and (d not in name_list) ):
                now=datetime.now()
                d1=now.strftime("%d/%m/%Y")
                dtString=now.strftime("%H:%M:%S")
                f.writelines(f"\n{i},{r},{n},{d},{dtString},{d1},Present")
                
    #face recognition function
    
    def face_recog(self):

        conn = mysql.connector.connect(
            host="localhost",
            username="root",
            password="Bhutki@123",
            database="student_management_system"
        )
        my_cursor = conn.cursor()

        def draw_boundary(img, classifier, scaleFactor, minNeighbors, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = classifier.detectMultiScale(
                gray_image,
                scaleFactor=1.2,
                minNeighbors=5,
                minSize=(100, 100)
            )

            for (x, y, w, h) in faces:
                face_img = gray_image[y:y+h, x:x+w]
                face_img = cv2.resize(face_img, (450, 450))  # 🔥 VERY IMPORTANT

                id, distance = clf.predict(face_img)

                confidence = int(100 * (1 - distance / 300))

                if confidence > 60:   # ✅ correct threshold
                    my_cursor.execute(
                        "SELECT student_name, roll_no, department FROM student WHERE student_id=%s",
                        (id,)
                    )
                    result = my_cursor.fetchone()

                    if result:
                        n, r, d = result

                        cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
                        cv2.putText(img,f"ID:{id}",(x,y-80),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),2)
                        cv2.putText(img,f"Name:{n}",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),2)
                        cv2.putText(img,f"Roll:{r}",(x,y-30),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),2)
                        cv2.putText(img,f"Dept:{d}",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),2)

                        self.mark_attendance(id, r, n, d)

                else:
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)
                    cv2.putText(img,"Unknown Face",(x,y-10),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),2)

            return img

        faceCascade = cv2.CascadeClassifier(
            r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\haarcascade_frontalface_default.xml"
        )

        clf = cv2.face.LBPHFaceRecognizer_create(
            radius=1,
            neighbors=8,
            grid_x=8,
            grid_y=8
        )
        clf.read(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\classifier.xml")

        video_cap = cv2.VideoCapture(1)

        while True:
            ret, img = video_cap.read()
            if not ret:
                break

            img = draw_boundary(img, faceCascade, 1.2, 5, clf)
            cv2.imshow("Welcome To Face Recognition", img)

            if cv2.waitKey(1) == 13:
                break

        video_cap.release()
        cv2.destroyAllWindows()

    
    
    # def face_recog(self):

    #     conn = mysql.connector.connect(
    #         host="localhost",
    #         username="root",
    #         password="Bhutki@123",
    #         database="student_management_system"
    #     )
    #     my_cursor = conn.cursor()

    #     def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
    #         gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    #         features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)

    #         for (x, y, w, h) in features:
    #             id, predict = clf.predict(gray_image[y:y+h, x:x+w])
    #             confidence = int((100 * (1 - predict / 3)))

    #             my_cursor.execute("select student_name from student where student_id=" + str(id))
    #             n = "+".join(my_cursor.fetchone())

    #             my_cursor.execute("select roll_no from student where student_id=" + str(id))
    #             r = "+".join(my_cursor.fetchone())

    #             my_cursor.execute("select department from student where student_id=" + str(id))
    #             d = "+".join(my_cursor.fetchone())
                
    #             my_cursor.execute("select student_id from student where student_id=" + str(id))
    #             d = "+".join(my_cursor.fetchone())
                
    #             if confidence > 60:
    #                 cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
    #                 cv2.putText(img,f"ID:{id}",(x,y-75),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
    #                 cv2.putText(img,f"Name:{n}",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
    #                 cv2.putText(img,f"Roll:{r}",(x,y-30),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
    #                 cv2.putText(img,f"Dept:{d}",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
    #                 self.mark_attendance(id,r,n,d)
                    
    #             else:
    #                 cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)
    #                 cv2.putText(img,"Unknown Face",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)

    #         return img

        # def recognize(img, clf, faceCascade):
        #     return draw_boundary(img, faceCascade, 1.1, 10, (255,25,255), "Face", clf)

        # faceCascade = cv2.CascadeClassifier(
        #     r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\haarcascade_frontalface_default.xml"
        # )

        # clf = cv2.face.LBPHFaceRecognizer_create()
        # clf.read(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\classifier.xml")

        # video_cap = cv2.VideoCapture(1)

        # while True:
        #     ret, img = video_cap.read()
        #     if not ret:
        #         break

        #     img = recognize(img, clf, faceCascade)
        #     cv2.imshow("Welcome To Face Recognition", img)

        #     if cv2.waitKey(1) == 13:
        #         break

        # video_cap.release()
        # cv2.destroyAllWindows()

    
if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()       
        