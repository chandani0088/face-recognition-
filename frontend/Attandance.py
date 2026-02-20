from tkinter import*
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox       
import mysql.connector
import cv2
import os
import csv
from tkinter import filedialog
      
mydata=[]
# Zaroori hai: Tkinter aur ImageTK ko import karna

class attandance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Student Management System")
        self.root.configure(bg="white")
        
        #=====varaibles=====
        self.var_attandance_id=StringVar()
        self.var_roll=StringVar()
        self.var_name=StringVar()   
        self.var_date=StringVar()
        self.var_department=StringVar()
        self.var_time=StringVar()
        self.var_attendance=StringVar()
        
         # First Image
        img=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\16.jpg")
        img=img.resize((800,200),Image.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        
        title_lbl=Label(self.root, image=self.photoimg,text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="blue")
        title_lbl.place(x=0,y=0,width=800,height=200)
        
        # second Image
        img1=Image.open(r"C:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\17.jpg")
        img1=img1.resize((800,200),Image.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        title_lbl=Label(self.root, image=self.photoimg1,text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="blue")
        title_lbl.place(x=800,y=0,width=800,height=200)
        
        
        title_lbl=Label(self.root, text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE",font=("times new roman",30,"bold"),bg="white",fg="darkblue")
        title_lbl.place(x=0,y=200,width=1530,height=45)
        
            # left frame
        
        left_frame = tk.LabelFrame(self.root, bd=2, relief=tk.RIDGE, text="Student Attandance Details", font=("times new roman", 15, "bold"), bg="white")
        left_frame.place(x=10, y=245, width=730, height=600)
    
        # left image
        img3=Image.open(r"c:\Users\rupes\OneDrive\Desktop\face recognition system\frontend\my_images\2.jpg")
        img3=img3.resize((720,130),Image.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        title_lbl=Label(left_frame, image=self.photoimg3)
        title_lbl.place(x=5,y=10,width=720,height=130)
        
        st_left_frame = tk.LabelFrame(left_frame, bd=2, relief=tk.RIDGE, text="Student Attandance Details", font=("times new roman", 15, "bold"), bg="white")
        st_left_frame.place(x=10, y=150, width=710, height=360)
        
        #lebels and entries
        
        # studentId
        lbl_attandance_id = tk.Label(st_left_frame, text="attandance_id:", font=("times new roman", 12, "bold"), bg="white")
        lbl_attandance_id.grid(row=0, column=0, padx=10, pady=5, sticky=tk.W)
        
        ent_attandance_id = tk.Entry(st_left_frame, textvariable=self.var_attandance_id, font=("times new roman", 12), bg="white")
        ent_attandance_id.grid(row=0, column=1, padx=10, pady=5, sticky=tk.W)
        
        #roll
        lbl_roll = tk.Label(st_left_frame, text="Roll No:", font=("times new roman", 12, "bold"), bg="white")
        lbl_roll.grid(row=0, column=2, padx=10, pady=5, sticky=tk.W)
        ent_roll = tk.Entry(st_left_frame,textvariable=self.var_roll, font=("times new roman", 12), bg="white")
        ent_roll.grid(row=0, column=3, padx=10, pady=5, sticky=tk.W)
        
        #name
        lbl_name = tk.Label(st_left_frame, text="Name:", font=("times new roman", 12, "bold"), bg="white")
        lbl_name.grid(row=1, column=0, padx=10, pady=5, sticky=tk.W)
        
        ent_name = tk.Entry(st_left_frame, textvariable=self.var_roll, font=("times new roman", 12), bg="white")
        ent_name.grid(row=1, column=1, padx=10, pady=5, sticky=tk.W)
        
        #date
        lbl_date = tk.Label(st_left_frame, text="Date:", font=("times new roman", 12, "bold"), bg="white")
        lbl_date.grid(row=1, column=2, padx=10, pady=5, sticky=tk.W)
        
        ent_date = tk.Entry(st_left_frame,textvariable=self.var_date, font=("times new roman", 12), bg="white")
        ent_date.grid(row=1, column=3, padx=10, pady=5, sticky=tk.W)
        
        #department
        lbl_department = tk.Label(st_left_frame,textvariable=self.var_department, text="Department:", font=("times new roman", 12, "bold"), bg="white")
        lbl_department .grid(row=2, column=0, padx=10, pady=5, sticky=tk.W)
        ent_department = tk.Entry(st_left_frame, font=("times new roman", 12), bg="white")
        ent_department .grid(row=2, column=1, padx=10, pady=5, sticky=tk.W)
        
        #time
        lbl_time = tk.Label(st_left_frame, text="Time:", font=("times new roman", 12, "bold"), bg="white")
        lbl_time.grid(row=2, column=2, padx=10, pady=5, sticky=tk.W)
        ent_time = tk.Entry(st_left_frame,textvariable=self.var_time, font=("times new roman", 12), bg="white")
        ent_time.grid(row=2, column=3, padx=10, pady=5, sticky=tk.W)
        
        #attendance Status
        lbl_attendance = tk.Label(st_left_frame, text="Attendance Status:", font=("times new roman", 12, "bold"), bg="white")
        lbl_attendance.grid(row=3, column=0, padx=10, pady=5, sticky=tk.W)
        combo_attendance = ttk.Combobox(st_left_frame,textvariable=self.var_attendance, font=("times new roman", 12), state="readonly", width=17)
        combo_attendance["values"] = ("Status", "Present", "Absent")
        combo_attendance.grid(row=3, column=1, padx=10, pady=5, sticky=tk.W)
        combo_attendance.current(0)
        
        #button frame
        btn_frame = tk.Frame(st_left_frame, bd=2, relief=tk.RIDGE, bg="white")
        btn_frame.place(x=0, y=300, width=700, height=35)
        
        #import csv button
        import_csv_btn = tk.Button(btn_frame, text="Import CSV",command=self.import_csv, font=("times new roman", 12, "bold"), bg="blue", fg="white", width=17)
        import_csv_btn.grid(row=0, column=0, padx=5, pady=2)
        
        #export csv button
        export_csv_btn = tk.Button(btn_frame, text="Export CSV",command=self.export_csv, font=("times new roman", 12, "bold"), bg="blue", fg="white", width=17)
        export_csv_btn.grid(row=0, column=1, padx=5, pady=2)
        
        #update button  
        update_btn = tk.Button(btn_frame, text="Update", font=("times new roman", 12, "bold"), bg="blue", fg="white", width=17)
        update_btn.grid(row=0, column=2, padx=5, pady=2)    
        
        #reset button   
        reset_btn = tk.Button(btn_frame, text="Reset",command=self.reset_data, font=("times new roman", 12, "bold"), bg="blue", fg="white", width=17)
        reset_btn.grid(row=0, column=3, padx=5, pady=2)
        
        
        # Frame 2: Right Side (Details/Search)
        right_frame = tk.LabelFrame(self.root, bd=2, relief=tk.RIDGE, text="Attandance Details", font=("times new roman", 15, "bold"), bg="white")
        right_frame.place(x=740, y=245, width=750, height=600)
        
        table_frame = tk.Frame(right_frame, bd=2, relief=tk.RIDGE, bg="white")
        table_frame.place(x=5, y=10, width=730, height=500)
        
        #scroll bars
        scroll_x = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL) 
        scroll_y = ttk.Scrollbar(table_frame, orient=tk.VERTICAL)
        self.attandance_table = ttk.Treeview(table_frame, column=("attandance_id", "roll", "name", "date", "department", "time", "attendance"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.config(command=self.attandance_table.xview)
        scroll_y.config(command=self.attandance_table.yview)
        
        self.attandance_table.heading("attandance_id", text="Attandance ID")
        self.attandance_table.heading("roll", text="Roll No")   
        self.attandance_table.heading("name", text="Name")
        self.attandance_table.heading("date", text="Date")
        self.attandance_table.heading("department", text="Department")
        self.attandance_table.heading("time", text="Time")
        self.attandance_table.heading("attendance", text="Attendance Status")
        
        self.attandance_table["show"] = "headings"
        
        self.attandance_table.column("attandance_id", width=100)
        self.attandance_table.column("roll", width=100)
        self.attandance_table.column("name", width=100)
        self.attandance_table.column("date", width=100) 
        self.attandance_table.column("department", width=100)
        self.attandance_table.column("time", width=100)
        self.attandance_table.column("attendance", width=100)       
        
        self.attandance_table.pack(fill=tk.BOTH, expand=1)
        self.attandance_table.bind("<ButtonRelease>", self.get_cursor)
        
        #================================fetch data=============================
    def fetch_data(self):
        self.attandance_table.delete(*self.attandance_table.get_children())
        for i in mydata:
            self.attandance_table.insert("", END, values=i) 
    #import csv        
    def import_csv(self):
        global mydata
        mydata.clear()
        mydata.clear()
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"), ("All File", "*.*")), parent=self.root)
        with open(fln) as myfile:
            csvread = csv.reader(myfile, delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetch_data(mydata)
    #export csv
    def export_csv(self): 
        try:
            if len(mydata) < 1:
                messagebox.showerror("No Data", "No data found to export", parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"), ("All File", "*.*")), parent=self.root)
            with open(fln, mode="w", newline="") as myfile:
                exp_write = csv.writer(myfile, delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Exported", "Your data has been exported to " + os.path.basename(fln) + " successfully", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)               
           
    def get_cursor(self, event=""):
        cursor_row = self.attandance_table.focus()
        content = self.attandance_table.item(cursor_row)
        data = content["values"]
        
        self.var_attandance_id.set(data[0])
        self.var_roll.set(data[1])
        self.var_name.set(data[2])
        self.var_date.set(data[3])
        self.var_department.set(data[4])
        self.var_time.set(data[5])
        self.var_attendance.set(data[6]) 
        
    #reset function
    def reset_data(self):
        self.var_attandance_id.set("")
        self.var_roll.set("")
        self.var_name.set("")
        self.var_date.set("")
        self.var_department.set("")
        self.var_time.set("")
        self.var_attendance.set("")           
               
        
    
         
         
        
        
        
        
        



if __name__ == '__main__':
    root =Tk()  # tkinter ko tk ke roop mein import karna
    cbj = attandance(root)
    root.mainloop()            