from tkinter import*
from tkinter import ttk
from tkinter import messagebox
from tkinter import font


def Car_func(screen):
    screen.withdraw()
    screen_car=Toplevel(screen)
    screen_car.geometry("1040x520+120+50")
    screen_car.config(bg="#cfe1b9")
    screen_car.title("ثبت نام ماشین")
    screen_car.resizable(False,False)


    frm=Frame(screen_car,width=1015,height=200,background="#718355")
    frm.place(relx=0.015,rely=0.02)

    global lblname
    lblname = Label(frm, text="نام ماشین", font="nazanin 12 bold", fg="black", bg="#718355")
    lblname.place(relx=0.88, rely=0.1)

    global lblpelak
    lblpelak = Label(frm, text="پلاک", font="nazanin 12 bold", fg="black", bg="#718355")
    lblpelak.place(relx=0.90, rely=0.3)

    global lblprice
    lblprice = Label(frm, text="قیمت", font="nazanin 12 bold", fg="black", bg="#718355")
    lblprice.place(relx=0.90, rely=0.5)

    global lblyear
    lblyear = Label(frm, text="سال ساخت", font="nazanin 12 bold", fg="black", bg="#718355")
    lblyear.place(relx=0.88, rely=0.7)

    global lblcolor
    lblcolor= Label(frm, text="رنگ", font="nazanin 12 bold", fg="black", bg="#718355")
    lblcolor.place(relx=0.37, rely=0.1)

    global lblfuel
    lblfuel= Label(frm, text="نوع سوخت", font="nazanin 12 bold", fg="black", bg="#718355")
    lblfuel.place(relx=0.35, rely=0.4)

    global tvalname
    tvalname = StringVar()
    entryname = Entry(frm, textvariable=tvalname, width=28)
    entryname.place(relx=0.68, rely=0.1)

    global tvalpelak
    tvalpelak = StringVar()
    entrypelak = Entry(frm, textvariable=tvalpelak, width=28)
    entrypelak.place(relx=0.68, rely=0.3)

    global tvalprice
    tvalprice = StringVar()
    entryprice = Entry(frm, textvariable=tvalprice, width=28)
    entryprice.place(relx=0.68, rely=0.5)

    global tvalcolor
    tvalcolor = StringVar()
    entrycolor = Entry(frm, textvariable=tvalcolor, width=28)
    entrycolor.place(relx=0.18, rely=0.1)



    def year():
        lst_year=[]
        for i in range(1380,1405):
             lst_year.append(i)
        return lst_year


    global combo
    combo = ttk.Combobox(frm, width=25, values=year(), state="readonly")
    combo.set("یک گزینه انتخاب کنید")
    combo.place(relx=0.68, rely=0.7)

    global valpetrol
    valpetrol = IntVar()
    checkbpetrol =Checkbutton(frm, text="بنزین", font="nazanin 12 bold", bg="#718355", fg="black", variable=valpetrol)
    checkbpetrol.place(relx=0.3, rely=0.6)

    global valgas
    valgas = IntVar()
    checkbgas =Checkbutton(frm, text="گاز", font="nazanin 12 bold", bg="#718355", fg="black", variable=valgas)
    checkbgas.place(relx=0.2, rely=0.6)

    global valgasoline
    valgasoline = IntVar()
    checkbgasoline =Checkbutton(frm, text="گازوییل", font="nazanin 12 bold", bg="#718355", fg="black",variable=valgasoline)
    checkbgasoline.place(relx=0.1, rely=0.6)

    global tb1
    tb1 = ttk.Treeview(screen_car, columns=("نوع سوخت", "رنگ", "سال ساخت","قیمت","پلاک","نام ماشین"), show="headings", height=13)
    tb1.heading("نام ماشین", text="نام ماشین")
    tb1.heading("پلاک", text="پلاک")
    tb1.heading("قیمت", text="قیمت")
    tb1.heading("سال ساخت", text="سال ساخت")
    tb1.heading("رنگ", text="رنگ")
    tb1.heading("نوع سوخت", text="نوع سوخت")

    tb1.column("نام ماشین", width=130, anchor="center")
    tb1.column("پلاک", width=110, anchor="center")
    tb1.column("قیمت", width=110, anchor="center")
    tb1.column("سال ساخت", width=110, anchor="center")
    tb1.column("رنگ", width=110, anchor="center")
    tb1.column("نوع سوخت", width=180, anchor="center")

    tb1.place(relx=0.02, rely=0.42)


    btninsert=Button(screen_car,text="اضاف کردن",bg="#718355",width=24,font="nazanin 10 bold",command=insert)
    btninsert.place(relx=0.78,rely=0.43)

    btnsearch = Button(screen_car, text="جستجو کردن", bg="#718355", width=24, font="nazanin 10 bold",command=search)
    btnsearch.place(relx=0.78, rely=0.52)

    btnup = Button(screen_car, text="ویرایش کردن", bg="#718355", width=24, font="nazanin 10 bold",command=up)
    btnup.place(relx=0.78, rely=0.61)

    btndelete= Button(screen_car, text="حذف کردن", bg="#718355", width=24, font="nazanin 10 bold",command=delete)
    btndelete.place(relx=0.78, rely=0.70)

    btnclear = Button(screen_car, text="پاک کردن", bg="#718355", width=24, font="nazanin 10 bold")
    btnclear.place(relx=0.78, rely=0.79)

    btnreturn= Button(screen_car, text="بازگشت به فرم اصلی", bg="#718355", width=24, font="nazanin 10 bold",command=lambda:close_form(screen_car,screen))
    btnreturn.place(relx=0.78, rely=0.88)


lst_car=[]
def check(newpelak):
       for item in lst_car:
         if item["Pelak"]==newpelak:
            return False
       return True


def load_table():
    for row in tb1.get_children():
        tb1.delete(row)
    for item in lst_car:
        tb1.insert("","end",values=(item["Fuel"],item["Color"],item["Year"],item["Price"],item["Pelak"],item["Name"]))



def insert():
     if tvalpelak.get()=="":
         messagebox.showerror("خطا","لطفا فیلد پلاک را پر کنید")
         tvalpelak.focus_set()
         return
     name=tvalname.get()
     pelak=tvalpelak.get()
     price=tvalprice.get()
     year=combo.get()
     color=tvalcolor.get()


     fuel=[]
     if valpetrol.get():
         fuel.append("بنزین")
     if valgas.get():
         fuel.append("گاز")
     if valgasoline.get():
         fuel.append("گازوییل")

     if not fuel:
         fuel="نامشخص"
     else:
         fuel=",".join(fuel)


     dic={
         "Name":name,
         "Pelak":pelak,
         "Price":price,
         "Year":year,
         "Color":color,
         "Fuel":fuel
     }


     if check(tvalpelak.get()):
           lst_car.append(dic)
           load_table()
     else:
        messagebox.showwarning("توجه","ماشین با این پلاک قبلا ذخیره شده است")


        tvalname.set("")
        tvalpelak.set("")
        tvalprice.set("")
        tvalcolor.set("")
        valpetrol.set(0)
        valgas.set(0)
        valgasoline.set(0)


def up():
    row=tb1.selection()
    if not row:
        messagebox.showerror("توجه","لطفا یک سطر انتخاب کنید")
        return

def search():

        if tvalname.get() == "":
            messagebox.showinfo("توجه", "لطفا یک اسم ماشین وارد کنید")
            lblname.focus_set()
            return
        if tvalpelak.get() == "":
            messagebox.showinfo("توجه", "لطفا یک پلاک وارد کنید")
            lblpelak.focus_set()
            return
        dic_search = {"Name": tvalname.get(), "Pelak": tvalpelak.get()}
        if not check(dic_search):
            for i in tb1.get_children():
                value = tb1.item(i)["values"]
                if dic_search["Name"] == value[0] and dic_search["Pelak"] == value[1]:
                    tb1.selection_set(i)
                    tb1.focus(i)
        else:
            messagebox.showerror("نتیجه", "این ماشین با این شماره پلاک وجود ندارد")



def delete():
    if tvalname.get()=="":
        messagebox.showerror("توجه","لطفا یک اسم ماشین جهت جستجو وارد کنید")
        lblname.focus_set()
        return
    if tvalpelak.get()=="":
        messagebox.showerror("توجه","یک شماره پلاک جهت جستجو وارد کنید")
        lblpelak.focus_set()
        return
    dic_delete={"Name":tvalname.get(),"Pelak":tvalpelak.get()}
    if not check(dic_delete):
        for item in lst_car:
            if item["Name"]==tvalname.get() and item["Pelak"]==tvalpelak.get():
               lst_car.remove(item)
               load_table()
               messagebox.showerror("نتیجه","حذف شد")
            else:
                messagebox.showwarning("نتیجه", "شخص مورد نظر وجود ندارد")


def close_form(screen_car,screen):
    screen_car.withdraw()
    screen.deiconify()

