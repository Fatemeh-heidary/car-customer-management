from tkinter import*
from tkinter import ttk
from tkinter import messagebox
from tkinter import font


def Customer_func(screen):
    screen.withdraw()
    screen_customer=Toplevel(screen)
    screen_customer.geometry("1040x520+120+50")
    screen_customer.config(bg="#cfe1b9")
    screen_customer.title("امور مشتریان")
    screen_customer.resizable(False,False)

    frm=Frame(screen_customer,width=400,height=500,background="#718355")
    frm.place(relx=0.61,rely=0.02)

    global lblname
    lblname=Label(frm,text="نام" ,font="nazanin 12 bold",fg="black",bg="#718355")
    lblname.place(relx=0.8,rely=0.08)

    global lblphone
    lblphone=Label(frm, text="شماره تماس", font="nazanin 12 bold", fg="black", bg="#718355")
    lblphone.place(relx=0.7, rely=0.2)

    lblage = Label(frm, text="سن", font="nazanin 12 bold", fg="black", bg="#718355")
    lblage.place(relx=0.8, rely=0.3)

    lbljens= Label(frm, text="جنسیت", font="nazanin 12 bold", fg="black", bg="#718355")
    lbljens.place(relx=0.78, rely=0.4)

    global tvalname
    tvalname=StringVar()
    entryname=Entry(frm,textvariable=tvalname,width=28)
    entryname.place(relx=0.2,rely=0.08)


    global tvalphone
    tvalphone=StringVar()
    entryphone=Entry(frm, textvariable=tvalphone, width=28)
    entryphone.place(relx=0.2, rely=0.2)


    global combo
    combo=ttk.Combobox(frm,width=25,values=age(),state="readonly")
    combo.set("یک گزینه انتخاب کنید")
    combo.place(relx=0.2,rely=0.3)

    global jens
    jens=IntVar()
    rdiwoman=Radiobutton(frm,text="خانم",variable=jens,value=1,bg="#718355",font="nazanin 10 bold")
    rdiwoman.place(relx=0.5,rely=0.4)

    rdiman = Radiobutton(frm, text="اقا", variable=jens, value=2, bg="#718355",font="nazanin 10 bold")
    rdiman.place(relx=0.2, rely=0.4)


    btninsert=Button(frm,text="اضاف کردن",bg="#b5c99a",width=32,font="nazanin 10 bold",command=insert)
    btninsert.place(relx=0.18,rely=0.5)

    btnsearch = Button(frm, text="جستجو کردن", bg="#b5c99a", width=32, font="nazanin 10 bold",command=search)
    btnsearch.place(relx=0.18, rely=0.57)

    btnup = Button(frm, text="ویرایش کردن", bg="#b5c99a", width=32, font="nazanin 10 bold",command=up)
    btnup.place(relx=0.18, rely=0.64)

    btndelete= Button(frm, text="حذف کردن", bg="#b5c99a", width=32, font="nazanin 10 bold",command=delete)
    btndelete.place(relx=0.18, rely=0.71)

    btnclear = Button(frm, text="پاک کردن", bg="#b5c99a", width=32, font="nazanin 10 bold",command=clear)
    btnclear.place(relx=0.18, rely=0.78)

    btnreturn= Button(frm, text="بازگشت به فرم اصلی", bg="#b5c99a", width=32, font="nazanin 10 bold",command=lambda:close_form(screen_customer,screen))
    btnreturn.place(relx=0.18, rely=0.85)


    global tb1
    tb1=ttk.Treeview(screen_customer,columns=("جنسیت","سن","تلفن","نام"),show="headings",height=24)
    tb1.heading("نام",text="نام")
    tb1.heading("تلفن",text="تلفن")
    tb1.heading("سن", text="سن")
    tb1.heading("جنسیت", text="جنسیت")

    tb1.column("نام",width=150,anchor="center")
    tb1.column("تلفن", width=150, anchor="center")
    tb1.column("سن", width=100, anchor="center")
    tb1.column("جنسیت", width=100, anchor="center")

    tb1.place(relx=0.04,rely=0.02)


def age():
    lst=[]
    for i in range(141):
        lst.append(i)
    return lst
lst_customer=[]


def load_table():
  for i in tb1.get_children():
      tb1.delete(i)
  for item in lst_customer:
      tb1.insert("","end",value=(item["Jensiat"],item["Age"],item["Phone"],item["Name"]))




def check(dic):
    for item in lst_customer:
        if("Name"in item and "Phone" in item and "Name" in dic and "Phone" in dic and
        item["Name"]==dic["Name"] and item["Phone"] ==dic["Phone"]):
         return False
    return True




def insert():
    name=tvalname.get()
    phone=tvalphone.get()
    age=combo.get()
    if jens.get()==1:
        jensiat="خانم"
    else:
        jensiat="اقا"


    dic_cus={
        "Name":name,
        "Phone":phone,
        "Age":age,
        "Jensiat":jensiat
    }

    if int(age)>=18:
        if check(dic_cus):
           lst_customer.append(dic_cus)
           load_table()
           messagebox.showinfo("نتیجه","با موفقیت ثبت شد")
        else:
           messagebox.showerror("توجه","این شخص با این شماره تماس قبلا ذخیره شده است")
    else:
        messagebox.showwarning("توجه","سن شما غیرمجاز است")




def search():
    if tvalname.get()=="":
        messagebox.showinfo("توجه","لطفا یک اسم وارد کنید")
        lblname.focus_set()
        return
    if tvalphone.get()=="":
        messagebox.showinfo("توجه","لطفا یک شماره تماس وارد کنید")
        lblphone.focus_set()
        return
    dic_search={"name":tvalname.get(),"phone":tvalphone.get()}
    if not check(dic_search):
        for i in tb1.get_children():
            value=tb1.item(i)["values"]
            if dic_search["name"]==value[0]and dic_search["phone"]==value[1]:
                tb1.selection_set(i)
                tb1.focus(i)
    else:
        messagebox.showerror("نتیجه","این شخص با این شماره وجود ندارد")


def delete():
    if tvalname.get()=="":
        messagebox.showerror("توجه","لطفا یک اسم جهت جستجو وارد کنید")
        lblname.focus_set()
        return
    if tvalphone.get()=="":
        messagebox.showerror("توجه","یک شماره جهت جستجو وارد کنید")
        lblphone.focus_set()
        return
    dic_delete={"Name":tvalname.get(),"Phone":tvalphone.get()}
    if not check(dic_delete):
        for item in lst_customer:
            if item["Name"]==tvalname.get() and item["Phone"]==tvalphone.get():
               lst_customer.remove(item)
               load_table()
               messagebox.showerror("نتیجه","حذف شد")
            else:
                messagebox.showwarning("نتیجه", "شخص مورد نظر وجود ندارد")

def clear():
     lst_customer=[]
     for i in tb1.get_children():
         tb1.delete(i)
     tvalname.set("")
     tvalphone.set("")


def oneclick():
    row=tb1.selection()
    item=tb1.item(row[0])["values"]
    tvalname.set(item[3])
    tvalphone.set(item[2])
    combo.current(item[1])
    if item[0]=="خانم":
        jens.set(1)
    else:
        jens.set(2)
        tb1.bind("<Double-1",oneclick)


def up():
    row=tb1.selection()
    if not row:
        messagebox.showerror("توجه","لطفا یک سطر انتخاب کنید")
        return

    if jens.get()==1:
        j="خانم"
    else:
        j="اقا"

    tb1.item(row[0],values=(j,combo.get(),tvalphone.get(),tvalname.get()))


def close_form(screen_customer,screen):
    screen_customer.withdraw()
    screen.deiconify()
