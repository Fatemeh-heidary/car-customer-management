from tkinter import*
from fileCustomer import Customer_func
from fileCar import Car_func
screen=Tk()
screen.geometry("400x500")
screen.resizable(False,False)
screen.title("به فروشگاه ما خوش آمدید")
screen.config(bg="#e9f5db")

def close():
    screen.destroy()

def customer():
    Customer_func(screen)

def car():
    Car_func(screen)

def change_color():
    screen.config(bg="#718355")
    lbl.config(bg="#718355")

def about():
    lbl.config(text=" درباره ما")


main_menu=Menu(screen)
screen.config(menu=main_menu)

file_menu=Menu(main_menu,tearoff=0)
main_menu.add_cascade(label="فایل",menu=file_menu)

file_menu.add_command(label="مشتری",command=customer)
file_menu.add_command(label="ماشین",command=car)
file_menu.add_separator()
file_menu.add_command(label="خروج",foreground="red",command=close)


edit_menu=Menu(main_menu,tearoff=0)
main_menu.add_cascade(label="ویرایش",menu=edit_menu)
edit_menu.add_command(label="تغییر رنگ",command=change_color)
edit_menu.add_command(label="درباره ما",command=about)
help_menu=Menu(main_menu,tearoff=0)

lbl=Label(screen,font="nazanin 30 bold",bg="#e9f5db",fg="#252422",text="خوش آمدید")
lbl.place(relx=0.3,rely=0.4)

screen.mainloop()



