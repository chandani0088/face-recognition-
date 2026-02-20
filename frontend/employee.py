from tkinter import*
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox       
import mysql.connector
import cv2
      

# Zaroori hai: Tkinter aur ImageTK ko import karna

class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Student Management System")
        self.root.configure(bg="white")
        
        # variables
        self.var_dept = tk.StringVar()
        self.var_course = tk.StringVar()
        self.var_year = tk.StringVar()
        self.var_semester = tk.StringVar()
        self.var_std_id = tk.StringVar()
        self.var_std_name = tk.StringVar()
        self.var_div = tk.StringVar()
        self.var_gender= tk.StringVar()
        self.var_dob = tk.StringVar()
        self.var_email = tk.StringVar()
        self.var_phone = tk.StringVar()
        self.var_address = tk.StringVar()
        self.var_teacher = tk.StringVar()
        self.var_roll = tk.StringVar()
        self.var_search_by = tk.StringVar()
        self.var_search_txt = tk.StringVar()
        
        
         # First Image
        img=Image.open(r"c:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\3.jpg")
        img=img.resize((510,130),Image.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        
        title_lbl=Label(self.root, image=self.photoimg,text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="blue")
        title_lbl.place(x=0,y=0,width=510,height=130)
        
        # second Image
        img1=Image.open(r"c:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\8.jpg")
        img1=img1.resize((510,130),Image.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        title_lbl=Label(self.root, image=self.photoimg1,text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="blue")
        title_lbl.place(x=510,y=0,width=510,height=130)
        
        # third Image
        img2=Image.open(r"c:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\6.jpg")
        img2=img2.resize((510,130),Image.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        title_lbl=Label(self.root, image=self.photoimg2,text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="blue")
        title_lbl.place(x=1020,y=0,width=510,height=130)
        
        # bg Image
        img3=Image.open(r"c:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\9.jpg")
        img3=img3.resize((1530,710),Image.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=130,width=1530,height=790)
        
        
        title_lbl=Label(bg_img, text="STUDENT MANAGEMENT SYSTEM",font=("times new roman",30,"bold"),bg="white",fg="darkblue")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
        # --- 1. TITLE SECTION (Top Bar) ---
        
        # Man lijiye ki aapne title image ko self.title_photo mein load kiya hai
        # Example: self.title_photo = ImageTk.PhotoImage(Image.open("title_bg.jpg").resize((1500, 100), Image.LANCZOS))
        
        # Title Frame (Upar ka hissa)
        title_frame = Frame(bg_img,bd=2 ) # Dark Blue
        title_frame.place(x=10, y=55, width=1500, height=600)
        
        # # Student Management System Label
        # title_label = tk.Label(title_frame, text="STUDENT MANAGEMENT SYSTEM", font=("times new roman", 30, "bold"), fg="white", bg="#000080")
        # title_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        # Back Button (Example)
        back_btn = tk.Button(title_lbl, text="Back", font=("times new roman", 12, "bold"), bg="white", fg="black")
        back_btn.place(x=1400, y=0, width=80, height=40)

        # # --- 2. MAIN FRAMES ---

        # Frame 1: Left Side (Information)
        left_frame = tk.LabelFrame(title_frame, bd=2, relief=tk.RIDGE, text="Student Information", font=("times new roman", 15, "bold"), bg="white")
        left_frame.place(x=10, y=40, width=730, height=600)
    
        # left image
        img3=Image.open(r"c:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\2.jpg")
        img3=img3.resize((720,130),Image.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        title_lbl=Label(left_frame, image=self.photoimg3)
        title_lbl.place(x=5,y=0,width=720,height=130)
        
        # --- 3. LEFT FRAME WIDGETS (Student Information) ---
        
        # A. Current Course Information Section (Grid Layout)
        course_frame = tk.LabelFrame(left_frame, bd=2, relief=tk.RIDGE, text="Current Course Information", font=("Arial", 10, "bold"), bg="white")
        course_frame.place(x=5, y=135, width=720, height=110)
        
        
        # Row 1: department & Course
        tk.Label(course_frame, text="department:", font=("times new roman", 10, "bold"), bg="white").grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)
        ttk.Combobox(course_frame, textvariable=self.var_dept, font=("times new roman", 10)).grid(row=0, column=1, padx=10, pady=10, sticky=tk.W)
        
        tk_combo2 = ttk.Combobox(course_frame,textvariable=self.var_dept, font=("Arial", 10), width=20)
        tk_combo2["values"] = ("Select department", "Computer Science", "Mechanical", "Electrical", "Civil", "Chemical")
        tk_combo2.current(0) 
        tk_combo2.grid(row=0, column=1, padx=10, pady=10, sticky=tk.W)   
        
        tk.Label(course_frame, text="Course:", font=("times new roman", 10, "bold"), bg="white").grid(row=0, column=2, padx=10, pady=10, sticky=tk.W)
        ttk.Combobox(course_frame, textvariable=self.var_course, font=("times new roman", 10)).grid(row=0, column=3, padx=10, pady=10, sticky=tk.W)
    
        tk_combo = ttk.Combobox(course_frame,textvariable=self.var_course, font=("times new roman", 10), width=20)
        tk_combo["values"] = ("Select Course", "B.Tech", "M.Tech", "B.Sc", "M.Sc", "MBA")
        tk_combo.current(0)
        tk_combo.grid(row=0, column=3, padx=10, pady=10, sticky=tk.W)
       
        # Row 1: year & semester
        tk.Label(course_frame, text="Year:", font=("times new roman", 10, "bold"), bg="white").grid(row=1, column=0, padx=10, pady=10, sticky=tk.W)
        ttk.Entry(course_frame, textvariable=self.var_year, font=("times new roman", 10)).grid(row=1, column=1, padx=10, pady=10, sticky=tk.W)
        
        tk.Label(course_frame, text="Semester:", font=("times new roman", 10, "bold"), bg="white").grid(row=1, column=2, padx=10, pady=10, sticky=tk.W)
        ttk.Combobox(course_frame, textvariable=self.var_semester, font=("times new roman", 10)).grid(row=1, column=3, padx=10, pady=10, sticky=tk.W)
        
        tk_combo3= ttk.Combobox(course_frame,textvariable=self.var_year, font=("times new roman", 10), width=20)
        tk_combo3["values"] = ("Select year", "1st", "2nd", "3rd", "final yaar")
        tk_combo3.current(0)
        tk_combo3.grid(row=1, column=1, padx=10, pady=10, sticky=tk.W)
        
         
        tk_combo4 = ttk.Combobox(course_frame,textvariable=self.var_semester, font=("times new roman", 10), width=20)
        tk_combo4["values"] = ("Select Semester", "1", "2", "3", "4", "5", "6", "7", "8")
        tk_combo4.current(0) 
        tk_combo4.grid(row=1, column=3, padx=10, pady=10, sticky=tk.W) 
        
        
        # B. Student Class Information Section (Grid Layout)
        class_frame = tk.LabelFrame(left_frame, bd=2, relief=tk.RIDGE, text="Student Class Information", font=("Arial", 10, "bold"), bg="white")
        class_frame.place(x=5, y=250, width=720, height=218)
        
        # Row 1: Student ID & Name
        tk.Label(class_frame, text="Student_id:", font=("times new roman", 10, "bold"), bg="white").grid(row=0, column=0, padx=10, pady=5, sticky=tk.W)
        tk.Entry(class_frame, textvariable=self.var_std_id, width=20).grid(row=0, column=1)

        # ttk.Combobox(class_frame,textvariable=self.var_std_id, font=("times new roman", 10)).grid(row=0, column=1, padx=10, pady=5,)           
        
        
        tk.Label(class_frame, text="Student Name:", font=("Atimes new roman", 10, "bold"), bg="white").grid(row=0, column=2, padx=10, pady=5, sticky=tk.W)
        tk.Entry(class_frame, textvariable=self.var_std_name, width=20).grid(row=0, column=3)

        # ttk.Combobox(class_frame,textvariable=self.var_std_name, font=("Atimes new roman", 10)).grid(row=0, column=3, padx=10, pady=5,) 
                  
        # # Row 2-6: Division, Roll No, Gender, DOB, Email, Phone, Address, Teacher
        # # ... (Baki Entry fields aur Labels yahan aayenge, grid row badhate hue) ...
        
        tk.Label(class_frame, text="Division:", font=("Atimes new roman", 10, "bold"), bg="white").grid(row=1, column=0, padx=10, pady=5, sticky=tk.W)
        # tk.Entry(class_frame, width=20).grid(row=1, column=1, padx=10, pady=5) 
                  
        tk_combo5 = ttk.Combobox(class_frame,textvariable=self.var_div, font=("times new roman", 10), width=20)
        tk_combo5["values"] = ("Select Division", "A","B", "C", "D")
        tk_combo5.current(0) 
        tk_combo5.grid(row=1, column=1, padx=10, pady=5, sticky=tk.W) 
        
        
        tk.Label(class_frame, text="Roll No.:", font=("times new roman", 10, "bold"), bg="white").grid(row=1, column=2, padx=10, pady=5, sticky=tk.W)
        tk.Entry(class_frame,textvariable=self.var_roll, width=20).grid(row=1, column=3, padx=10, pady=5)
        
        # ttk.Combobox(class_frame,textvariable=self.var_roll, font=("times new roman", 10)).grid(row=1, column=3, padx=10, pady=5,) 

        
        tk.Label(class_frame, text="Gender:", font=("times new roman", 10, "bold"), bg="white").grid(row=2, column=0, padx=10, pady=5, sticky=tk.W)
        # tk.Entry(class_frame, width=20).grid(row=2, column=1, padx=10, pady=5)
        
        tk_combo6 = ttk.Combobox(class_frame,textvariable=self.var_gender, font=("times new roman", 10), width=20)
        tk_combo6["values"] = ("Select Gender", "Male","Female" )
        tk_combo6.current(0) 
        tk_combo6.grid(row=2, column=1, padx=10, pady=5, sticky=tk.W) 
        
        
        tk.Label(class_frame, text="DOB:", font=("times new roman", 10, "bold"), bg="white").grid(row=2, column=2, padx=10, pady=5, sticky=tk.W)
        tk.Entry(class_frame,textvariable=self.var_dob, width=20).grid(row=2, column=3, padx=10, pady=5)
        # ttk.Combobox(class_frame,textvariable=self.var_dob, font=("times new roman", 10)).grid(row=2, column=3, padx=10, pady=5,) 
                  
        tk.Label(class_frame, text="EmailID:", font=("times new roman", 10, "bold"), bg="white").grid(row=3, column=0, padx=10, pady=5, sticky=tk.W)
        tk.Entry(class_frame,textvariable=self.var_email, width=20).grid(row=3, column=1, padx=10, pady=5)
        # ttk.Combobox(class_frame,textvariable=self.var_email, font=("times new roman", 10)).grid(row=3, column=1, padx=10, pady=5,) 
                  
        tk.Label(class_frame, text="Phone No:", font=("times new roman", 10, "bold"), bg="white").grid(row=3, column=2, padx=10, pady=5, sticky=tk.W)
        tk.Entry(class_frame,textvariable=self.var_phone, width=20).grid(row=3, column=3, padx=10, pady=5)
        # ttk.Combobox(class_frame,textvariable=self.var_phone, font=("times new roman", 10)).grid(row=3, column=3, padx=10, pady=5,) 
                  
        tk.Label(class_frame, text="Adress:", font=("times new roman", 10, "bold"), bg="white").grid(row=4, column=0, padx=10, pady=5, sticky=tk.W)
        tk.Entry(class_frame,textvariable=self.var_address, width=20).grid(row=4, column=1, padx=10, pady=5)
        # ttk.Combobox(class_frame,textvariable=self.var_address, font=("times new roman", 10)).grid(row=4, column=1, padx=10, pady=5,) 
                  
        tk.Label(class_frame, text="Teacher:", font=("times new roman", 10, "bold"), bg="white").grid(row=4, column=2, padx=10, pady=5, sticky=tk.W)
        tk.Entry(class_frame,textvariable=self.var_teacher, width=20).grid(row=4, column=3, padx=10, pady=5)
        # ttk.Combobox(class_frame,textvariable=self.var_teacher, font=("times new roman", 10)).grid(row=4, column=3, padx=10, pady=5,) 
                  
        #radio buttons
        self.var_radio1= tk.StringVar()
        tk.Radiobutton(class_frame,variable=self.var_radio1, text="Take Photo Sample",  value="Yes").grid(row=5, column=0)
        # radionbtn1= tk.Radiobutton(class_frame,variable=self.var_radio1, text="No Photo Sample",  value="Yes").grid(row=5, column=0)
        # radionbtn1.grid(row=5, column=0)

        # radionbtn2=tk.Radiobutton(class_frame,variable=self.var_radio2, text="Take Photo Sample",  value="no").grid(row=5, column=1)
        # radionbtn2.grid(row=5, column=1)
        tk.Radiobutton(class_frame,variable=self.var_radio1, text="No Photo Sample",  value="No").grid(row=5, column=1)
        
        # C. Photo Sample Buttons
        
        btn_frame = tk.Frame(left_frame, bd=0, bg="white",relief=tk.RIDGE)
        btn_frame.place(x=5, y=470, width=740, height=30)
        
        # Take Photo Sample Button
        
        tk.Button(btn_frame,command=self.generate_dataset, text="TAKE PHOTO SAMPLE", font=("times new roman", 10, "bold"), bg="blue", fg="white").grid(row=0, column=0, padx=10)
        
        # Update Photo Sample Button
        
        tk.Button(btn_frame, text="UPDATE PHOTO SAMPLE", font=("times new roman", 10, "bold"), bg="green", fg="white").grid(row=0, column=1, padx=10)
        
        # D. Action Buttons (Save, Update, Delete, Reset)
        action_frame = tk.Frame(left_frame, bd=2, bg="white")
        action_frame.place(x=5, y=500, width=740, height=40)
        
        tk.Button(action_frame, text="SAVE",command=self.add_data, font=("times new roman", 10, "bold"), width=15, bg="red", fg="white").grid(row=0, column=0, padx=5)
        tk.Button(action_frame, text="UPDATE",command=self.update_data, font=("times new roman", 10, "bold"), width=15, bg="orange", fg="white").grid(row=0, column=1, padx=5)
        # ... (DELETE aur RESET buttons yahan aayenge) ...
        tk.Button(action_frame, text="DELETE",command=self.delete_data, font=("times new roman", 10, "bold"), width=15, bg="red", fg="white").grid(row=0, column=2, padx=5)
        tk.Button(action_frame, text="RESET",command=self.reset_data, font=("times new roman", 10, "bold"), width=15, bg="orange", fg="white").grid(row=0, column=3, padx=5)
    
  
        # Frame 2: Right Side (Details/Search)
        right_frame = tk.LabelFrame(title_frame, bd=2, relief=tk.RIDGE, text="Student Details", font=("times new roman", 15, "bold"), bg="white")
        right_frame.place(x=740, y=40, width=750, height=600)
        
         #right image
         
        img4=Image.open(r"c:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\6.jpg")
        img4=img4.resize((720,130),Image.LANCZOS)
        self.photoimg4=ImageTk.PhotoImage(img4)

        title_lbl=Label(right_frame, image=self.photoimg4,text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="blue")
        title_lbl.place(x=5,y=0,width=740,height=130)
      
    
        # --- 4. RIGHT FRAME WIDGETS (Student Details) ---
        
        # A. Search System (Grid Layout)
        search_frame = tk.LabelFrame(right_frame, bd=2, relief=tk.RIDGE, text="View Student Details & Search System", font=("times new roman", 10, "bold"), bg="white")
        search_frame.place(x=5, y=140, width=740, height=60)
        
        tk.Label(search_frame, text="Search By:", font=("times new roman", 10, "bold"), bg="white").grid(row=0, column=0, padx=5, pady=5)
        self.var_search_by = tk.StringVar()
        ttk.Combobox(search_frame, textvariable=self.var_search_by, font=("times new roman", 10), width=15).grid(row=0, column=1, padx=5, pady=5)
        
        self.var_search_txt = tk.StringVar()
        tk.Entry(search_frame, textvariable=self.var_search_txt, width=20).grid(row=0, column=2, padx=5, pady=5)
        
        tk.Button(search_frame, text="SEARCH", font=("times new roman", 10, "bold"), bg="blue", fg="white").grid(row=0, column=3, padx=5, pady=5)
        tk.Button(search_frame, text="SHOW ALL", font=("times new roman", 10, "bold"), bg="green", fg="white").grid(row=0, column=4, padx=5, pady=5)
        
        # B. Table/Treeview (Displaying Student Data)
        table_frame = tk.Frame(right_frame, bd=0, relief=tk.RIDGE, bg="white")
        table_frame.place(x=5, y=205, width=740, height=500)
        
        # # Treeview (Jahan aap data dikha rahe hain)
        # self.student_table = ttk.Treeview(table_frame, columns=("id","dep", "course", "year", "sem",  "name", "div", "roll",))
        
        # Scrollbars (Agar zyada data ho)
       

    #     scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
    #     scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)
        
    #     # Treeview
    #     self.student_table = ttk.Treeview(
    #     table_frame,
    #     columns=("id","dept","course","year"),
    #     xscrollcommand=scroll_x.set,
    #     yscrollcommand=scroll_y.set
    # )

    #     # Scrollbar connection (MOST IMPORTANT)
    #     scroll_x.config(command=self.student_table.xview)
    #     scroll_y.config(command=self.student_table.yview)

    #     # Pack
    #     scroll_x.pack(side=BOTTOM, fill=X)
    #     scroll_y.pack(side=RIGHT, fill=Y)
    #     self.student_table.pack(fill=BOTH, expand=1)
        
        # Treeview (Jahan aap data dikha rahe hain)
        
        self.student_table = ttk.Treeview(table_frame, columns=("id","dep", "course", "year", "sem",  "name", "div", "roll",))
        

        # Columns ki Heading Set Karna
        self.student_table.heading("dep", text="department")
        self.student_table.heading("name", text="Student Name")
        self.student_table.heading("course", text="cource")
        self.student_table.heading("year", text="Year")
        self.student_table.heading("sem", text="semester")
        self.student_table.heading("id", text="Student_id")
        self.student_table.heading("div", text="Division")
        self.student_table.heading("roll", text="Roll No")
        
        self.student_table.pack(fill=tk.BOTH, expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_cursor)
        self.fetch_data()
        
        
    # function decration
    def add_data(self):
        if self.var_dept.get()=="Select department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
            tk.messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost",user="root", password="Bhutki@123", database="student_management_system")
                my_cursor = conn.cursor()
                my_cursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                        int(self.var_std_id.get()),
                                                                                                        self.var_dept.get(),
                                                                                                        self.var_course.get(),
                                                                                                        self.var_year.get(),
                                                                                                        self.var_semester.get(),
                                                                                                        self.var_std_name.get(),
                                                                                                        self.var_div.get(),
                                                                                                        self.var_roll.get(),  
                                                                                                        self.var_gender.get(),
                                                                                                        self.var_dob.get(),
                                                                                                        self.var_email.get(),
                                                                                                        self.var_phone.get(),
                                                                                                        self.var_address.get(),
                                                                                                        self.var_teacher.get(),
                                                                                                        self.var_radio1.get(),
                                                                                                        
                ))
                conn.commit()
                conn.close()
                tk.messagebox.showinfo("Success","Student details has been added successfully",parent=self.root)
            except Exception as es:
                tk.messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)
                             
    #=============================fetch data=========================                     
    def fetch_data(self):
        conn = mysql.connector.connect(host="localhost",user="root", password="Bhutki@123", database="student_management_system")
        my_cursor = conn.cursor()
        my_cursor.execute("select * from student")
        data=my_cursor.fetchall()
        
        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",tk.END, values=i)
            conn.commit()
        conn.close() 
        
    #=============================get cursor========================= 
                 
    def get_cursor(self, event=""):
        cursor_row=self.student_table.focus()
        content=self.student_table.item(cursor_row)
        data=content["values"]
        if len(data)==0:
            return
        
        self.var_dept.set(data[0]),
        self.var_course.set(data[1]),
        self.var_year.set(data[2]),
        self.var_semester.set(data[3]),
        self.var_std_id.set(data[4]),
        self.var_std_name.set(data[5]),
        self.var_div.set(data[6]),
        self.var_roll.set(data[7]),
        self.var_gender.set(data[8]),
        self.var_dob.set(data[9]),
        self.var_email.set(data[10]),
        self.var_phone.set(data[11]),
        self.var_address.set(data[12]),
        self.var_teacher.set(data[13]),
        self.var_radio1.set(data[14]),
        
    #=============================update function========================= 
                 
    def update_data(self):
        if self.var_dept.get()=="" or self.var_std_name.get()=="" or not self.var_std_id.get().isdigit():
            tk.messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                Update= tk.messagebox.askyesno("Update","Do you want to update this student details",parent=self.root)
                if Update>0:    
                    conn = mysql.connector.connect(host="localhost",user="root", password="Bhutki@123", database="student_management_system")
                    my_cursor = conn.cursor()
                    my_cursor.execute("update student set department=%s,course=%s,year=%s,semester=%s,student_name=%s,division=%s,roll_no=%s,gender=%s,dob=%s,email=%s,phone=%s,address=%s,teacher=%s,photo_sample=%s where student_id=%s",(
                        
                                                                                                                                                                        self.var_dept.get(),
                                                                                                                                                self.var_course.get(),
                                                                                                                                                self.var_year.get(),
                                                                                                                                                self.var_semester.get(),
                                                                                                                                                self.var_std_name.get(),
                                                                                                                                                self.var_div.get(),
                                                                                                                                                self.var_roll.get(),
                                                                                                                                                self.var_gender.get(),
                                                                                                                                                self.var_dob.get(),
                                                                                                                                                self.var_email.get(),
                                                                                                                                                self.var_phone.get(),
                                                                                                                                                self.var_address.get(),
                                                                                                                                                self.var_teacher.get(),
                                                                                                                                                self.var_radio1.get(),
                                                                                                                                                int(self.var_std_id.get())
                                                                                                                                                                        
                                                                                                                                                                        )) 
                else:
                    if not Update:
                        return
                messagebox.showinfo("Success","Student details successfully updated",parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()                
            except Exception as es:
                tk.messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)
                
    #=============================delete function=========================
                  
    def delete_data(self):
        if self.var_std_id.get()=="":
            tk.messagebox.showerror("Error","Student_id must be required",parent=self.root)
        else:
            try:
                delete= tk.messagebox.askyesno("Student Delete Page","Do you want to delete this student",parent=self.root)
                if delete>0:
                    conn = mysql.connector.connect(host="localhost",user="root", password="Bhutki@123", database="student_management_system")
                    my_cursor = conn.cursor()
                    sql="delete from student where Student_id=%s"
                    val=(self.var_std_id.get(),)
                    my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                tk.messagebox.showinfo("Delete","Successfully deleted student details",parent=self.root)
            except Exception as es:
                tk.messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)
                            
    #=============================reset function=========================              
    def reset_data(self):
        self.var_dept.set("Select department"),
        self.var_course.set("Select Course"),
        self.var_year.set("Select Year"),
        self.var_semester.set("Select Semester"),
        self.var_std_id.set(""),
        self.var_std_name.set(""),
        self.var_div.set("Select Division"),
        self.var_roll.set(""),
        self.var_gender.set("Select Gender"),
        self.var_dob.set(""),
        self.var_email.set(""),
        self.var_phone.set(""),
        self.var_address.set(""),
        self.var_teacher.set(""),
        self.var_radio1.set(""),    
         
    #=============================generate data set or take photo sample=========================
    import os
    os.makedirs("data", exist_ok=True)

    def generate_dataset(self):
        if self.var_dept.get()=="" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
            tk.messagebox.showerror("Error","All fields are required",parent=self.root)
            return
        else:
            try:
                conn = mysql.connector.connect(host="localhost",user="root", password="Bhutki@123", database="student_management_system")
                my_cursor = conn.cursor()
                my_cursor.execute("select max(Student_id) from student")
                myresult = my_cursor.fetchall()
                id=0
                for x in myresult:
                    id+=1
                my_cursor.execute("update student set department=%s,course=%s,year=%s,semester=%s,student_name=%s,division=%s,roll_no=%s,gender=%s,dob=%s,email=%s,phone=%s,address=%s,teacher=%s,photo_sample=%s where Student_id=%s",(
                                                                                                                                                                        self.var_dept.get(),
                                                                                                                                                self.var_course.get(),
                                                                                                                                                self.var_year.get(),
                                                                                                                                                self.var_semester.get(),
                                                                                                                                                self.var_std_name.get(),
                                                                                                                                                self.var_div.get(),
                                                                                                                                                self.var_roll.get(), 
                                                                                                                                                self.var_gender.get(),
                                                                                                                                                self.var_dob.get(),
                                                                                                                                                self.var_email.get(),
                                                                                                                                                self.var_phone.get(),
                                                                                                                                                self.var_address.get(),
                                                                                                                                                self.var_teacher.get(),
                                                                                                                                                self.var_radio1.get(),
                                                                                                                                                int(self.var_std_id.get()),
                                                                                                                                                                        ))        
                conn.commit()
                self.fetch_data()
                self.reset_data()
                conn.close()    
            
                #=============================load predefined data on face frontals from opencv=========================
                
            #     face_classifier = cv2.CascadeClassifier(
            #         r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\haarcascade_frontalface_default.xml"
            #     )

            #     def face_cropped(img):
            #         gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            #         faces = face_classifier.detectMultiScale(gray, 1.3, 5)

            #         if len(faces) == 0:
            #             return None

            #         for (x, y, w, h) in faces:
            #             return img[y:y+h, x:x+w]


            #     # ===== NEW PART (only this is added) =====
            #     import os

            #     user_id = str(id)                 # existing id
            #     dataset_path = f"data/user_{user_id}"

            #     if not os.path.exists(dataset_path):
            #         os.makedirs(dataset_path)
            #     # ========================================


            #     cap = cv2.VideoCapture(1)

            #     if not cap.isOpened():
            #         messagebox.showerror("Error", "Camera not accessible")
            #         return

            #     img_id = 0

            #     while True:
            #         ret, frame = cap.read()
            #         if not ret:
            #             break

            #         face = face_cropped(frame)

            #         if face is not None:
            #             img_id += 1

            #             face = cv2.resize(face, (450, 450))
            #             face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

            #             # ===== ONLY filename changed =====
            #             file_name_path = f"{dataset_path}/{img_id}.jpg"
            #             cv2.imwrite(file_name_path, face)
            #             # =================================

            #             cv2.putText(face, str(img_id), (50, 50),
            #                         cv2.FONT_HERSHEY_COMPLEX, 2, (255, 255, 255), 2)

            #             cv2.imshow("Cropped Face", face)
            #         else:
            #             cv2.imshow("Frame", frame)

            #         if cv2.waitKey(1) == 13 or img_id == 100:
            #             break


            #     cap.release()
            #     cv2.destroyAllWindows()

            #     messagebox.showinfo(
            #         "Result",
            #         f"Dataset generated successfully for User ID : {user_id}"
            #     )
            # except Exception as es:
            #     tk.messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)
                
                face_classifier = cv2.CascadeClassifier(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\haarcascade_frontalface_default.xml")


                def face_cropped(img):
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    faces = face_classifier.detectMultiScale(gray, 1.3, 5)

                    if len(faces) == 0:
                        return None

                    for (x, y, w, h) in faces:
                        return img[y:y+h, x:x+w]


                cap = cv2.VideoCapture(1)

                if not cap.isOpened():
                    messagebox.showerror("Error", "Camera not accessible")
                    return

                img_id = 0

                while True:
                    ret, frame = cap.read()
                    if not ret:
                        break

                    face = face_cropped(frame)

                    if face is not None:
                        img_id += 1

                        face = cv2.resize(face, (450, 450))
                        face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

                        file_name_path = "data/user." + str(id) + "." + str(img_id) + ".jpg"
                        cv2.imwrite(file_name_path, face)

                        cv2.putText(face, str(img_id), (50, 50),
                                    cv2.FONT_HERSHEY_COMPLEX, 2, (255, 255, 255), 2)

                        cv2.imshow("Cropped Face", face)
                    else:
                        cv2.imshow("Frame", frame)

                    if cv2.waitKey(1) == 13 or img_id == 100:
                        break
                img_id+=1
                    
                cap.release()
                cv2.destroyAllWindows()

                messagebox.showinfo("Result", "Generating dataset completed successfully!")
            except Exception as es:
                tk.messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)                            
                                
            #     face_classifier = cv2.CascadeClassifier(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\haarcascade_frontalface_default.xml")
            #     if face_classifier.empty():
            #         messagebox.showerror("Error", "Haar Cascade file not loaded")
            #         return
            #     def face_cropped(img):
            #         if img is None:
            #             return None
            #         gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            #         faces = face_classifier.detectMultiScale(gray, 1.3, 5)
            #         #scaling factor=1.3
            #         #minimum neighbor=5
                    
            #         if len(faces)==0:
            #             return None
                    
            #         for (x,y,w,h) in faces:
            #             cropped=img[y:y+h, x:x+w]
            #             # return img[y:y+h, x:x+w]
            #             return cropped
            #         None
                          
            #     cap = cv2.VideoCapture(1)
            #     img_id = 0
            #     while True:
            #         ret, my_frame = cap.read()
            #         if not ret or my_frame is None:
            #             img_id
            #             break
                    
            #         cv2.imshow("Frame", my_frame)
            #         cropped_face = face_cropped(my_frame)
            #         if cropped_face is not None:
            #             if cv2.waitKey(1)  == 13:
            #                 break
            #             continue
            #         img_id += 1
                        
            #         face=cv2.resize(face_cropped(my_frame),(450,450))
            #         face=cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)    
            #         file_name_path="data/user."+str(id)+"."+str(img_id)+".jpg"
            #         cv2.imwrite(file_name_path,face)
            #         cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)   
            #         cv2.imshow("Cropped Face",face)
            #         if cv2.waitKey(1)==13 or int(img_id)==100:
            #             break 
                    
            #     img_id+=1    
            #     cap.release()
            #     cv2.destroyAllWindows()
            #     tk.messagebox.showinfo("Result","Generating data set completed!!!") 
            # except Exception as es:
            #     tk.messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)            
                
                                                         
if __name__ == '__main__':
    root =tk.Tk()
    app = Student(root)
    root.mainloop()