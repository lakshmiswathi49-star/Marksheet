from tkinter import *
import mysql.connector
from tkinter import ttk
from tkcalendar import *
from datetime import datetime
root = Tk()
root.title("project")
root.geometry("2000x2000")
root.configure(bg='light blue')

re = StringVar()
nam = StringVar()
fnam=StringVar()
joi = StringVar()
cors = StringVar()
#stf = StringVar()
rad=StringVar()
qua=StringVar()
db=StringVar()
serc=StringVar()
t1=StringVar()   #search combo
rad.set(" ")


def new():
    re.set(" ")
    nam.set(" ")
    fnam.set(" ")
    joi.set(" ")
    cors.set(" ")
    rad.set(" ")
    qua.set(" ")
    db.set(" ")
    serc.set(" ")
    
def show():
    mydb = mysql.connector.connect(host="localhost", user="root", password="root", database="pro")
    tree = ttk.Treeview(root, columns=("Reg.no", "Name", "Course","Join_date","Qualification","Gender" ), show="headings")
    tree.place(x=710,y=180)
# Define column headings
    tree.heading("Reg.no", text="Reg.no")
    tree.heading("Name", text="Name")
    tree.heading("Course", text="Course")
    tree.heading("Join_date", text="Join_date")
    tree.heading("Qualification", text="Qualification")
    tree.heading("Gender", text="Gender")
    
    tree.column("Reg.no", width=50)
    tree.column("Name", width=200)
    tree.column("Course", width=120)
    tree.column("Join_date", width=100)
    tree.column("Qualification", width=100)
    tree.column("Gender", width=60)
    mycur = mydb.cursor()
    mycur.execute("SELECT * FROM info2")  # Replace with your table name
    rows = mycur.fetchall()
    for row in rows:
        tree.insert("", "end", values=row)
    mycur.close()
    mydb.close()

def save():
    mydb = mysql.connector.connect(host="localhost", user="root", password="root", database="pro")
    r = re.get()
    n = nam.get()
    c = cors.get()
    j = joi.get()
    q=qua.get()
    ra=rad.get()
    mycur = mydb.cursor()
    try:
        Join_date = datetime.strptime(j,'%d/%m/%Y').date() 
        print(f"Formatted join date: {Join_date}")
    except:
        print("Invalid date format. Please use DD/MM/YYYY.")
        return

    sql = "insert into info2(Reg_no, Name,Course,Join_date,Qualification,Gender) VALUES (%s, %s, %s, %s, %s, %s);"
    val = (r,n,c,Join_date,q,ra)
    mycur.execute(sql, val)
    mydb.commit()
    mydb.close()
    print("Data submitted successfully.")

    tree.insert("", "end", values=(r,n,c,Join_date,q,ra))
    tree.place(x=720,y=180)
'''
def show():
    mydb = mysql.connector.connect(host="localhost", user="root", password="root", database="pro")
    r = re.get()
    n = nam.get()
    c = cors.get()
    j = joi.get()
    q=qua.get()
    ra=rad.get()
    mycur = mydb.cursor()
    sql = "SELECT * FROM info2;"
    #val = (r,n,c,j,q,ra)  
    mycur.execute(sql)
    mydb.close()
    '''
'''
def submit():
    mydb = mysql.connector.connect(host="localhost", user="root", password="root", database="pro")
    
    r = re.get()
    n = nam.get()
    c = cor.get()
    j = joi.get()
    q=qua.get()
    ra=rad.get()

    try:
        join_date = datetime.strptime(j, '%d/%m/%Y').date() 
        print(f"Formatted join date: {join_date}")
    except:
        print("Invalid date format. Please use DD/MM/YYYY.")
        return
    
    mycur = mydb.cursor()
    
    sql = "insert into info(reg_no, join_date, student_name, course_name, fees, staff_name, status) VALUES (%s, %s, %s, %s, %s, %s, %s);"
    val = (r, join_date, n, c, f, st, s)
    mycur.execute(sql, val)
    mydb.commit()
    mydb.close()
    print("Data submitted successfully.")
'''

#title
ln=Label(root,text="STUDENTS DETAILS", font=("Elephant", 12),bg="pink",height=3).pack()

reg = Label(root, text="Register No", font=("Elephant", 12),bg="light blue").place(x=450, y=150)
reg = Entry(root, font=("Elephant", 12), width=12, textvariable=re).place(x=550, y=150)

dat=Label(root,text="Date",font=("Elephant", 12),bg="light blue").place(x=450,y=100)
da = DateEntry(root, date_pattern="dd/mm/yyyy",textvariable=joi).place(x=550, y=100)

name = Label(root, text="Name", font=("Elephant", 12),bg="light blue").place(x=100, y=100)
name = Entry(root, font=("Elephant", 12), width=12, textvariable=nam).place(x=250, y=105)

dob=Label(root,text="DOB",font=("Elephant", 12),bg="light blue").place(x=100,y=150)
dob = DateEntry(root, date_pattern="dd/mm/yyyy",textvariable=db).place(x=250, y=150)

faname = Label(root, text="Father Name", font=("Elephant", 12),bg="light blue").place(x=100, y=200)
faname = Entry(root, font=("Elephant", 12), width=12, textvariable=fnam).place(x=250, y=200)

quali= Label(root, text="Qualification", font=("Elephant", 12),bg="light blue").place(x=100, y=250)
values1 = ['10th','12th','UG','PG']
cmb = ttk.Combobox(root, value=values1, textvariable=qua).place(x=250, y=250)

gen = Label(root, text="Gender", font=("Elephant", 12),bg="light blue").place(x=100, y=300)
values=[("male","male"),("female","female")]
for text,value in values:
    Radiobutton(root,text="male",value="male",variable=rad,bg="light blue").place(x=250,y=300)
    Radiobutton(root,text="female",value="female",variable=rad,bg="light blue").place(x=320,y=300)

    
cor = Label(root, text="Course", font=("Elephant", 12),bg="light blue").place(x=450, y=200)
values2=['DOA','DOM','COA','DACP','FullStack','Front-End','Back-End']
cmb=ttk.Combobox(root,value=values2,textvariable=cors).place(x=550,y=200)

frm=Frame(root,bg="lightgrey",relief=GROOVE,height=500,width=700).place(x=700,y=100)

main_frame=Frame(frm,height=420,width=630,relief=GROOVE).place(x=710,y=150)
ser=Label(root,text="Search",font=("Elephant", 12),bg="black",fg="white").place(x=750,y=103)


def comb():
    try:
        mydb = mysql.connector.connect(host="localhost", user="root", password="root", database="pro")
        mycur = mydb.cursor()
        mycur.execute("SELECT Reg_no FROM info2")  # Replace with your actual SQL query
        reg_numbers = mycur.fetchall()
        reg_no_list = [str(item[0]) for item in reg_numbers]  # Convert each reg_no to string
        cmb = ttk.Combobox(root, values=reg_no_list,textvariable=t1).place(x=815,y=104)
        mydb.commit()
        
    except ValueError:
        print("Invalid input! Please enter a valid integer.")
comb()

def search():
    mydb = mysql.connector.connect(host="localhost", user="root", password="root", database="pro")
    tree = ttk.Treeview(root, columns=("Reg.no", "Name", "Course","Join_date","Qualification","Gender" ), show="headings")
    tree.place(x=720,y=180)
# Define column headings
    tree.heading("Reg.no", text="Reg.no")
    tree.heading("Name", text="Name")
    tree.heading("Course", text="Course")
    tree.heading("Join_date", text="Join_date")
    tree.heading("Qualification", text="Qualification")
    tree.heading("Gender", text="Gender")
    
    tree.column("Reg.no", width=50)
    tree.column("Name", width=200)
    tree.column("Course", width=120)
    tree.column("Join_date", width=100)
    tree.column("Qualification", width=100)
    tree.column("Gender", width=60)
    mycur = mydb.cursor()
    sql="SELECT * FROM info2 where Reg_no=%s;"
    val = (str(t1.get()),)
    mycur.execute(sql,val)  # Replace with your table name
    rows = mycur.fetchall()
    for row in rows:
        tree.insert("", "end", values=row)
    mycur.close()
    mydb.close()

def delete():
    mydb = mysql.connector.connect(host="localhost", user="root", password="root", database="pro")
    r=re.get()
    n=nam.get()
    mycur=mydb.cursor()
    sql="delete from info2 where Reg_no=%s or Name= %s;"
    val =(r,n)
    mycur.execute(sql,val)
    mydb.commit()
    
# Create vertical and horizontal scrollbars
v_scrollbar = Scrollbar(frm, orient="vertical")
h_scrollbar = Scrollbar(frm, orient="horizontal")

# Create a Treeview widget with horizontal and vertical scrollbars
tree = ttk.Treeview(frm, columns=("Reg.no", "Name", "Course","Join_date","Qualification","Gender" ), show="headings", 
                    yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)

# Define headings
tree.heading("Reg.no", text="Reg.no")
tree.heading("Name", text="Name")
tree.heading("Course", text="Course")
tree.heading("Join_date", text="Join_date")
tree.heading("Qualification", text="Qualification")
tree.heading("Gender", text="Gender")

# Set column widths (to make horizontal scrolling visible)
tree.column("Reg.no", width=50)
tree.column("Name", width=200)
tree.column("Course", width=120)
tree.column("Join_date", width=100)
tree.column("Qualification", width=100)
tree.column("Gender", width=60)


# Add some sample data


# Place the Treeview widget
    

# Link the scrollbars to the Treeview
v_scrollbar.config(command=tree.yview)
h_scrollbar.config(command=tree.xview)

# Place the scrollbars
v_scrollbar.pack(side="right", fill="y")
h_scrollbar.pack(side="bottom", fill="x")




# Buttons
bt1 = Button(root, text="New", font=("Elephant", 11),bg="blue",fg="white",command=new).place(x=100, y=50)
bt1 = Button(root, text="Save", font=("Elephant", 11),bg="blue",fg="white", command=save).place(x=170, y=50)
bt1 = Button(root, text="Delete", font=("Elephant", 11),bg="blue",fg="white",command=delete).place(x=240, y=50)
bt1 = Button(root, text="Search", font=("Elephant", 10),bg="blue",fg="white",command=search).place(x=1000, y=105)
bt1 = Button(root, text="show all", font=("Elephant", 10),bg="blue",fg="white",command=show).place(x=1090, y=105)
