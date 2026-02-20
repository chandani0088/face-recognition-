import tkinter as tk
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

# ---------------- Login Function ----------------
# def login():
#     username = username_entry.get()
#     password = password_entry.get()

#     if username == "" or password == "":
#         messagebox.warning("Warning", "Please enter Username and Password")
#     else:
#         messagebox.showinfo("Success", "Login Successful ✅")

# ---------------- Window ----------------
class LOGIN:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Student Management System")
        self.root.configure(bg="white")
        
        img=Image.open(r"c:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\3.jpg")
        img=img.resize((510,130),Image.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        
        title_lbl=Label(self.root, image=self.photoimg,text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="blue")
        title_lbl.place(x=0,y=0,width=510,height=130)
        
# ---------------- first Image ----------------
        bg_img1 = Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\2.jpg")
        bg_img1 = bg_img1.resize((530, 130))
        bg_photo = ImageTk.PhotoImage(bg_img1)

        bg_label = Label(self.root, image=bg_photo)
        bg_label.place(x=0, y=0, width=530, height=130)

        # ---------------- second Image ----------------
        bg_img2 = Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\3.jpg")
        bg_img2 = bg_img2.resize((530, 130))
        bg_photo = ImageTk.PhotoImage(bg_img2)

        bg_label2 = Label(root, image=bg_photo)
        bg_label2.place(x=530, y=0, width=530, height=130)
        
        # ---------------- third Image ----------------
        bg_img3 = Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\5.jpg")
        bg_img3 = bg_img3.resize((530, 130))
        bg_photo = ImageTk.PhotoImage(bg_img3)

        bg_label3 = Label(root, image=bg_photo)
        bg_label3.place(x=1060, y=0, width=530, height=130)


        # ---------------- Background Image ----------------
        bg_img4 = Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\7.jpg")
        bg_img4 = bg_img4.resize((1530, 710))
        bg_photo = ImageTk.PhotoImage(bg_img4)

        bg_label4 = Label(self.root, image=bg_photo)
        bg_label4.place(x=0, y=130, width=1530, height=710)

        # ---------------- Heading ----------------
        heading = Label(
            root,
            text="FACIAL RECOGNITION ATTENDANCE MANAGEMENT SYSTEM",
            font=("Times New Roman", 18, "bold"),
            fg="darkblue",
            bg="white"
        )
        heading.place(relx=0.5, y=120, anchor=CENTER)

        # ---------------- Login Card ----------------
        card = Frame(self.root, bg="black", width=350, height=400)
        card.place(relx=0.5, rely=0.5, anchor=CENTER)

# ---------------- Card Title ----------------
        title = Label(
            card,
            text="Get Started",
            font=("Arial", 20, "bold"),
            fg="white",
            bg="black"
        )              
        title.place(x=100, y=30)

# ---------------- Username ----------------
        Label(
            card,
            text="Username",
            font=("Arial", 12),
            fg="white",
            bg="black"
        ).place(x=50, y=100)

        username_entry = Entry(card, font=("Arial", 12), width=25)
        username_entry.place(x=50, y=130)

    # ---------------- Password ----------------
        Label(
            card,
            text="Password",
            font=("Arial", 12),
            fg="white",
            bg="black"
        ).place(x=50, y=180)

        password_entry = Entry(card, font=("Arial", 12), width=25, show="*")
        password_entry.place(x=50, y=210)

    # ---------------- Login Button ----------------
        login_btn = Button(
            card,
            text="Login",
            font=("Arial", 12, "bold"),
            bg="red",
            fg="white",
            width=20,
            cursor="hand2"
        )
        login_btn.place(x=70, y=260)

    # ---------------- Extra Links ----------------
        Label(
            card,
            text="New User Register",
            font=("Arial", 10),
            fg="white",
            bg="black",
            cursor="hand2"
        ).place(x=110, y=310)

        Label(
            card,
            text="Forget Password",
            font=("Arial", 10),
            fg="white",
            bg="black",
            cursor="hand2"
        ).place(x=115, y=335)

    # ---------------- Bottom Note ----------------
        note = Label(
            root,
            text="Note: First input valid username and valid password",
            font=("Arial", 11, "bold"),
            fg="blue",
            bg="white"
        )
        note.place(relx=0.5, y=570, anchor=CENTER)

if __name__ == '__main__':
    root =tk.Tk()
    app =       LOGIN(root)
    root.mainloop()

