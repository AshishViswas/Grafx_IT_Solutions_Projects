from tkinter import *

t = Tk()
Label(t, text='Flavours Restaurant').grid(row=0, column=2)

# Functions
def Total():
    tot = 0
    if i1.get():
        tot+=int(i1.get())*30
    if i2.get():
        tot+=int(i2.get())*30
    if i3.get():
        tot+=int(i3.get())*10
    if i4.get():
        tot+=int(i4.get())*25
    if i5.get():
        tot+=int(i5.get())*35
    if i6.get():
        tot+=int(i6.get())*15
        
    meal_cost.set(tot)
    sc = (tot * 15)/100
    service_charge.set(sc)
    st = (tot * 5)/100
    sales_tax.set(st)
    sb = sc + st
    sub_total.set(sb)
    tc = tot + sb
    total_cost.set(tc)

def Reset():
    meal_cost.set('')
    service_charge.set('')
    sales_tax.set('')
    sub_total.set("")
    total_cost.set('')
    i1.delete(0,END)
    i2.delete(0,END)
    i3.delete(0,END)
    i4.delete(0,END)
    i5.delete(0,END)
    i6.delete(0,END)

# Menu items
Label(t, text='Fries').grid(row=2, column=0)
Label(t, text='Noodles').grid(row=3, column=0)
Label(t, text='Soup').grid(row=4, column=0)
Label(t, text='Burger').grid(row=5, column=0)
Label(t, text='Sandwich').grid(row=6, column=0)
Label(t, text='Drinks').grid(row=7, column=0)

# Bill
Label(t, text='Cost of meal').grid(row=2, column=3)
Label(t, text='Service Charge').grid(row=3, column=3)
Label(t, text='Sales Tax').grid(row=4, column=3)
Label(t, text='Sub Total').grid(row=5, column=3)
Label(t, text='Total Cost').grid(row=6, column=3)

# quantity entry
i1 = Entry(t, bg='skyblue', relief='sunken', borderwidth=5)
i2 = Entry(t, bg='skyblue', relief='sunken', borderwidth=5)
i3 = Entry(t, bg='skyblue', relief='sunken', borderwidth=5)
i4 = Entry(t, bg='skyblue', relief='sunken', borderwidth=5)
i5 = Entry(t, bg='skyblue', relief='sunken', borderwidth=5)
i6 = Entry(t, bg='skyblue', relief='sunken', borderwidth=5)
i1.grid(row=2, column=1)
i2.grid(row=3, column=1)
i3.grid(row=4, column=1)
i4.grid(row=5, column=1)
i5.grid(row=6, column=1)
i6.grid(row=7, column=1)

# rates
Label(t, text='30/-').grid(row=2, column=2)
Label(t, text='30/-').grid(row=3, column=2)
Label(t, text='10/-').grid(row=4, column=2)
Label(t, text='25/-').grid(row=5, column=2)
Label(t, text='35/-').grid(row=6, column=2)
Label(t, text='15/-').grid(row=7, column=2)

# Defining Variables
meal_cost = DoubleVar(value='')
service_charge = DoubleVar(value='')
sales_tax = DoubleVar(value='')
sub_total = DoubleVar(value='')
total_cost = DoubleVar(value='')

# Bill display
Label(t, text="", textvariable=meal_cost, bg='skyblue', padx=55, relief='sunken', borderwidth=5).grid(row=2, column=5)
Label(t, text="", textvariable=service_charge, bg='skyblue', padx=55, relief='sunken', borderwidth=5).grid(row=3, column=5)
Label(t, text="", textvariable=sales_tax, bg='skyblue', padx=55, relief='sunken', borderwidth=5).grid(row=4, column=5)
Label(t, text="", textvariable=sub_total, bg='skyblue', padx=55, relief='sunken', borderwidth=5).grid(row=5, column=5)
Label(t, text="", textvariable=total_cost, bg='skyblue', padx=55, relief='sunken', borderwidth=5).grid(row=6, column=5)

# Percentage
Label(t, text='15%').grid(row=3, column=6)
Label(t, text='5%').grid(row=4, column=6)

# Buttons
total = Button(t, text='Total', command=Total)
reset = Button(t, text='Reset', command=Reset)
quit = Button(t, text='Quit', command=t.destroy)
total.grid(row=10, column=1)
reset.grid(row=10, column=2)
quit.grid(row=10, column=3)
t.geometry('600x250')
mainloop()