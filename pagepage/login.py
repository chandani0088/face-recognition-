from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
import os
import tkinter as  tk
from time import strftime 
from forget import Forget
from ragister import Register
from tkinter import messagebox

class login_system:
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
        
        card = Frame(self.root, bg="white", width=350, height=400)
        card.place(relx=0.5, rely=0.5, anchor=CENTER)

# ---------------- Card Title ----------------
        title = Label(card, text="Get Started", font=("times new roman", 20, "bold"), fg="darkblue", bg="white")
        title.place( x=100, y=30 )
            
# ---------------- Username ----------------
        fname = Label(card, text="Username", font=("times new roman", 15, "bold"), fg="darkblue", bg="white")
        fname.place(x=50, y=100)
        
        fname_entry = Entry(card, font=("times new roman", 15), bg="white")
        fname_entry.place(x=50, y=130, width=250)
        
# ---------------- Password ----------------
        lname = Label(card, text="Password", font=("times new roman", 15, "bold"), fg="darkblue", bg="white")
        lname.place(x=50, y=170)
        lname_entry = Entry(card, font=("times new roman", 15), bg="white", show="*")
        lname_entry.place(x=50, y=200, width=250)
        
        
    
    # ---------------- Login Button ----------------
        login_btn = Button(card, text="Login", font=("times new roman", 14, "bold"), bg="blue", fg="white", width=15)
            
        login_btn.place(x=90, y=250)

    # ---------------- Extra Links ----------------
        Label(card, text="New user Ragister",command=self.ragister_page, font=("times new roman", 15), fg="darkblue", bg="white", cursor="hand2").place(x=100, y=300)
            

        Label(card, text="Forget Password",command=self.forget_password, font=("times new roman", 15), fg="darkblue", bg="white", cursor="hand2").place(x=105, y=320)
      
      
        note = Label(root, text="Note: First input valid username and valid password ", font=("times new roman", 20), fg="darkblue", bg="white" )
        note.place(relx=0.5, y=750, anchor=CENTER)  
        
        def login(self):
            if   self.fname_entry.get()=="" or self.lname_entry.get()=="":
                 messagebox.showerror("Error","All fields are required",parent=self.root)    
            elif self.txtuser.get()=="chandani" and self.txtpass.get()=="12345":   
                 messagebox.showinfo("Success","Welcome to Face Recognition System",parent=self.root) 
            else:
                 messagebox.showerror("Invalid","Invalid Username and Password",parent=self.root)
                
           
        
        # Forget password link functionality
        def forget_password():
            self.new_window = Toplevel(self.root)
            self.app = Forget(self.new_window)
            
        #rgister link functionality
        def ragister_page():
            self.new_window = Toplevel(self.root)
            self.app = Register(self.new_window) 
               
                
        
        
if __name__ == '__main__':
    root =Tk()  # tkinter ko tk ke roop mein import karna
    app = login_system(root)
    root.mainloop()             