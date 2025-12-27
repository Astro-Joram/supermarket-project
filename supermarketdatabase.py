from tkinter import *
import tkinter as tk
from tkinter import ttk
from tkinter import Menu
from tkinter import messagebox
import sqlite3
import hashlib


def initialize_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()



superm=tk.Tk()
superm.geometry('1100x1000')
superm.title('CAPITAL SHOPPERS')
initialize_db()



frame1=Frame(superm,width=1100,height=1000)
frame2=Frame(superm,width=1100,height=1000)
frame3=Frame(superm,width=1100,height=1000)
frame4=Frame(superm,width=1100,height=1000)
frame5=Frame(superm,width=1100,height=1000)

for frame in (frame1,frame2,frame3,frame4,frame5):
    frame.grid(row=1,column=1,sticky='nsew')


menubar=Menu(frame3)
def mnus(current_frame):
 #MENUE SECTION
      clear() 
      if current_frame not in [frame2, frame3,frame5]:
        return 
      filemenu=Menu(menubar,tearoff=0) 
      filemenu2=Menu(menubar,tearoff=0)
      menubar.add_cascade(label='File',menu=filemenu)
      filemenu.add_command(label='save')
      filemenu.add_command(label='print')
      filemenu.add_command(label='LOG OUT',command=lambda:theframe(frame1))
      filemenu.add_separator()
      superm.config(menu=menubar) 
      menubar.add_cascade(label='Views',menu=filemenu2)
      filemenu2.add_command(label='View products',command=lambda:theframe(frame5))
      filemenu2.add_cascade(label='View sales',command=lambda:theframe(frame5))
      filemenu2.add_separator()
      superm.config(menu=menubar)
def clear():
  menubar.delete(0,'end')
  superm.config(menu=menubar)
  
def theframe(frame):
  frame.tkraise()
  mnus(frame)

#LOGIN FRAME
Label(frame1,text='L O G I N',fg='red',font=("size=40")).place(x=500,y=50,anchor='center')
Label(frame1,text='USERNAME',font=("size=20")).place(x=300,y=100)
entry1=Entry(frame1)
entry1.place(x=450,y=105)
Label(frame1,text='PASSWORD',font=("size=20")).place(x=300,y=200)
entry2=Entry(frame1)
entry2.place(x=450,y=205)

# Login Function
def login_user():
    username = entry1.get()
    password = entry2.get()

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()
    conn.close()

    if result and result[0] == hash_password(password):
        messagebox.showinfo('VALIDATED', f"Welcome, {username}!")
        if username == "admin":
            entry1.delete(0, END)
            entry2.delete(0, END)
            theframe(frame2)  
        else:
            entry1.delete(0, END)
            entry2.delete(0, END)
            theframe(frame3) 
    else:
        messagebox.showerror("Invalid credentials", "Please check your username and password.")

btn = Button(frame1, text='     LOGIN     ', fg='green', command=login_user)
btn.place(x=430, y=300)
btn2=Button(frame1,text='  Have no account...Sign up.!  ',border=0,fg='blue',command=lambda:theframe(frame4)).place(x=400,y=350)

#SIGNUP FRAME
Label(frame4,text='S I G N  U P',fg='red',font=("size=40")).place(x=500,y=50,anchor='center')
Label(frame4,text='USERNAME',font=("size=20")).place(x=300,y=100)
entryS=Entry(frame4)
entryS.place(x=450,y=105)
Label(frame4,text='PASSWORD',font=("size=20")).place(x=300,y=200)
entrySS=Entry(frame4)
entrySS.place(x=450,y=205)

# Sign Up Function
def register_user():
    
    username = entryS.get()
    password = entrySS.get()

    if not username or not password:
        messagebox.showerror('EMPTY FIELDS', "Fields cannot be empty")
        return

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                       (username, hash_password(password)))
        conn.commit()
        messagebox.showinfo("Signup successful!", 'Signed up successfully.')
        entryS.delete(0, END)
        entrySS.delete(0, END)
    except sqlite3.IntegrityError:
        messagebox.showerror("Username already exists", "Please choose a different username.")
    finally:
        conn.close()


btn2 = Button(frame4, text='     SIGN UP    ', fg='green', command=register_user)
btn2.place(x=430, y=300)
btn2=Button(frame4,text='  Already have an account...Log in.!  ',border=0,fg='blue',command=lambda:theframe(frame1)).place(x=400,y=350)


#ADMINISTRATOR FRAME
Label(frame2,text='A D M I N I S T R A T O R',fg='red',font=("size=40")).place(x=500,y=50,anchor='center')
Label(frame2,text='PRODUCT ID',font=('size=10')).place(x=100,y=100)
idone=Entry(frame2)
idone.place(x=270,y=105)
Label(frame2,text='PRODUCT NAME',font=('size=10')).place(x=100,y=200)
nameone=Entry(frame2)
nameone.place(x=270,y=205)
Label(frame2,text='PRODUCT QUANTITY',font=('size=10')).place(x=500,y=100)
qone=Entry(frame2)
qone.place(x=710,y=105)
Label(frame2,text='PRODUCT PRICE',font=('size=10')).place(x=500,y=200)
priceone=Entry(frame2)
priceone.place(x=710,y=205)

Label(frame2,text='Search Product',font=('size=5')).place(x=405,y=250)
serch=Entry(frame2)
serch.place(x=415,y=280)

add=Button(frame2,text='ADD PRODUCT').place(x=300,y=320)
update=Button(frame2,text='U P D A T E').place(x=450,y=320)
remove=Button(frame2,text='REMOVE PRODUCT').place(x=600,y=320)


table=ttk.Treeview(frame2,columns=('nm','pr','qan'),show='headings')
table.heading('nm',text='PRODUCT NAME')
table.heading('pr',text='PRICE')
table.heading('qan',text='QUANTITY')
table.place(x=200,y=380)

#RECIPT METHOD
def shw():
    text1=idone.get()
    text2=nameone.get()
    text3=priceone.get()
    text4=qone.get()
    text5=dateone.get()
    rone.config(text=text1)
    rtwo.config(text=text2)
    rthree.config(text=text3)
    rfour.config(text=text4)
    rfive.config(text=text5)


#EMPLOYEE FRAME

Label(frame3,text='E M P L O Y E E',fg='red',font=("size=40")).place(x=500,y=30,anchor='center')
Label(frame3,text='CUSTOMER ID',font=('size=10')).place(x=20,y=100)
idone=tk.Entry(frame3,width=30)
idone.place(x=190,y=105)
Label(frame3,text='PRODUCT NAME',font=('size=10')).place(x=20,y=200)
nameone=tk.Entry(frame3,width=30)
nameone.place(x=190,y=205)
Label(frame3,text='QUANTITY',font=('size=10')).place(x=20,y=300)
priceone=tk.Entry(frame3,width=30)
priceone.place(x=190,y=305)
Label(frame3,text='PRICE',font=('size=10')).place(x=440,y=100)
qone=tk.Entry(frame3,width=30)
qone.place(x=510,y=105)
Label(frame3,text='DATE',font=('size=10')).place(x=440,y=200)
dateone=tk.Entry(frame3,width=30)
dateone.place(x=510,y=205)

Label(frame3,text='Search Sales',font=('size=5')).place(x=500,y=250)
serch=Entry(frame3)
serch.place(x=510,y=280)


#RECIEPT
frame=LabelFrame(frame3,width=315,height=300,labelanchor='n',text='CAPITAL SHOPPERS RECIEPT')
frame.place(x=700,y=100)
Label(frame,text='==================================').place(x=20,y=10)
Label(frame,text='CUSTOMER ID :').place(x=15,y=40)
rone=tk.Label(frame,text='""')
rone.place(x=150,y=40)
Label(frame,text='PRODUCT NAME :').place(x=15,y=80)
rtwo=tk.Label(frame,text='""')
rtwo.place(x=150,y=80)
Label(frame,text='QUANTITY :').place(x=15,y=120)
rthree=tk.Label(frame,text='""')
rthree.place(x=150,y=120)
Label(frame,text='PRICE :').place(x=15,y=160)
rfour=tk.Label(frame,text='""')
rfour.place(x=150,y=160)
Label(frame,text='DATE :').place(x=15,y=200)
rfive=tk.Label(frame,text='""')
rfive.place(x=150,y=200)
Label(frame,text='**THANK YOU**').place(x=110,y=230)
Label(frame,text='============================').place(x=40,y=250)



add=Button(frame3,text='ADD SALES',command=shw).place(x=20,y=360)
update=Button(frame3,text='U P D A T E',command=shw).place(x=150,y=360)
remove=Button(frame3,text='REMOVE SALES').place(x=300,y=360)



table=ttk.Treeview(frame3,columns=('cid','pdt','qnt','prc','tm'),show='headings')
table.heading('cid',text='CUSTOMER ID')
table.heading('pdt',text='PRODUCT')
table.heading('qnt',text='QUANTITY')
table.heading('prc',text='PRICE')
table.heading('tm',text='DATE')
table.place(x=10,y=430)

#views FRAME
table=ttk.Treeview(frame5,columns=('cid','pdt','qnt','prc','tm'),show='headings')
table.heading('cid',text='CUSTOMER ID')
table.heading('pdt',text='PRODUCT')
table.heading('qnt',text='QUANTITY')
table.heading('prc',text='PRICE')
table.heading('tm',text='DATE')
table.place(x=30,y=80)

table=ttk.Treeview(frame5,columns=('cid','pdt','qnt','prc','tm'),show='headings')
table.heading('cid',text='CUSTOMER ID')
table.heading('pdt',text='PRODUCT')
table.heading('qnt',text='QUANTITY')
table.heading('prc',text='PRICE')
table.heading('tm',text='DATE')
table.place(x=30,y=330)


theframe(frame1)
superm.mainloop()