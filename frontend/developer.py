from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from employee import Student
import os
from train import train
from face_recognition import Face_Recognition
from Attandance import attandance
import tkinter as  tk


class Developer:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
        title_lbl = Label(self.root, text="Developer", font=("times new roman", 35, "bold"), bg="white", fg="blue")
        title_lbl.place(x=0, y=0, width=1530, height=45)
        
        img_top = Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\23.jpg")
        img_top = img_top.resize((1530, 720), Image.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)
        
        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=55, width=1530, height=720)
        
        #frame
        main_frame = tk.LabelFrame(f_lbl, bd=2, relief=tk.RIDGE,font=("times new roman", 15, "bold"), bg="white")
        main_frame.place(x=1000, y=0, width=500, height=600)
        
        img_dr = Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\23.jpg")
        img_dr = img_dr.resize((200, 200), Image.LANCZOS)
        self.photoimg_dr = ImageTk.PhotoImage(img_dr)
        
        f_lbl = Label(main_frame, image=self.photoimg_dr)
        f_lbl.place(x=300, y=0, width=200, height=200)
        
        #developer info
        dev_label = Label(main_frame, text=" Hello my name is Chandani Kumari", font=("times new roman", 14, "bold"), bg="white", fg="darkblue")
        dev_label.place(x=0, y=5)
        dev_label = Label(main_frame, text="I am final year student of B.Tech \n Computer Science", font=("times new roman", 14, "bold"), bg="white", fg="darkblue")
        dev_label.place(x=0, y=35)
        
        img_dpr = Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\23.jpg")
        img_dpr = img_dr.resize((500, 390), Image.LANCZOS)
        self.photoimg_dpr = ImageTk.PhotoImage(img_dpr)
        
        f_lbl = Label(main_frame, image=self.photoimg_dpr)
        f_lbl.place(x=0, y=210, width=500, height=390)
        
        
    
        
        
if __name__ == '__main__':
    root =Tk()  # tkinter ko tk ke roop mein import karna
    app = Developer(root)
    root.mainloop()               