from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
import mysql.connector
from tkinter import messagebox

class Employee:

    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title('Employees Management System')

        # Variables
        self.var_dep=StringVar()
        self.var_name=StringVar()
        self.var_mobileno=StringVar() 
        self.var_desig=StringVar()
        self.var_email=StringVar()
        self.var_city=StringVar()
        self.var_address=StringVar()
        self.var_married=StringVar()
        self.var_salary=StringVar()
        self.var_dob=StringVar()
        self.var_doj=StringVar()
        self.var_idproofcomb=StringVar()
        self.var_idproof=StringVar()
        self.var_gender=StringVar()

        lbl_title=Label(self.root,text='EMPLOYEES MANAGEMENT SYSTEM',font=('times new roman',37,'bold'),fg='darkblue',bg='white')
        lbl_title.place(x=0,y=0,width=1530,height=50)

        # logo
        img_logo=Image.open('employee_images/emplogo.png')
        img_logo=img_logo.resize((50,50),Image.Resampling.LANCZOS)
        self.photo_logo=ImageTk.PhotoImage(img_logo)

        self.logo=Label(self.root,image=self.photo_logo)
        self.logo.place(x=270,y=0,width=50,height=50)

        # Frame
        img_frame=Frame(self.root,bd=2,relief=RIDGE,bg='white')
        img_frame.place(x=0,y=50,width=1530,height=160)

        # 1st 
        img1=Image.open('employee_images/emp5.jpg')
        img1=img1.resize((540,160),Image.Resampling.LANCZOS)
        self.photo1=ImageTk.PhotoImage(img1)

        self.img_1=Label(img_frame,image=self.photo1)
        self.img_1.place(x=0,y=0,width=540,height=160)

        # 2nd
        img2=Image.open('employee_images/emp4.jpg')
        img2=img2.resize((540,160),Image.Resampling.LANCZOS)
        self.photo2=ImageTk.PhotoImage(img2)

        self.img_2=Label(img_frame,image=self.photo2)
        self.img_2.place(x=380,y=0,width=540,height=160)

        # 3rd
        img3=Image.open('employee_images/emp6.jpg')
        img3=img3.resize((540,160),Image.Resampling.LANCZOS)
        self.photo3=ImageTk.PhotoImage(img3)

        self.img_3=Label(img_frame,image=self.photo3)
        self.img_3.place(x=850,y=0,width=540,height=160)
        
        #Main Frame
        Main_frame=Frame(self.root,bd=2,relief=RIDGE,bg='white')
        Main_frame.place(x=10,y=220,width=1340,height=510)

        #upper Frame
        upper_frame=LabelFrame(Main_frame,bd=2,relief=RIDGE,bg='white',text='Employee Information',font=('times new roman',11,'bold'),fg='red')
        upper_frame.place(x=10,y=10,width=1320,height=270)

        #Labels and Entry Fields
        lbl_dep=Label(upper_frame,text='Department: ',font=('arial',11,'bold'),bg='white')
        lbl_dep.grid(row=0,column=0,padx=2,sticky=W)

        combo_dep=ttk.Combobox(upper_frame,textvariable=self.var_dep,font=('arial',12,'bold'),width=18,state='readonly')
        combo_dep['value']=('Select Department','Human Resources','IT','Accounting and Finance','Marketing','Research and Development','Production','Transport')
        combo_dep.current(0)
        combo_dep.grid(row=0,column=1,padx=2,pady=10,sticky=W)
        
        # Name
        lbl_name=Label(upper_frame,text='Name: ',font=('arial',12,'bold'),bg='white')
        lbl_name.grid(row=0,column=2,padx=2,pady=7,sticky=W)

        txt_name=ttk.Entry(upper_frame,textvariable=self.var_name,width=22,font=('arial',11,'bold'))
        txt_name.grid(row=0,column=3,padx=2,pady=7)

        # Mobile Number
        lbl_mobileno=Label(upper_frame,text='MobileNo: ',font=('arial',12,'bold'),bg='white')
        lbl_mobileno.grid(row=0,column=4,padx=2,pady=7,sticky=W)

        txt_mobileno=ttk.Entry(upper_frame,textvariable=self.var_mobileno,width=22,font=('arial',11,'bold'))
        txt_mobileno.grid(row=0,column=5,padx=2,pady=7)


        # lbl_Designition
        lbl_designition=Label(upper_frame,text='Designition: ',font=('arial',12,'bold'),bg='white')
        lbl_designition.grid(row=1,column=0,padx=2,pady=7,sticky=W)

        txt_designition=ttk.Entry(upper_frame,textvariable=self.var_desig,width=22,font=('arial',11,'bold'))
        txt_designition.grid(row=1,column=1,padx=2,pady=7)
        
        # Email
        lbl_email=Label(upper_frame,text='Email:',font=('arial',12,'bold'),bg='white')
        lbl_email.grid(row=1,column=2,padx=2,pady=7,sticky=W)

        txt_email=ttk.Entry(upper_frame,textvariable=self.var_email,width=22,font=('arial',11,'bold'))
        txt_email.grid(row=1,column=3,padx=2,pady=7)

        #City
        lbl_city=Label(upper_frame,text='City: ',font=('arial',12,'bold'),bg='white')
        lbl_city.grid(row=1,column=4,padx=2,pady=7,sticky=W)

        com_txt_city=ttk.Combobox(upper_frame,textvariable=self.var_city,font=('arial',12,'bold'),width=18,state='readonly')
        com_txt_city['value']=('Select City','Chopda','Jalgaon','Amalner','Dhule','Nashik','Surat') 
        com_txt_city.current(0)
        com_txt_city.grid(row=1,column=5,padx=2,pady=10,sticky=W)
        
        # Address
        lbl_Address=Label(upper_frame,text='Address:',font=('arial',12,'bold'),bg='white')
        lbl_Address.grid(row=2,column=0,padx=2,pady=7,sticky=W)

        txt_Address=ttk.Entry(upper_frame,textvariable=self.var_address,width=22,font=('arial',11,'bold'))
        txt_Address.grid(row=2,column=1,padx=2,pady=7)


        #Married Status
        lbl_Married_Status=Label(upper_frame,text='Married Status:',font=('arial',12,'bold'),bg='white')
        lbl_Married_Status.grid(row=2,column=2,padx=2,pady=7,sticky=W)

        com_txt_Married=ttk.Combobox(upper_frame,textvariable=self.var_married,font=('arial',12,'bold'),width=18,state='readonly')
        com_txt_Married['value']=('Select Married Status','Married','Unmarried')
        com_txt_Married.current(0)
        com_txt_Married.grid(row=2,column=3,padx=2,pady=7,sticky=W)
        
        # Salary
        lbl_salary=Label(upper_frame,text='Salary(C TC):',font=('arial',12,'bold'),bg='white')
        lbl_salary.grid(row=2,column=4,padx=2,pady=7,sticky=W)

        txt_salary=ttk.Entry(upper_frame,textvariable=self.var_salary,width=22,font=('arial',11,'bold'))
        txt_salary.grid(row=2,column=5,padx=2,pady=7)

        # DOB
        lbl_dob=Label(upper_frame,text='DOB:',font=('arial',12,'bold'),bg='white')
        lbl_dob.grid(row=3,column=0,padx=2,pady=7,sticky=W)

        txt_dob=ttk.Entry(upper_frame,textvariable=self.var_dob,width=22,font=('arial',11,'bold'))
        txt_dob.grid(row=3,column=1,padx=2,pady=7)

        #txt_proof=ttk.Entry(upper_frame,textvariable=self.var_idproof,width=22,font=('arial',11,'bold'))
        #txt_proof.grid(row=4,column=1,padx=2,pady=7)


        #DOJ
        lbl_doj=Label(upper_frame,text='DOJ:',font=('arial',12,'bold'),bg='white')
        lbl_doj.grid(row=3,column=2,padx=2,pady=7,sticky=W)

        txt_doj=ttk.Entry(upper_frame,textvariable=self.var_doj,width=22,font=('arial',11,'bold'))
        txt_doj.grid(row=3,column=3,padx=2,pady=7)

        # Select ID Proof
        # com_txt_proof=ttk.Combobox(upper_frame,textvariable=self.var_idproofcomb,font=('arial',12,'bold'),width=17,state='readonly')
        # com_txt_proof['value']=('Adhar card')
        # com_txt_proof.current(0)
        # com_txt_proof.grid(row=4,column=0,padx=2,pady=7,sticky=W)
        
       # txt_proof=ttk.Entry(upper_frame,textvariable=self.var_idproof,width=22,font=('arial',11,'bold'))
       # txt_proof.grid(row=4,column=1,padx=2,pady=7)

       
        # Select ID Proof
        lbl_proof=Label(upper_frame,text='AadharNo:',font=('arial',12,'bold'),bg='white')
        lbl_proof.grid(row=4,column=0,padx=2,pady=7,sticky=W)

       # com_txt_proof.current(0)
       # com_txt_proof.grid(row=4,column=0,padx=2,pady=7,sticky=W)
        
        txt_proof=ttk.Entry(upper_frame,textvariable=self.var_idproof,width=22,font=('arial',11,'bold'))
        txt_proof.grid(row=4,column=1,padx=2,pady=7)


        # Gender
        lbl_gender=Label(upper_frame,text='Gender:',font=('arial',12,'bold'),bg='white')
        lbl_gender.grid(row=4,column=2,padx=2,pady=7,sticky=W)

        com_txt_gender=ttk.Combobox(upper_frame,textvariable=self.var_gender,font=('arial',12,'bold'),width=18,state='readonly')
        com_txt_gender['value']=('Select Gender','Male','Female')
        com_txt_gender.current(0)
        com_txt_gender.grid(row=4,column=3,padx=2,pady=10,sticky=W)
        
       # mask image
        img_mask=Image.open('employee_images/mask.jpg')
        img_mask=img_mask.resize((220,220),Image.Resampling.LANCZOS)
        self.photomask=ImageTk.PhotoImage(img_mask)

        self.img_mask=Label(upper_frame,image=self.photomask)
        self.img_mask.place(x=1000,y=20,width=150,height=220)
        
        #Button Frame
        button_frame=Frame(upper_frame,bd=2,relief=RIDGE,bg='white')
        button_frame.place(x=1160,y=20,width=150,height=210)
        
        btn_add=Button(button_frame,text="Save",command=self.add_data,font=('arial',15,'bold'),width=12,bg='blue',fg='white')
        btn_add.grid(row=0,column=0,padx=0,pady=5)

        btn_add=Button(button_frame,text="Update",command=self.update_data,font=('arial',15,'bold'),width=12,bg='blue',fg='white')
        btn_add.grid(row=1,column=0,padx=0,pady=5)

        btn_add=Button(button_frame,text="Reset",command=self.reset_data,font=('arial',15,'bold'),width=12,bg='blue',fg='white')
        btn_add.grid(row=2,column=0,padx=0,pady=5)

        btn_add=Button(button_frame,text="Delete",command=self.delete_data,font=('arial',15,'bold'),width=12,bg='blue',fg='white')
        btn_add.grid(row=3,column=0,padx=0,pady=5)

        #down Frame
        down_frame=LabelFrame(Main_frame,bd=2,relief=RIDGE,bg='white',text='Employee Information Table',font=('times new roman',11,'bold'),fg='red')
        down_frame.place(x=10,y=280,width=1320,height=220)

        # search frame
        search_frame=LabelFrame(down_frame,bd=2,relief=RIDGE,bg='white',text='Search Employee Information',font=('times new roman',11,'bold'),fg='red')
        search_frame.place(x=0,y=0,width=1310,height=60)
        
        search_by=Label(search_frame,font=('arial',11,'bold'),text='Search BY',bg='blue',fg='white')
        search_by.grid(row=0,column=0,padx=5,sticky=W)
        
        # search
        self.var_com_search=StringVar()
        com_txt_search=ttk.Combobox(search_frame,textvariable=self.var_com_search,font=('arial',12,'bold'),width=18,state='readonly')
        com_txt_search['value']=('Select Option','Department','Name','MobileNo','Id_proof','Gender','Married','City','Designation','Salary')
        com_txt_search.current(0)
        com_txt_search.grid(row=0,column=1,padx=5,sticky=W)

        self.var_search=StringVar()
        txt_search=ttk.Entry(search_frame,textvariable=self.var_search,width=22,font=('arial',11,'bold'))
        txt_search.grid(row=0,column=2,padx=5)
       
        btn_search=Button(search_frame,text="Search",command=self.search_data,font=('arial',11,'bold'),width=14,bg='blue',fg='white')
        btn_search.grid(row=0,column=3,padx=5)

        btn_ShowAll=Button(search_frame,text="ShowAll",command=self.fetch_data,font=('arial',11,'bold'),width=14,bg='blue',fg='white')
        btn_ShowAll.grid(row=0,column=4,padx=5)

        stayhome=Label(search_frame,text='Wear A Mask',font=('times new roman',30,'bold'),fg='darkblue',bg='white')
        stayhome.place(x=780,y=0,width=600,height=30)
        
        img_logo_mask=Image.open('employee_images/mask.jpg')
        img_logo_mask=img_logo_mask.resize((50,50),Image.Resampling.LANCZOS)
        self.photoimg_logo_mask=ImageTk.PhotoImage(img_logo_mask)

        self_logo=Label(search_frame,image=self.photoimg_logo_mask)
        self_logo.place(x=900,y=0,width=50,height=30)

        ############ employee table #############
        # table Frame
        table_frame=Frame(down_frame,bd=3,relief=RIDGE)
        table_frame.place(x=0,y=60,width=1310,height=170)

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
        
        self.employee_table=ttk.Treeview(table_frame,columns=('dep','name','mobileno','desig',
                                                              'email','city','address','married','salary','dob','doj',
                                                              'idproofcomb','idproof','gender',),
                                                              xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y) 

        scroll_x.config(command=self.employee_table.xview)
        scroll_y.config(command=self.employee_table.yview)

        self.employee_table.heading('dep',text='Department')
        self.employee_table.heading('name',text='Name')
        self.employee_table.heading('mobileno',text='MobileNo')
        self.employee_table.heading('desig',text='Designition')
        self.employee_table.heading('email',text='Email')
        self.employee_table.heading('city',text='City')
        self.employee_table.heading('address',text='Address')
        self.employee_table.heading('married',text='Married')
        self.employee_table.heading('salary',text='Salary')
        self.employee_table.heading('dob',text='DOB')
        self.employee_table.heading('doj',text='DOJ')
        self.employee_table.heading('idproofcomb',text='ID Type')
        self.employee_table.heading('idproof',text='ID PROOF')
        self.employee_table.heading('gender',text='Gender')
        
        self.employee_table['show']='headings'

        self.employee_table.column('dep',width=90)
        self.employee_table.column('name',width=90)
        self.employee_table.column('mobileno',width=90)
        self.employee_table.column('desig',width=90)
        self.employee_table.column('email',width=90)
        self.employee_table.column('city',width=90)
        self.employee_table.column('address',width=90)
        self.employee_table.column('married',width=90)
        self.employee_table.column('salary',width=90)
        self.employee_table.column('dob',width=90)
        self.employee_table.column('doj',width=90)
        self.employee_table.column('idproofcomb',width=90)
        self.employee_table.column('idproof',width=90)
        self.employee_table.column('gender',width=90)

        self.employee_table.pack(fill=BOTH,expand=1)
        self.employee_table.bind("<ButtonRelease>",self.get_cursor)


        self.fetch_data()

    # *************Function Declaration********************

    def add_data(self):
        if self.var_dep.get()=="" or self.var_email.get()=="": 
            messagebox.showerror('Error','All Fields are Required')
        else:
            try:
                conn=mysql.connector.connect(host='localhost',username='root',password='mansi06@sonar',database='emloyeemanagementsys')
                my_cursor=conn.cursor()
                my_cursor.execute('insert into employee1 values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)',(

                                                                                                                    self.var_dep.get(),
                                                                                                                    self.var_name.get(),
                                                                                                                    self.var_mobileno.get(), 
                                                                                                                    self.var_desig.get(),
                                                                                                                    self.var_email.get(),
                                                                                                                    self.var_city.get(),
                                                                                                                    self.var_address.get(),
                                                                                                                    self.var_married.get(),
                                                                                                                    self.var_salary.get(),
                                                                                                                    self.var_dob.get(),
                                                                                                                    self.var_doj.get(),
                                                                                                                    self.var_idproofcomb.get(),
                                                                                                                    self.var_idproof.get(),
                                                                                                                    self.var_gender.get()


                                                                                                            ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo('success','Employee data has been added',parent=self.root)
            except Exception as es:
                messagebox.showerror('Error',f'Due To:{str(es)}',parent=self.root)                

    #fetch Data
    def fetch_data(self):
        conn=mysql.connector.connect(host='localhost',username='root',password='mansi06@sonar',database='emloyeemanagementsys')
        my_cursor=conn.cursor() 
        my_cursor.execute('select * from employee1')
        data=my_cursor.fetchall()
        if len(data)!=0:
            self.employee_table.delete(*self.employee_table.get_children())
            for i in data:
                self.employee_table.insert("",END,values=i)
            conn.commit()
        conn.close()

    #get cursor

    def get_cursor(self,event=""):
        cursor_row=self.employee_table.focus()
        content=self.employee_table.item(cursor_row)
        data=content['values']

        self.var_dep.set(data[0])
        self.var_name.set(data[1])
        self.var_mobileno.set(data[2])
        self.var_desig.set(data[3])
        self.var_email.set(data[4])
        self.var_city.set(data[5])
        self.var_address.set(data[6])
        self.var_married.set(data[7])
        self.var_salary.set(data[8])
        self.var_dob.set(data[9])
        self.var_doj.set(data[10])
        self.var_idproofcomb.set(data[11])
        self.var_idproof.set(data[12])
        self.var_gender.set(data[13])


    def update_data(self):
        if self.var_dep.get()=="" or self.var_email.get()=="": 
            messagebox.showerror('Error','All Fields are Required')
        else:
            try:
                update=messagebox.askyesno('Update','Are you sure to update this employee data')
                if update>0:
                    conn=mysql.connector.connect(host='localhost',username='root',password='mansi06@sonar',database='emloyeemanagementsys')
                    my_cursor=conn.cursor()
                    my_cursor.execute('Update employee1 set Department=%s,Name=%s,MobileNo=%s,Designation=%s,Email=%s,City=%s,Address=%s,Married_status=%s,Salary=%s,Dob=%s,Doj=%s,ID_proof_type=%s,Gender=%s where id_proof=%s',(
                                                                                                                                                                                                                                        self.var_dep.get(),
                                                                                                                                                                                                                                        self.var_name.get(),
                                                                                                                                                                                                                                        self.var_mobileno.get(), 
                                                                                                                                                                                                                                        self.var_desig.get(),
                                                                                                                                                                                                                                        self.var_email.get(),
                                                                                                                                                                                                                                        self.var_city.get(),
                                                                                                                                                                                                                                        self.var_address.get(),
                                                                                                                                                                                                                                        self.var_married.get(),
                                                                                                                                                                                                                                        self.var_salary.get(),
                                                                                                                                                                                                                                        self.var_dob.get(),
                                                                                                                                                                                                                                        self.var_doj.get(),
                                                                                                                                                                                                                                        self.var_idproofcomb.get(),
                                                                                                                                                                                                                                        self.var_gender.get(),
                                                                                                                                                                                                                                        self.var_idproof.get()
                                                                                                                                                                                                                                    ))
                else:
                    if not update:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo('success','Employee data Successfully Updated',parent=self.root)
            except Exception as es:
                messagebox.showerror('Error',f'Due To:{str(es)}',parent=self.root)
    #Reset 
    def reset_data(self):
        self.var_dep.set("Select Department")
        self.var_name.set("")
        self.var_mobileno.set("")
        self.var_desig.set("")
        self.var_email.set("")
        self.var_city.set("")
        self.var_address.set("")
        self.var_married.set("Married")
        self.var_salary.set("")
        self.var_dob.set("")
        self.var_doj.set("")
        self.var_idproofcomb.set("Select ID PROOF")
        self.var_idproof.set("")
        self.var_gender.set("")

    #delete
    def delete_data(self):
       
            try:
                Delete=messagebox.askyesno('Delete','Are you sure to delete this employee data')
                if Delete>0:
                    conn=mysql.connector.connect(host='localhost',username='root',password='mansi06@sonar',database='emloyeemanagementsys')
                    my_cursor=conn.cursor()
                    sql='delete from employee1 where id_proof=%s'
                    value=(self.var_idproof.get(),)
                    my_cursor.execute(sql,value)
                else :
                    if not Delete:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo('Delete','Employee data Successfully Deleted',parent=self.root)
            except Exception as es:
                messagebox.showerror('Error',f'Due To:{str(es)}',parent=self.root)

    #Search
    def search_data(self):
        if self.var_com_search.get=='' or self.var_search.get()=='':
            messagebox.showerror('Error','Please Select Option')
        else:
            try:
                conn=mysql.connector.connect(host='localhost',username='root',password='mansi06@sonar',database='emloyeemanagementsys')
                my_cursor=conn.cursor()
                my_cursor.execute('select * from employee1 where ' +str(self.var_com_search.get())+" LIKE'%" +str(self.var_search.get() +"%'"))
                rows=my_cursor.fetchall()
                if len(rows)!=0:
                    self.employee_table.delete(* self.employee_table.get_children())
                    for i in rows:
                        self.employee_table.insert("",END,values=i)
                conn.commit
                conn.close()
            except Exception as es:
                messagebox.showerror('Error',f'Due To:{str(es)}',parent=self.root)   

if __name__=="__main__":
    root=Tk()
    obj=Employee(root)
    root.mainloop()