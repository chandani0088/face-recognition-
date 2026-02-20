from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
import os
import tkinter as  tk
from time import strftime
from tkinter import messagebox 

class Forget:
    def __init__(self,root):
        self.root=root
        self.root.geometry("350x400+600+150")
        self.root.title("Face Recognition System")
        # heading
        title = tk.Label(self.root, text="Forget Password",font=("times new roman", 18, "bold"), fg="darkblue", bg="white")                
        title.place(x=0, y=0, width=350, height=45)

        left_frame =Frame(self.root,   bg="white")
        left_frame.place(x=0, y=50, width=350, height=350)
        
        
        #lebals and entry
        
        #username
        fname = Label(left_frame, text="Select Security Questions", font=("times new roman", 15, "bold"), fg="darkblue", bg="white")
        fname.place(x=50, y=10)
        fname_entry = Entry(left_frame, font=("times new roman", 15), bg="white")
        fname_entry.place(x=50, y=40, width=250)
        
        #password
        lname = Label(left_frame, text="Security Answer", font=("times new roman", 15, "bold"), fg="darkblue", bg="white")
        lname .place(x=50, y=80)    
        lname_entry = Entry(left_frame, font=("times new roman", 15), bg="white")
        lname_entry.place(x=50, y=110, width=250)
        
        #new password
        contact = Label(left_frame, text="New Password", font=("times new roman", 15, "bold"), fg="darkblue", bg="white")
        contact .place(x=50, y=150)
        contact_entry = Entry(left_frame, font=("times new roman", 15), bg="white")
        contact_entry.place(x=50, y=180, width=250)
        
        # # Function to reset password
        def reset_password():
            if fname_entry.get() == "":   
                messagebox.showerror("Error", "Please select a security question")
            elif lname_entry.get() == "":
                messagebox.showerror("Error", "Please enter the answer to the security questions")
            elif contact_entry.get() == "":
                messagebox.showerror("Error", "Please enter new password")      
            else:
                messagebox.showinfo("Success", "Password Reset Successfully")
                
        #resetbutton
        btn_reset = tk.Button(left_frame, text="Reset Password",
                            bg="green", fg="white",
                            font=("times new roman", 11, "bold"),
                            width=15,
                            command=reset_password) 
        btn_reset.place(x=100, y=230) 
        
            
       
       
if __name__ == "__main__":
    root = tk.Tk()
    app = Forget(root)
    root.mainloop()