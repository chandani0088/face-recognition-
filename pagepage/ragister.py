from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
import os
import tkinter as  tk
from time import strftime
from tkinter import messagebox

class Register:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        #variable
        
        self.var_fname=StringVar()
        self.var_lname=StringVar()
        self.var_contant=StringVar()
        self.var_email=StringVar()
        self.var_question=StringVar()
        self.var_answer=StringVar()
        self.var_password=StringVar()
        self.var_cpassword=StringVar()
        
        
        
        

        # First Images
        img3=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\22.jpg")
        img3=img3.resize((1530,790),Image.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=0,width=1530,height=790)
        
        img2=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\1.jpg")
        img2=img2.resize((500,500),Image.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        bg_img=Label(bg_img,image=self.photoimg2)
        bg_img.place(x=60,y=100,width=500,height=500)
        
        left_frame =Frame(self.root,   bg="white")
        left_frame.place(x=560, y=100, width=650, height=500)
        
        #ragister title
        title = Label(left_frame, text="REGISTER HERE", font=("times new roman", 20, "bold"), fg="darkblue", bg="white")
        title.place(x=50, y=30)
        
        #lebals and entry
        
        #first name
        fname = Label(left_frame, text="First Name", font=("times new roman", 15, "bold"), fg="darkblue", bg="white")
        fname.place(x=50, y=100)
        
        fname_entry = Entry(left_frame,textvariable=self.var_fname, font=("times new roman", 15), bg="white")
        fname_entry.place(x=50, y=130, width=250)
        
        #last name
        lname = Label(left_frame, text="Last Name", font=("times new roman", 15, "bold"), fg="darkblue", bg="white")
        lname.place(x=370, y=100)
        
        lname_entry = Entry(left_frame,textvariable=self.var_lname, font=("times new roman", 15), bg="white")
        lname_entry.place(x=370, y=130, width=250)
        
        #contact
        contact = Label(left_frame, text="Contact No", font=("times new roman", 15, "bold"), fg="darkblue", bg="white")
        contact .place(x=50, y=170) 
        contact_entry = Entry(left_frame,textvariable=self.var_contant, font=("times new roman", 15), bg="white")
        contact_entry.place(x=50, y=200, width=250)
        
        #email
        email = Label(left_frame, text="Email", font=("times new roman", 15, "bold"), fg="darkblue", bg="white")
        email .place(x=370, y=170) 
        email_entry = Entry(left_frame,textvariable=self.var_email, font=("times new roman", 15), bg="white")
        email_entry.place(x=370, y=200, width=250)
        
        #security question
        question = Label(left_frame, text="Select Security Question", font=("times new roman", 15, "bold"), fg="darkblue", bg="white")
        question.place(x=50, y=240) 
        combo = ttk.Combobox(left_frame,textvariable=self.var_question, font=("times new roman", 13), state="readonly")
        combo['values'] = ("Select", "Your Birth Place", "Your Favorite Teacher", "Your Pet Name", "Your School Name")
        combo.place(x=50, y=270, width=250)
        combo.current(0)
        
        #security answer    
        answer = Label(left_frame, text="Security Answer", font=("times new roman", 15, "bold"), fg="darkblue", bg="white")
        answer.place(x=370, y=240)  
        answer_entry = Entry(left_frame,textvariable=self.var_answer, font=("times new roman", 15), bg="white")
        answer_entry.place(x=370, y=270, width=250)
        
        #password
        password = Label(left_frame, text="Password", font=("times new roman", 15, "bold"), fg="darkblue", bg="white")
        password.place(x=50, y=310) 
        password_entry = Entry(left_frame,textvariable=self.var_password, font=("times new roman", 15), bg="white")
        password_entry.place(x=50, y=340, width=250)
        
        #confirm password
        cpassword = Label(left_frame, text="Confirm Password", font=("times new roman", 15, "bold"), fg="darkblue", bg="white")
        cpassword.place(x=370, y=310)       
        cpassword_entry = Entry(left_frame,textvariable=self.var_cpassword, font=("times new roman", 15), bg="white")
        cpassword_entry .place(x=370, y=340, width=250) 
        
        #check button
        self.var_checkbtn=IntVar()
        checkbtn = Checkbutton(left_frame,textvariable=self.var_checkbtn, text="I Agree The Terms & Conditions", font=("times new roman", 12, "bold"), bg="white", fg="darkblue")
        checkbtn.place(x=50, y=380)
         
        #register button
        img5=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\25.jpg")
        img5=img5.resize((200,50),Image.LANCZOS)    
        self.photoimg5=ImageTk.PhotoImage(img5)
        b1=Button(left_frame, image=self.photoimg5, borderwidth=0, cursor="hand2", bg="white", fg="white")
        b1.place(x=20, y=420, width=200)
        
        #login button
        img6=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\24.jpg")
        img6=img6.resize((200,50),Image.LANCZOS)    
        self.photoimg6=ImageTk.PhotoImage(img6)
        b2=Button(left_frame, image=self.photoimg6, borderwidth=0, cursor="hand2", bg="white", fg="white")
        b2.place(x=400, y=420, width=200)
        
    #function declaration
    
        def register_data():
            if self.var_fname.get()=="" or self.var_email.get()=="" or self.var_question.get()=="":
                Messagebox.showerror("error", "All Field are requird")
            elif self.var    
                
            
        
        
        
        
     
        
        






if __name__ == '__main__':
    root =Tk()  # tkinter ko tk ke roop mein import karna
    app = Register(root)
    root.mainloop()             
