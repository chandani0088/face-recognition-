from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from employee import Student
import os
from train import train
from face_recognition import Face_Recognition
from Attandance import attandance
import tkinter as  tk

class help:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
        title_lbl = Label(self.root, text="Help Desk", font=("times new roman", 35, "bold"), bg="white", fg="darkblue")
        title_lbl.place(x=0, y=0, width=1530, height=45)
        
        img_top = Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\22.jpg")
        img_top = img_top.resize((1530, 720), Image.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top) 
        
        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=55, width=1530, height=720)
        
        dev_label = Label(f_lbl, text="For any technical support contact: \n Email:chandanidas0088@gmail.com \n Mobile No: +91 9263900660", font=("times new roman", 20, "bold"), bg="white", fg="darkblue")
        dev_label.place(x=500, y=200) 
        
        
        
if __name__ == '__main__':
    root =Tk()  # tkinter ko tk ke roop mein import karna
    app = help(root)
    root.mainloop()              