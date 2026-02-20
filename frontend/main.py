from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from employee import Student
import os
from train import train
from face_recognition import Face_Recognition
from Attandance import attandance
from developer import Developer
from help import help
import tkinter as  tk
from time import strftime 

class face_recognition_system:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
        # First Image
        img=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\3.jpg")
        img=img.resize((510,130),Image.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        
        title_lbl=Label(self.root, image=self.photoimg,text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="blue")
        title_lbl.place(x=0,y=0,width=510,height=130)
        
        # second Image
        img1=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\8.jpg")
        img1=img1.resize((510,130),Image.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        title_lbl=Label(self.root, image=self.photoimg1,text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="blue")
        title_lbl.place(x=510,y=0,width=510,height=130)
        
        
        # third Image
        img2=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\6.jpg")
        img2=img2.resize((510,130),Image.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        title_lbl=Label(self.root, image=self.photoimg2,text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="blue")
        title_lbl.place(x=1020,y=0,width=510,height=130)
        
        # bg Image
        img3=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\9.jpg")
        img3=img3.resize((1530,710),Image.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=130,width=1530,height=790)
        
        
        title_lbl=Label(bg_img, text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE",font=("times new roman",30,"bold"),bg="white",fg="darkblue")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
       #time
        def time():
            string=strftime("%H:%M:%S %p")
            lbl.config(text=string)
            lbl.after(1000,time)
            
        lbl=Label(title_lbl,font=("times new roman",14,"bold"),bg="white",fg="blue")
        lbl.place(x=0,y=0,width=110,height=50)
        time()
        
        # employee button
        img4=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\1.jpg")
        img4=img4.resize((200,200),Image.LANCZOS)
        self.photoimg4=ImageTk.PhotoImage(img4)
        
        
        b1_1=Button(bg_img,image=self.photoimg4,command=self.Student,text="Student detail",cursor="hand2",font=("times new roman",18,"bold"),fg="white")
        b1_1.place(x=200,y=100,width=200,height=200)
        
         
        b1_1=Button(bg_img,text="Student Details",command=self.Student,cursor="hand2",font=("times new roman",18,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=200,y=300,width=200,height=40)
        
        # face detection button
        img5=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\4.jpg")
        img5=img5.resize((200,200),Image.LANCZOS)
        self.photoimg5=ImageTk.PhotoImage(img5)
        
        
        b1_1=Button(bg_img,image=self.photoimg5,text="Face Recognition",command=self.face_data,cursor="hand2",font=("times new roman",18,"bold"),fg="white")
        b1_1.place(x=500,y=100,width=200,height=200)
        
         
        b1_1=Button(bg_img,text="Face Recognition", command=self.face_data,cursor="hand2",font=("times new roman",18,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=500,y=300,width=200,height=40)
        
        # attandance button
        img6=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\15.jpg")
        img6=img6.resize((200,200),Image.LANCZOS)
        self.photoimg6=ImageTk.PhotoImage(img6)
        
        
        b1_1=Button(bg_img,image=self.photoimg6,text="Face Recognition", command=self.attandance_data, cursor="hand2",font=("times new roman",18,"bold"),fg="white")
        b1_1.place(x=800,y=100,width=200,height=200)
        
         
        b1_1=Button(bg_img,text="Attandance", command=self.attandance_data, cursor="hand2",font=("times new roman",18,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=800,y=300,width=200,height=40)
        
        
        # Help button
        img7=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\11.jpg")
        img7=img7.resize((200,200),Image.LANCZOS)
        self.photoimg7=ImageTk.PhotoImage(img7)
        
        
        b1_1=Button(bg_img,image=self.photoimg7,text="Face Recognition", command=self.help_data,cursor="hand2",font=("times new roman",18,"bold"),fg="white")
        b1_1.place(x=1100,y=100,width=200,height=200)
        
         
        b1_1=Button(bg_img,text=" For Help", command=self.help_data,cursor="hand2",font=("times new roman",18,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=1100,y=300,width=200,height=40)
        
        # train data button
        img8=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\14.jpg")
        img8=img8.resize((200,200),Image.LANCZOS)
        self.photoimg8=ImageTk.PhotoImage(img8)
        
        
        b1_1=Button(bg_img,image=self.photoimg8,text="Face Recognition",command=self.train_data, cursor="hand2",font=("times new roman",18,"bold"),fg="white")
        b1_1.place(x=200,y=400,width=200,height=200)
        
         
        b1_1=Button(bg_img,text=" Train Data", command=self.train_data, cursor="hand2",font=("times new roman",18,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=200,y=600,width=200,height=40)
        
        # Photos button
        img9=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\10.jpg")
        img9=img9.resize((200,200),Image.LANCZOS)
        self.photoimg9=ImageTk.PhotoImage(img9)
        
        
        b1_1=Button(bg_img,image=self.photoimg9,text="Face Recognition",command=self.open_img, cursor="hand2",font=("times new roman",18,"bold"),fg="white")
        b1_1.place(x=500,y=400,width=200,height=200)
        
         
        b1_1=Button(bg_img,text=" Photos.",cursor="hand2",command=self.open_img, font=("times new roman",18,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=500,y=600,width=200,height=40)
        
        # Developer button
        img10=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\12.jpg")
        img10=img10.resize((200,200),Image.LANCZOS)
        self.photoimg10=ImageTk.PhotoImage(img10)
        
        
        b1_1=Button(bg_img,image=self.photoimg10,text="Face Recognition",command=self.developer_data,cursor="hand2",font=("times new roman",18,"bold"),fg="white")
        b1_1.place(x=800,y=400,width=200,height=200)
        
         
        b1_1=Button(bg_img,text=" Developer", command=self.developer_data,cursor="hand2",font=("times new roman",18,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=800,y=600,width=200,height=40)
        
        # exit button
        img11=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\13.jpg")
        img11=img11.resize((200,200),Image.LANCZOS)
        self.photoimg11=ImageTk.PhotoImage(img11)
        
        
        b1_1=Button(bg_img,image=self.photoimg11,text="Face Recognition",command=self.iExit,cursor="hand2",font=("times new roman",18,"bold"),fg="white")
        b1_1.place(x=1100,y=400,width=200,height=200)
        
         
        b1_1=Button(bg_img,text=" Exit",command=self.iExit,cursor="hand2",font=("times new roman",18,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=1100,y=600,width=200,height=40)
        
    def open_img(self):
        os.startfile(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\data")

    def iExit(self):
        self.iExit=tk.messagebox.askyesno("Face Recognition","Are you sure you want to exit?",parent=self.root)
        if self.iExit>0:    
            self.root.destroy()
        else:
            return    
    # Function buttons
    def Student(self):
        self.new_window=Toplevel(self.root)
        self.app=Student(self.new_window) 
    
    
    def train_data(self):
        self.new_window=Toplevel(self.root)
        self.app=train(self.new_window)
         
    def face_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Face_Recognition(self.new_window) 
    
    def attandance_data(self):
        self.new_window=Toplevel(self.root)
        self.app=attandance(self.new_window)
        
    def developer_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Developer(self.new_window)  
        
    def help_data(self):
        self.new_window=Toplevel(self.root)
        self.app=help(self.new_window)       
        


if __name__ == '__main__':   
    root =Tk()  # tkinter ko tk ke roop mein import karna
    app = face_recognition_system(root)
    root.mainloop()        
