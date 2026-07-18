
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from tkinter.ttk import Combobox
import sqlite3
 
 
def create_mainwindow():
    root = Tk()
    root.geometry('800x600')
    root.title('Pikachu')
    root.rowconfigure(0, weight=1)
    root.rowconfigure(1, weight=6)
 
    return root
 
root = create_mainwindow()
 
def main_page(parent):
    clear_frame(parent)
    page = Frame(parent,width=800, height=600, bg='light blue').place(x=0,y=0)
    Label(page,bg='white',width=13,height=4).place(x=0,y=0)
    Label(page,bg='black',width=115,height=4).place(x=0,y=0)
   
    Button(page,font='Tahoma 9 ',image=pikachu2,height=50,relief=FLAT,width=87,bg='#BEBEBE',command=lambda:main_page(parent)).place(x=5,y=5)
    Button(page,font='Tahoma 9 bold',image=bill,text='Calculate \nElectricity Bill',width=126,height=48,relief=FLAT,command=lambda:ceb(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=103,y=5)
    Button(page,font='Tahoma 9 bold',image=fan,text='Calculate Unit',width=126,height=48,relief=FLAT,command=lambda:calculate_unit(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=242,y=5)
    Button(page,font='Tahoma 9 bold',image=lightning,text='Calculate \nElectrical Power',width=126,height=48,relief=FLAT,command=lambda:cep(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=381,y=5)
    Button(page,font='Tahoma 9 bold',image=calculators,text='Calculator',width=126,height=48,relief=FLAT,command=lambda:calculator(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=520,y=5)
    Button(page,font='Tahoma 9 bold',image=setting,text='Setting',width=126,height=48,relief=FLAT,command=lambda:setting_page(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=659,y=5)
 
    Label(page,image=pikachu).place(x=0,y=65)
    Label(page,bg='black',height=18,width=48).place(x=143,y=143)
    Label(page,bg='#FFFFF0',height=17,width=46).place(x=150,y=150)
    Label(page,text='Welcome',font='Tahoma 26 bold',bg='#FFFFF0').place(x=240,y=170)
    Label(page,text='To Pikachu',font='Tahoma 20 bold',bg='#FFFFF0').place(x=250,y=220)
    Label(page,text='Application Calculate',font='Tahoma 20 bold',bg='#FFFFF0').place(x=170,y=270)
    Label(page,text='Electricity',font='Tahoma 20 bold',bg='#FFFFF0').place(x=250,y=320)
    Label(page,image=pikachu4,bg='#FFFFF0').place(x=387,y=335)

    Button(page,text='ประวัติ',font='Tahoma 20 bold',width=12,height=1,command=lambda:history(parent),bg='#EEDD82',fg='black').place(x=210,y=470)
 
    return page

def history(parent) :
    clear_frame(parent)
    page = Frame(parent,width=800, height=600, bg='light blue').place(x=0,y=0)
    Label(page,bg='white',width=13,height=4).place(x=0,y=0)
    Label(page,bg='black',width=115,height=4).place(x=0,y=0)
   
    Button(page,font='Tahoma 9 ',image=pikachu2,height=50,relief=FLAT,width=87,bg='#BEBEBE',command=lambda:main_page(parent)).place(x=5,y=5)
    Button(page,font='Tahoma 9 bold',image=bill,text='Calculate \nElectricity Bill',width=126,height=48,relief=FLAT,command=lambda:ceb(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=103,y=5)
    Button(page,font='Tahoma 9 bold',image=fan,text='Calculate Unit',width=126,height=48,relief=FLAT,command=lambda:calculate_unit(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=242,y=5)
    Button(page,font='Tahoma 9 bold',image=lightning,text='Calculate \nElectrical Power',width=126,height=48,relief=FLAT,command=lambda:cep(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=381,y=5)
    Button(page,font='Tahoma 9 bold',image=calculators,text='Calculator',width=126,height=48,relief=FLAT,command=lambda:calculator(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=520,y=5)
    Button(page,font='Tahoma 9 bold',image=setting,text='Setting',width=126,height=48,relief=FLAT,command=lambda:setting_page(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=659,y=5)
    Label(page,image=pikachu3).place(x=0,y=65)

    mount = ['January','February','March','April','May','June','July','August','September','October','November','December']
    Label(page,text='History',font='Tahoma 18 bold',bg='#fcd123').place(x=390,y=80)
    Label(page,text='เดือน',font='Tahoma 14 bold',bg='#faca22').place(x=140,y=130)
    Label(page,text='พ.ศ.',font='Tahoma 14 bold',bg='#faca22').place(x=330,y=130)

    Combobox(page,values=mount,font='Tahoma 14 ',width=10,textvariable=findm).place(x=200,y=130)
    Entry(page,font='Tahoma 14 ',width=10,textvariable=findy).place(x=380,y=130)

    Label(page,text='ปี',font='Tahoma 14 bold',bg='#faca22').place(x=490,y=130)

    Button(page,image=serch,command=lambda:find_history(parent,findm.get(),findy.get())).place(x=530,y=130)
    Button(page,text='clear all',font='Tahoma 18 bold',bg='#EEDD82',fg='black',width=10,command=unit_delete_all1).place(x=600,y=130)

    tree = ttk.Treeview(page, columns=('unit','ft','svfee','result','mount','year'), show='headings')
    tree.place(x=50,y=200)
    tree.configure(columns=['unit','ft','svfee','result','mount','year'])
    style = ttk.Style()
    style.configure("Treeview.Heading", font=(None, 16))

    tree.heading('unit', text='จำนวนที่ใช้')
    tree.heading('ft', text='ค่า Ft')
    tree.heading('svfee', text='ค่าบริการ')
    tree.heading('result', text='ยอดรวม')
    tree.heading('mount', text='เดือน')
    tree.heading('year', text='ปี')

    tree.column('unit', width=120)
    tree.column('ft', width=120)
    tree.column('svfee', width=120)
    tree.column('result', width=120)
    tree.column('mount', width=120)
    tree.column('year', width=110)

    conn = ebill_connect_database()
    curr = conn.cursor()
    sql = 'SELECT * FROM history'
    curr.execute(sql)
    electname = curr.fetchall()
    conn.close()

    for i, v in enumerate(electname):
        # bind each column
        tree.insert('', END, values=(v[0], v[1], v[2], v[3], v[4], v[5]))

    tree.bind('<<TreeviewSelect>>', item_selected1)

def find_history(parent,findmount,findyear) :
    clear_frame(parent)
    page = Frame(parent,width=800, height=600, bg='light blue').place(x=0,y=0)
    Label(page,bg='white',width=13,height=4).place(x=0,y=0)
    Label(page,bg='black',width=115,height=4).place(x=0,y=0)
    
    Button(page,font='Tahoma 9 ',image=pikachu2,height=50,relief=FLAT,width=87,bg='#BEBEBE',command=lambda:main_page(parent)).place(x=5,y=5)
    Button(page,font='Tahoma 9 bold',image=bill,text='Calculate \nElectricity Bill',width=126,height=48,relief=FLAT,command=lambda:ceb(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=103,y=5)
    Button(page,font='Tahoma 9 bold',image=fan,text='Calculate Unit',width=126,height=48,relief=FLAT,command=lambda:calculate_unit(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=242,y=5)
    Button(page,font='Tahoma 9 bold',image=lightning,text='Calculate \nElectrical Power',width=126,height=48,relief=FLAT,command=lambda:cep(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=381,y=5)
    Button(page,font='Tahoma 9 bold',image=calculators,text='Calculator',width=126,height=48,relief=FLAT,command=lambda:calculator(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=520,y=5)
    Button(page,font='Tahoma 9 bold',image=setting,text='Setting',width=126,height=48,relief=FLAT,command=lambda:setting_page(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=659,y=5)
    Label(page,image=pikachu3).place(x=0,y=65)

    mount = ['January','February','March','April','May','June','July','August','September','October','November','December']
    Label(page,text='History',font='Tahoma 18 bold',bg='#fcd123').place(x=390,y=80)
    Label(page,text='เดือน',font='Tahoma 14 bold',bg='#faca22').place(x=140,y=130)
    Label(page,text='พ.ศ.',font='Tahoma 14 bold',bg='#faca22').place(x=330,y=130)

    Combobox(page,values=mount,font='Tahoma 14 ',width=10,textvariable=findm).place(x=200,y=130)
    Entry(page,font='Tahoma 14 ',width=10,textvariable=findy).place(x=380,y=130)
    # findm.set(find_m.get())
    # findy.set(find_y.get())
    Label(page,text='ปี',font='Tahoma 14 bold',bg='#faca22').place(x=490,y=130)

    Button(page,image=serch,command=lambda:find_history(parent,findm.get(),findy.get())).place(x=530,y=130)
    Button(page,text='clear',font='Tahoma 18 bold',bg='#EEDD82',fg='black',width=10,command=unit_delete_all2).place(x=600,y=130)
    Button(page,text='ย้อนกลับ',font='Tahoma 18 bold',bg='#EEDD82',fg='black',width=10,command=lambda:history(parent)).place(x=330,y=450)

    tree = ttk.Treeview(page, columns=('unit','ft','svfee','result','mount','year'), show='headings')
    tree.place(x=50,y=200)
    tree.configure(columns=['unit','ft','svfee','result','mount','year'])
    style = ttk.Style()
    style.configure("Treeview.Heading", font=(None, 16))

    tree.heading('unit', text='จำนวนที่ใช้')
    tree.heading('ft', text='ค่า Ft')
    tree.heading('svfee', text='ค่าบริการ')
    tree.heading('result', text='ยอดรวม')
    tree.heading('mount', text='เดือน')
    tree.heading('year', text='ปี')

    tree.column('unit', width=120)
    tree.column('ft', width=120)
    tree.column('svfee', width=120)
    tree.column('result', width=120)
    tree.column('mount', width=120)
    tree.column('year', width=110)

    conn = ebill_connect_database()
    curr = conn.cursor()
    sql = 'SELECT * FROM history WHERE mount = ? and year = ?'
    curr.execute(sql,[findmount,findyear])
    electname = curr.fetchall()
    conn.close()

    for i, v in enumerate(electname):
        # bind each column
        tree.insert('', END, values=(v[0], v[1], v[2], v[3], v[4], v[5]))

    tree.bind('<<TreeviewSelect>>', item_selected1)


def ceb(parent):
    clear_frame(parent)
    set_uspy()
    page = Frame(parent,width=800, height=600, bg='pink').place(x=0,y=0)
    Label(page,bg='white',width=13,height=4).place(x=0,y=0)
    Label(page,bg='black',width=115,height=4).place(x=0,y=0)
   
    Button(page,font='Tahoma 9 ',image=pikachu2,height=50,relief=FLAT,width=87,bg='#BEBEBE',command=lambda:main_page(parent)).place(x=5,y=5)
    Button(page,font='Tahoma 9 bold',image=bill,text='Calculate \nElectricity Bill',width=126,height=48,relief=FLAT,command=lambda:ceb(parent),compound=LEFT,bg='#FFCC00',fg='#708090').place(x=103,y=5)
    Button(page,font='Tahoma 9 bold',image=fan,text='Calculate Unit',width=126,height=48,relief=FLAT,command=lambda:calculate_unit(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=242,y=5)
    Button(page,font='Tahoma 9 bold',image=lightning,text='Calculate \nElectrical Power',width=126,height=48,relief=FLAT,command=lambda:cep(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=381,y=5)
    Button(page,font='Tahoma 9 bold',image=calculators,text='Calculator',width=126,height=48,relief=FLAT,command=lambda:calculator(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=520,y=5)
    Button(page,font='Tahoma 9 bold',image=setting,text='Setting',width=126,height=48,relief=FLAT,command=lambda:setting_page(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=659,y=5)
    
    Label(page,image=pikachu3).place(x=0,y=65)

    Label(page,text='Calculate Electricity Bill',font='Tahoma 18 bold',bg='#fcd123').place(x=280,y=80)
    Label(page,text='จำนวนที่ใช้ไป/ต่อเดือน',font='Tahoma 14 bold',bg='#faca22').place(x=90,y=130)
    Label(page,text='ค่า Ft',font='Tahoma 14 bold',bg='#f7c422').place(x=240,y=190)
    Label(page,text='ค่าไฟฟ้า(สำหรับหอพัก)',font='Tahoma 14 bold',bg='#f4bd22').place(x=90,y=250)
    Label(page,text='ค่าบริการรายเดือน',font='Tahoma 14 bold',bg='#f0b721').place(x=130,y=310)
    Label(page,text='ภาษีมูลค่าเพิ่ม',font='Tahoma 14 bold',bg='#edae21').place(x=170,y=370)
    Label(page,text='ต้องชำระทั้งสิ้น',font='Tahoma 14 bold',bg='#e9a623').place(x=165,y=430)
 
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_unit,bg='#FFDAB9').place(x=300,y=130)
    Entry(page,font='Tahoma 14 ',width=25,state='readonly',textvariable=spy_ft).place(x=300,y=190)
    Entry(page,font='Tahoma 14 ',width=25,state='readonly',textvariable=spy_epr).place(x=300,y=250)
    Entry(page,font='Tahoma 14 ',width=25,state='readonly',textvariable=spy_svfee).place(x=300,y=310)
    Entry(page,font='Tahoma 14 ',width=25,state='readonly',textvariable=spy_vat).place(x=300,y=370)
    Entry(page,font='Tahoma 14 ',width=25,state='readonly',textvariable=spy_paid).place(x=300,y=430)
 
    Label(page,text='ยูนิต (u)',font='Tahoma 14 bold',bg='#faca22').place(x=560,y=130)
    Label(page,text='บาท/ยูนิต',font='Tahoma 14 bold',bg='#f7c422').place(x=560,y=190)
    Label(page,text='บาท (หากไม่ใช่ = 0)',font='Tahoma 14 bold',bg='#f4bd22').place(x=560,y=250)
    Label(page,text='บาท',font='Tahoma 14 bold',bg='#f0b721').place(x=560,y=310)
    Label(page,text='ร้อยละ',font='Tahoma 14 bold',bg='#edae21').place(x=560,y=370)
    Label(page,text='บาท',font='Tahoma 14 bold',bg='#e9a623').place(x=560,y=430)
 
    Button(page,text='คำนวณ',font='Tahoma 14 bold',width=21,height=2,command=lambda:call_bill(parent,spy_unit.get()),bg='#EEDD82',fg='black').place(x=300,y=500)
    Button(page,image=setting,text='ตั้งค่า',font='Tahoma 14 bold',width=100,height=55,command=lambda:setting_page(parent),compound=LEFT,bg='#EEDD82',fg='black').place(x=580,y=500)
    Button(page,text='บันทึกประวัติ',font='Tahoma 14 bold',width=14,height=2,command=lambda:history_page(parent),bg='#EEDD82',fg='black').place(x=100,y=500)
 
    return page

def history_page(parent):
    mount = ['January','February','March','April','May','June','July','August','September','October','November','December']
    if spy_paid.get() =="":
        messagebox.showwarning("Admin","กรุณาคำนวณก่อน.")
    else :
        clear_frame(parent)
        set_uspy()
        page = Frame(parent,width=800, height=600, bg='pink').place(x=0,y=0)
        Label(page,bg='white',width=13,height=4).place(x=0,y=0)
        Label(page,bg='black',width=115,height=4).place(x=0,y=0)
    
        Button(page,font='Tahoma 9 ',image=pikachu2,height=50,relief=FLAT,width=87,bg='#BEBEBE',command=lambda:main_page(parent)).place(x=5,y=5)
        Button(page,font='Tahoma 9 bold',image=bill,text='Calculate \nElectricity Bill',width=126,height=48,relief=FLAT,command=lambda:ceb(parent),compound=LEFT,bg='#FFCC00',fg='#708090').place(x=103,y=5)
        Button(page,font='Tahoma 9 bold',image=fan,text='Calculate Unit',width=126,height=48,relief=FLAT,command=lambda:calculate_unit(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=242,y=5)
        Button(page,font='Tahoma 9 bold',image=lightning,text='Calculate \nElectrical Power',width=126,height=48,relief=FLAT,command=lambda:cep(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=381,y=5)
        Button(page,font='Tahoma 9 bold',image=calculators,text='Calculator',width=126,height=48,relief=FLAT,command=lambda:calculator(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=520,y=5)
        Button(page,font='Tahoma 9 bold',image=setting,text='Setting',width=126,height=48,relief=FLAT,command=lambda:setting_page(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=659,y=5)
        
        Label(page,image=pikachu3).place(x=0,y=65)
        Label(page,text='History Record',font='Tahoma 18 bold',bg='#fcd123').place(x=340,y=80)
        Label(page,text='จำนวนที่ใช้ไป/ต่อเดือน',font='Tahoma 14 bold',bg='#faca22').place(x=90,y=130)
        Label(page,text='ค่า Ft',font='Tahoma 14 bold',bg='#f7c422').place(x=240,y=190)
        Label(page,text='ค่าบริการรายเดือน',font='Tahoma 14 bold',bg='#f4bd22').place(x=130,y=250)
        Label(page,text='ต้องชำระทั้งสิ้น',font='Tahoma 14 bold',bg='#f0b721').place(x=165,y=310)
        Label(page,text='เดือน',font='Tahoma 14 bold',bg='#edae21').place(x=245,y=370)
        Label(page,text='พ.ศ.',font='Tahoma 14 bold',bg='#e9a623').place(x=250,y=430)

        Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_unit,state='readonly').place(x=300,y=130)
        Entry(page,font='Tahoma 14 ',width=25,state='readonly',textvariable=spy_ft).place(x=300,y=190)
        Entry(page,font='Tahoma 14 ',width=25,state='readonly',textvariable=spy_svfee).place(x=300,y=250)
        Entry(page,font='Tahoma 14 ',width=25,state='readonly',textvariable=spy_paid).place(x=300,y=310)
        Combobox(page,values=mount,font='Tahoma 14 ',width=10,textvariable=spy_mount).place(x=300,y=370)
        Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_year,bg='#FFDAB9').place(x=300,y=430)

        Label(page,text='ยูนิต (u)',font='Tahoma 14 bold',bg='#faca22').place(x=560,y=130)
        Label(page,text='บาท/ยูนิต',font='Tahoma 14 bold',bg='#f7c422').place(x=560,y=190)
        Label(page,text='บาท',font='Tahoma 14 bold',bg='#f4bd22').place(x=560,y=250)
        Label(page,text='บาท',font='Tahoma 14 bold',bg='#f0b721').place(x=560,y=310)
        Label(page,text='ปี',font='Tahoma 14 bold',bg='#e9a623').place(x=560,y=430)

        Button(page,text='บันทึก',font='Tahoma 14 bold',width=9,height=2,command=lambda:update_history(parent,spy_unit.get(),spy_ft.get(),spy_svfee.get(),spy_paid.get(),spy_mount.get(),spy_year.get()),bg='#EEDD82',fg='black').place(x=370,y=500)
        Button(page,text='ย้อนกลับ',font='Tahoma 14 bold',width=9,height=2,command=lambda:ceb(parent),bg='#EEDD82',fg='black').place(x=600,y=500)
 
def call_bill(parent,uspy):
    # global spy_paid
    conn = ebill_connect_database()
    curr = conn.cursor()
    sql = 'select * from eprice where type = ?'
    curr.execute(sql, [unit])
    var_e = curr.fetchone()
    conn.close()

    ucal = float(uspy)
    if var_e[2] < 3 :
        if ucal <= 150 :
            if ucal <= 15  and ucal > 0 :
                step1 = ucal
                result = step1*2.3488               
            elif ucal <= 25 and ucal > 15 :
                step1 = ucal-15
                step2 = 15*2.3488
                step3 = step1*2.9882
                result = step2+step3
            elif ucal <= 35 and ucal > 25:
                step1 = ucal-25
                step2 = 15*2.3488
                step3 = 10*2.9882
                step4 = step1*3.2405
                result = step2+step3+step4
            elif ucal <= 100 and ucal > 35:
                step1 = ucal-35
                step2 = 15*2.3488
                step3 = 10*2.9882
                step4 = 10*3.2405
                step5 = step1*3.6237
                result = step2+step3+step4+step5
            else:
                step1 = ucal-100
                step2 = 15*2.3488
                step3 = 10*2.9882
                step4 = 10*3.2405
                step5 = 65*3.6237
                step6 = step1*3.7171
                result = step2+step3+step4+step5+step6
        elif ucal > 150:
            if ucal < 400 :
                step1 = ucal - 150
                step2 = 150*3.2484
                step3 = step1*4.2218
                result = step2+step3
            elif ucal >= 400:
                step1 = ucal - 400
                step2 = 150*3.2484
                step3 = 250*4.2218
                step4 = step1*4.4217
                result = step2+step3+step4

        print(result)
        paid = (var_e[1]*ucal+result+var_e[3])*(var_e[4]/100) + (var_e[1]*ucal)+result+var_e[3] 

    elif var_e[2] > 3 and var_e[2]>0 :
        paid = var_e[2]*ucal
           
    # print(result)
    # print(paid)
    spy_paid.set(paid)
    # print(spy_paid.get())
    # ceb(parent))
 
def calculate_unit(parent):
    clear_frame(parent)
    find_unit()
    # set_zerospy()
    # cal_unit()
    
    page = Frame(parent,width=800, height=600, bg='#DDA0DD').place(x=0,y=0)
    Label(page,bg='white',width=13,height=4).place(x=0,y=0)
    Label(page,bg='black',width=115,height=4).place(x=0,y=0)
   
    Button(page,font='Tahoma 9 ',image=pikachu2,height=50,relief=FLAT,width=87,bg='#BEBEBE',command=lambda:main_page(parent)).place(x=5,y=5)
    Button(page,font='Tahoma 9 bold',image=bill,text='Calculate \nElectricity Bill',width=126,height=48,relief=FLAT,command=lambda:ceb(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=103,y=5)
    Button(page,font='Tahoma 9 bold',image=fan,text='Calculate Unit',width=126,height=48,relief=FLAT,command=lambda:calculate_unit(parent),compound=LEFT,bg='#FFCC00',fg='#708090').place(x=242,y=5)
    Button(page,font='Tahoma 9 bold',image=lightning,text='Calculate \nElectrical Power',width=126,height=48,relief=FLAT,command=lambda:cep(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=381,y=5)
    Button(page,font='Tahoma 9 bold',image=calculators,text='Calculator',width=126,height=48,relief=FLAT,command=lambda:calculator(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=520,y=5)
    Button(page,font='Tahoma 9 bold',image=setting,text='Setting',width=126,height=48,relief=FLAT,command=lambda:setting_page(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=659,y=5)

    Label(page,image=pikachu3).place(x=0,y=65)

    Label(page,text='Calculate Unit',font='Tahoma 18 bold',bg='#fdd223').place(x=328,y=80)
    Button(page,text='Electrical Plus',font='Tahoma 18 bold',bg='#EEDD82',fg='black',width=29,command =lambda:eplus_page(parent)).place(x=48,y=130)
    Button(page,text='ล้างค่า',font='Tahoma 18 bold',bg='#EEDD82',fg='black',width=15,command=unit_delete_all).place(x=530,y=130)
    Label(page,text='รวม',font='Tahoma 18 bold',bg='#eaa724').place(x=50,y=450)
    Entry(page,font='Tahoma 18',width=25,textvariable=units,state='readonly').place(x=130,y=450)
    Label(page,text='ยูนิต,หน่วย/เดือน',font='Tahoma 18 bold',bg='#eaa724').place(x=480,y=450)

    tree = ttk.Treeview(page, columns=('electname'), show='headings')
    tree.place(x=50,y=200)
    tree.configure(columns=['electname'])
    style = ttk.Style()
    style.configure("Treeview.Heading", font=(None, 20))

    tree.heading('electname', text='ชื่อเครื่องใช้ไฟฟ้า')

    tree.column('electname', width=710)
    # tree.column("one", width=150)
    conn = ebill_connect_database()
    curr = conn.cursor()
    sql = 'SELECT * FROM electplus'
    curr.execute(sql)
    electname = curr.fetchall()
    conn.close()

    for i, v in enumerate(electname):
        # bind each column
        tree.insert('', END, values=(v[0], v[1], v[2], v[3]))

    tree.bind('<<TreeviewSelect>>', item_selected)
    # find_unit()

    return page


def find_unit():
    sql = 'SELECT * FROM  electplus'
    conn = ebill_connect_database()
    curr = conn.cursor()
    curr.execute(sql)
    e_varlue = curr.fetchall()
    conn.close
    # total = 0
    # total_p = sum(i[1]for i in e_varlue)
    # total_hr = sum(i[2]for i in e_varlue)
    # total_day = sum(i[3]for i in e_varlue)
    # result = ((total_p*total_hr)/1000)*total_day
    # print(result)
    # units.set(result)

    # print(e_varlue[1][1])
    cal_result = 0
    uresult = 0
    for i in range(len(e_varlue)):
        uresult = (e_varlue[i][1]/1000)*e_varlue[i][2]*e_varlue[i][3]
        cal_result += uresult
    print(cal_result)
    units.set(cal_result)
    # calculate_unit(root)
    # result = [tuple(a * b / 100 for a, b in zip(x, y)) for x, y in zip(e_varlue, list[1:2])]
    # for i in e_varlue :
    #     e_varlue = list(i)
    #     # result.append(i())
    # total_p = sum(i[1]for i in e_varlue)
    # total_hr = sum(i[2]for i in e_varlue)
    # total_d = 
    # print(e_varlue)

def item_selected(event: Event):
    tree = event.widget
    selected_list = tree.selection() 

    for selected_item in selected_list:
        item = tree.item(selected_item)
        record = item['values']
        print(record)
        
        delete_record(record)
        break

def delete_record(item):
    answer = messagebox.askyesno('Confirm?', f'Confirm to delete {item[0]} ?')
    if answer:

        sql= '''DELETE FROM electplus WHERE electname = ?'''

        conn = ebill_connect_database()
        curr = conn.cursor()
        curr.execute(sql,[item[0]])
        conn.commit()
        conn.close()
        row_effect = curr.rowcount


        calculate_unit(root)

        messagebox.showinfo('Deleting Process', f'{row_effect} items are delate' )

def unit_delete_all():
    answer = messagebox.askyesno('Confirm?', f'Do you want to delete all records?')
    if answer :

        sql= '''DELETE FROM electplus'''

        conn = ebill_connect_database()
        curr = conn.cursor()
        curr.execute(sql)
        conn.commit()
        row_effect = curr.rowcount
        conn.close()
        calculate_unit(root)
        messagebox.showinfo('Deleting Process','all items are delate' )

def item_selected1(event: Event):
    tree = event.widget
    selected_list = tree.selection() 

    for selected_item in selected_list:
        item = tree.item(selected_item)
        record = item['values']
        print(record)
        
        delete_record1(record)
        break

def delete_record1(item):
    answer = messagebox.askyesno('Confirm?', f'Confirm to delete {item[0]} ?')
    if answer:

        sql= '''DELETE FROM history WHERE (unit,ft,svfee,result,mount,year) =(?,?,?,?,?,?)'''

        conn = ebill_connect_database()
        curr = conn.cursor()
        curr.execute(sql,[item[0],item[1],item[2],item[3],item[4],item[5]])
        conn.commit()
        conn.close()
        row_effect = curr.rowcount


        history(root)

        messagebox.showinfo('Deleting Process', f'{row_effect} items are delate' )

def unit_delete_all1():
    answer = messagebox.askyesno('Confirm?', f'Do you want to delete all records?')
    if answer :

        sql= '''DELETE FROM history'''

        conn = ebill_connect_database()
        curr = conn.cursor()
        curr.execute(sql)
        conn.commit()
        row_effect = curr.rowcount
        conn.close()
        history(root)
        messagebox.showinfo('Deleting Process','all items are delate' )

def unit_delete_all2():
    answer = messagebox.askyesno('Confirm?', f'Do you want to delete all records?')
    if answer :
 
        sql= '''DELETE FROM history WHERE mount = ? and year = ?'''
 
        conn = ebill_connect_database()
        curr = conn.cursor()
        curr.execute(sql,[findm.get(),findy.get()])
        conn.commit()
        row_effect = curr.rowcount
        conn.close()
        history(root)
        messagebox.showinfo('Deleting Process','items are delate' )
        history(root)
 
def set_zerospy():
    spy_epow.set(0)
    spy_amount.set(0)
    spy_hour.set(0)
    spy_day.set(0)

def cal_unit():
    global units
    epo =float(spy_epow.get())
    amo = float(spy_amount.get())
    hr = float(spy_hour.get())
    d = float(spy_day.get())
    u = ((epo*amo)/1000)*hr*d
    
    print(u)
    units.set(u)
 
def cep(parent):
    clear_frame(parent)
    page = Frame(parent,width=800, height=600, bg='#F5DEB3').place(x=0,y=0)
    Label(page,bg='white',width=13,height=4).place(x=0,y=0)
    Label(page,bg='black',width=115,height=4).place(x=0,y=0)
   
    Button(page,font='Tahoma 9 ',image=pikachu2,height=50,relief=FLAT,width=87,bg='#BEBEBE',command=lambda:main_page(parent)).place(x=5,y=5)
    Button(page,font='Tahoma 9 bold',image=bill,text='Calculate \nElectricity Bill',width=126,height=48,relief=FLAT,command=lambda:ceb(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=103,y=5)
    Button(page,font='Tahoma 9 bold',image=fan,text='Calculate Unit',width=126,height=48,relief=FLAT,command=lambda:calculate_unit(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=242,y=5)
    Button(page,font='Tahoma 9 bold',image=lightning,text='Calculate \nElectrical Power',width=126,height=48,relief=FLAT,command=lambda:cep(parent),compound=LEFT,bg='#FFCC00',fg='#708090').place(x=381,y=5)
    Button(page,font='Tahoma 9 bold',image=calculators,text='Calculator',width=126,height=48,relief=FLAT,command=lambda:calculator(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=520,y=5)
    Button(page,font='Tahoma 9 bold',image=setting,text='Setting',width=126,height=48,relief=FLAT,command=lambda:setting_page(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=659,y=5)
    
    Label(page,image=pikachu3).place(x=0,y=65)

    Label(page,text='Calculate Electrical Power',font='Tahoma 18 bold',bg='#fdd223').place(x=250,y=80)
 
    Button(page,text='กำลังไฟฟ้า',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep1(parent)).place(x=100,y=130)
    Button(page,text='กระแสไฟฟ้า',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep2(parent)).place(x=250,y=130)
    Button(page,text='ความต่างศักดิ์',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep3(parent)).place(x=400,y=130)
    Button(page,text='ความต้านทาน',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep4(parent)).place(x=570,y=130)
 
   
    Label(page,text='กำลังไฟฟ้า',font='Tahoma 14 bold',bg='#f7c522').place(x=195,y=190)
    Label(page,text='กระแสไฟฟ้า',font='Tahoma 14 bold',bg='#f3bc21').place(x=185,y=250)
    Label(page,text='ความต่างศักดิ์',font='Tahoma 14 bold',bg='#f0b720').place(x=170,y=310)
    Label(page,text='ความต้านทาน',font='Tahoma 14 bold',bg='#eeaf22').place(x=170,y=370)
    # Label(page,text='ต้องชำระทั้งสิ้น',font='Tahoma 14 bold',bg='pink').place(x=165,y=430)
 
    Entry(page,font='Tahoma 14 ',width=25,state='readonly').place(x=300,y=190)
    Entry(page,font='Tahoma 14 ',width=25,state='readonly').place(x=300,y=250)
    Entry(page,font='Tahoma 14 ',width=25,state='readonly').place(x=300,y=310)
    Entry(page,font='Tahoma 14 ',width=25,state='readonly').place(x=300,y=370)
    # Entry(page,font='Tahoma 14 ',width=25).place(x=300,y=430)
 
   
    Label(page,text='บาท/ยูนิต',font='Tahoma 14 bold',bg='#f7c522').place(x=560,y=190)
    Label(page,text='บาท',font='Tahoma 14 bold',bg='#f3bc21').place(x=560,y=250)
    Label(page,text='บาท',font='Tahoma 14 bold',bg='#f0b720').place(x=560,y=310)
    Label(page,text='ร้อยละ',font='Tahoma 14 bold',bg='#eeaf22').place(x=560,y=370)
    # Label(page,text='บาท',font='Tahoma 14 bold',bg='pink').place(x=560,y=430)
 
    Button(page,text='คำนวณ',font='Tahoma 14 bold',width=21,height=2,bg='#EEDD82',fg='black').place(x=300,y=500)
    Button(page,text='ล้างค่า',font='Tahoma 14 bold',width=15,height=2,bg='#EEDD82',fg='black').place(x=580,y=500)
 
    return page
 
def cep1(parent):
    clear_frame(parent)
    spy_setzero()
 
    page = Frame(parent,width=800, height=600, bg='#F5DEB3').place(x=0,y=0)
    Label(page,bg='white',width=13,height=4).place(x=0,y=0)
    Label(page,bg='black',width=115,height=4).place(x=0,y=0)
   
    Button(page,font='Tahoma 9 ',image=pikachu2,height=50,relief=FLAT,width=87,bg='#BEBEBE',command=lambda:main_page(parent)).place(x=5,y=5)
    Button(page,font='Tahoma 9 bold',image=bill,text='Calculate \nElectricity Bill',width=126,height=48,relief=FLAT,command=lambda:ceb(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=103,y=5)
    Button(page,font='Tahoma 9 bold',image=fan,text='Calculate Unit',width=126,height=48,relief=FLAT,command=lambda:calculate_unit(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=242,y=5)
    Button(page,font='Tahoma 9 bold',image=lightning,text='Calculate \nElectrical Power',width=126,height=48,relief=FLAT,command=lambda:cep(parent),compound=LEFT,bg='#FFCC00',fg='#708090').place(x=381,y=5)
    Button(page,font='Tahoma 9 bold',image=calculators,text='Calculator',width=126,height=48,relief=FLAT,command=lambda:calculator(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=520,y=5)
    Button(page,font='Tahoma 9 bold',image=setting,text='Setting',width=126,height=48,relief=FLAT,command=lambda:setting_page(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=659,y=5)
    
    Label(page,image=pikachu3).place(x=0,y=65)

    Label(page,text='Calculate Electrical Power',font='Tahoma 18 bold',bg='#fdd223').place(x=250,y=80)
    Button(page,text='กำลังไฟฟ้า',font='Tahoma 14 bold',bg='#CC6600',command=lambda:cep1(parent)).place(x=100,y=130)
    Button(page,text='กระแสไฟฟ้า',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep2(parent)).place(x=250,y=130)
    Button(page,text='ความต่างศักดิ์',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep3(parent)).place(x=400,y=130)
    Button(page,text='ความต้านทาน',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep4(parent)).place(x=570,y=130)
 
   
    Label(page,text='กำลังไฟฟ้า',font='Tahoma 14 bold',bg='#f7c522').place(x=195,y=190)
    Label(page,text='กระแสไฟฟ้า',font='Tahoma 14 bold',bg='#f3bc21').place(x=185,y=250)
    Label(page,text='ความต่างศักดิ์',font='Tahoma 14 bold',bg='#f0b720').place(x=170,y=310)
    Label(page,text='ความต้านทาน',font='Tahoma 14 bold',bg='#eeaf22').place(x=170,y=370)
 
    Entry(page,font='Tahoma 14 ',width=25,state='readonly',textvariable=spy_p,validate='key',vcmd=vcmd).place(x=300,y=190)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_i,bg='#FFDAB9',validate='key',vcmd=vcmd).place(x=300,y=250)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_v,bg='#FFDAB9',validate='key',vcmd=vcmd).place(x=300,y=310)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_r,bg='#FFDAB9',validate='key',vcmd=vcmd).place(x=300,y=370)
 
    Label(page,text='บาท/ยูนิต',font='Tahoma 14 bold',bg='#f7c522').place(x=560,y=190)
    Label(page,text='บาท',font='Tahoma 14 bold',bg='#f3bc21').place(x=560,y=250)
    Label(page,text='บาท',font='Tahoma 14 bold',bg='#f0b720').place(x=560,y=310)
    Label(page,text='ร้อยละ',font='Tahoma 14 bold',bg='#eeaf22').place(x=560,y=370)
 
    Button(page,text='คำนวณ',font='Tahoma 14 bold',width=21,height=2,command=cal_power,bg='#EEDD82',fg='black').place(x=300,y=500)
    Button(page,text='ล้างค่า',font='Tahoma 14 bold',width=15,height=2,command=spy_setzero,bg='#EEDD82',fg='black').place(x=580,y=500)
 
   
def spy_setzero():
    spy_p.set(0)
    spy_v.set(0)
    spy_i.set(0)
    spy_r.set(0)
 
def cal_power():
    i_var = float(spy_i.get())
    v_var = float(spy_v.get())
    resoult = i_var*v_var
    spy_p.set(resoult)
   
 
def cep2(parent):
    clear_frame(parent)
    spy_setzero()
 
    page = Frame(parent,width=800, height=600, bg='#F5DEB3').place(x=0,y=0)
    Label(page,bg='white',width=13,height=4).place(x=0,y=0)
    Label(page,bg='black',width=115,height=4).place(x=0,y=0)
   
    Button(page,font='Tahoma 9 ',image=pikachu2,height=50,relief=FLAT,width=87,bg='#BEBEBE',command=lambda:main_page(parent)).place(x=5,y=5)
    Button(page,font='Tahoma 9 bold',image=bill,text='Calculate \nElectricity Bill',width=126,height=48,relief=FLAT,command=lambda:ceb(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=103,y=5)
    Button(page,font='Tahoma 9 bold',image=fan,text='Calculate Unit',width=126,height=48,relief=FLAT,command=lambda:calculate_unit(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=242,y=5)
    Button(page,font='Tahoma 9 bold',image=lightning,text='Calculate \nElectrical Power',width=126,height=48,relief=FLAT,command=lambda:cep(parent),compound=LEFT,bg='#FFCC00',fg='#708090').place(x=381,y=5)
    Button(page,font='Tahoma 9 bold',image=calculators,text='Calculator',width=126,height=48,relief=FLAT,command=lambda:calculator(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=520,y=5)
    Button(page,font='Tahoma 9 bold',image=setting,text='Setting',width=126,height=48,relief=FLAT,command=lambda:setting_page(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=659,y=5)
    
    Label(page,image=pikachu3).place(x=0,y=65)
    Label(page,text='Calculate Electrical Power',font='Tahoma 18 bold',bg='#fdd223').place(x=250,y=80)
    Button(page,text='กำลังไฟฟ้า',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep1(parent)).place(x=100,y=130)
    Button(page,text='กระแสไฟฟ้า',font='Tahoma 14 bold',bg='#CC6600',command=lambda:cep2(parent)).place(x=250,y=130)
    Button(page,text='ความต่างศักดิ์',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep3(parent)).place(x=400,y=130)
    Button(page,text='ความต้านทาน',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep4(parent)).place(x=570,y=130)
 
   
    Label(page,text='กำลังไฟฟ้า',font='Tahoma 14 bold',bg='#f7c522').place(x=195,y=190)
    Label(page,text='กระแสไฟฟ้า',font='Tahoma 14 bold',bg='#f3bc21').place(x=185,y=250)
    Label(page,text='ความต่างศักดิ์',font='Tahoma 14 bold',bg='#f0b720').place(x=170,y=310)
    Label(page,text='ความต้านทาน',font='Tahoma 14 bold',bg='#eeaf22').place(x=170,y=370)
 
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_p,bg='#FFDAB9',validate='key',vcmd=vcmd).place(x=300,y=190)
    Entry(page,font='Tahoma 14 ',width=25,state='readonly',textvariable=spy_i,validate='key',vcmd=vcmd).place(x=300,y=250)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_v,bg='#FFDAB9',validate='key',vcmd=vcmd).place(x=300,y=310)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_r,bg='#FFDAB9',validate='key',vcmd=vcmd).place(x=300,y=370)
 
   
    Label(page,text='บาท/ยูนิต',font='Tahoma 14 bold',bg='#f7c522').place(x=560,y=190)
    Label(page,text='บาท',font='Tahoma 14 bold',bg='#f3bc21').place(x=560,y=250)
    Label(page,text='บาท',font='Tahoma 14 bold',bg='#f0b720').place(x=560,y=310)
    Label(page,text='ร้อยละ',font='Tahoma 14 bold',bg='#eeaf22').place(x=560,y=370)
 
    Button(page,text='คำนวณ',font='Tahoma 14 bold',width=21,height=2,command=cal_i,bg='#EEDD82',fg='black').place(x=300,y=500)
    Button(page,text='ล้างค่า',font='Tahoma 14 bold',width=15,height=2,command=spy_setzero,bg='#EEDD82',fg='black').place(x=580,y=500)
 
def cal_i():
    if spy_p.get == '0':
        v_var = float(spy_v.get())
        r_var = float(spy_r.get())
        resoult = v_var/r_var
        spy_i.set(resoult)
    elif spy_r=='0':
        p_var = float(spy_p.get())
        v_var = float(spy_v.get())
        resoult = p_var/v_var
        spy_i.set(resoult)
    else:
        p_var = float(spy_p.get())
        v_var = float(spy_v.get())
        resoult = p_var/v_var
        spy_i.set(resoult)
 
def cep3(parent):
    clear_frame(parent)
    spy_setzero()
    page = Frame(parent,width=800, height=600, bg='#F5DEB3').place(x=0,y=0)
    Label(page,bg='white',width=13,height=4).place(x=0,y=0)
    Label(page,bg='black',width=115,height=4).place(x=0,y=0)
   
    Button(page,font='Tahoma 9 ',image=pikachu2,height=50,relief=FLAT,width=87,bg='#BEBEBE',command=lambda:main_page(parent)).place(x=5,y=5)
    Button(page,font='Tahoma 9 bold',image=bill,text='Calculate \nElectricity Bill',width=126,height=48,relief=FLAT,command=lambda:ceb(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=103,y=5)
    Button(page,font='Tahoma 9 bold',image=fan,text='Calculate Unit',width=126,height=48,relief=FLAT,command=lambda:calculate_unit(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=242,y=5)
    Button(page,font='Tahoma 9 bold',image=lightning,text='Calculate \nElectrical Power',width=126,height=48,relief=FLAT,command=lambda:cep(parent),compound=LEFT,bg='#FFCC00',fg='#708090').place(x=381,y=5)
    Button(page,font='Tahoma 9 bold',image=calculators,text='Calculator',width=126,height=48,relief=FLAT,command=lambda:calculator(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=520,y=5)
    Button(page,font='Tahoma 9 bold',image=setting,text='Setting',width=126,height=48,relief=FLAT,command=lambda:setting_page(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=659,y=5)
    
    Label(page,image=pikachu3).place(x=0,y=65)
    Label(page,text='Calculate Electrical Power',font='Tahoma 18 bold',bg='#fdd223').place(x=250,y=80)
    Button(page,text='กำลังไฟฟ้า',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep1(parent)).place(x=100,y=130)
    Button(page,text='กระแสไฟฟ้า',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep2(parent)).place(x=250,y=130)
    Button(page,text='ความต่างศักดิ์',font='Tahoma 14 bold',bg='#CC6600',command=lambda:cep3(parent)).place(x=400,y=130)
    Button(page,text='ความต้านทาน',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep4(parent)).place(x=570,y=130)
 
   
    Label(page,text='กำลังไฟฟ้า',font='Tahoma 14 bold',bg='#f7c522').place(x=195,y=190)
    Label(page,text='กระแสไฟฟ้า',font='Tahoma 14 bold',bg='#f3bc21').place(x=185,y=250)
    Label(page,text='ความต่างศักดิ์',font='Tahoma 14 bold',bg='#f0b720').place(x=170,y=310)
    Label(page,text='ความต้านทาน',font='Tahoma 14 bold',bg='#eeaf22').place(x=170,y=370)
 
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_p,bg='#FFDAB9',validate='key',vcmd=vcmd).place(x=300,y=190)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_i,bg='#FFDAB9',validate='key',vcmd=vcmd).place(x=300,y=250)
    Entry(page,font='Tahoma 14 ',width=25,state='readonly',textvariable=spy_v,validate='key',vcmd=vcmd).place(x=300,y=310)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_r,bg='#FFDAB9',validate='key',vcmd=vcmd).place(x=300,y=370)
 
   
    Label(page,text='บาท/ยูนิต',font='Tahoma 14 bold',bg='#f7c522').place(x=560,y=190)
    Label(page,text='บาท',font='Tahoma 14 bold',bg='#f3bc21').place(x=560,y=250)
    Label(page,text='บาท',font='Tahoma 14 bold',bg='#f0b720').place(x=560,y=310)
    Label(page,text='ร้อยละ',font='Tahoma 14 bold',bg='#eeaf22').place(x=560,y=370)
 
    Button(page,text='คำนวณ',font='Tahoma 14 bold',width=21,height=2,command=cal_v,bg='#EEDD82',fg='black').place(x=300,y=500)
    Button(page,text='ล้างค่า',font='Tahoma 14 bold',width=15,height=2,command=spy_setzero,bg='#EEDD82',fg='black').place(x=580,y=500)
 
def cal_v():
    if spy_p.get == '0':
        i_var = float(spy_i.get())
        r_var = float(spy_r.get())
        resoult = i_var*r_var
        spy_v.set(resoult)
    elif spy_r =='0':
        p_var = float(spy_p.get())
        i_var = float(spy_i.get())
        resoult = p_var/i_var
        spy_v.set(resoult)
    else:
        p_var = float(spy_p.get())
        i_var = float(spy_i.get())
        resoult = p_var/i_var
        spy_v.set(resoult)
 
def cep4(parent):
    clear_frame(parent)
    page = Frame(parent,width=800, height=600, bg='#F5DEB3').place(x=0,y=0)
    Label(page,bg='white',width=13,height=4).place(x=0,y=0)
    Label(page,bg='black',width=115,height=4).place(x=0,y=0)
   
    Button(page,font='Tahoma 9 ',image=pikachu2,height=50,relief=FLAT,width=87,bg='#BEBEBE',command=lambda:main_page(parent)).place(x=5,y=5)
    Button(page,font='Tahoma 9 bold',image=bill,text='Calculate \nElectricity Bill',width=126,height=48,relief=FLAT,command=lambda:ceb(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=103,y=5)
    Button(page,font='Tahoma 9 bold',image=fan,text='Calculate Unit',width=126,height=48,relief=FLAT,command=lambda:calculate_unit(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=242,y=5)
    Button(page,font='Tahoma 9 bold',image=lightning,text='Calculate \nElectrical Power',width=126,height=48,relief=FLAT,command=lambda:cep(parent),compound=LEFT,bg='#FFCC00',fg='#708090').place(x=381,y=5)
    Button(page,font='Tahoma 9 bold',image=calculators,text='Calculator',width=126,height=48,relief=FLAT,command=lambda:calculator(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=520,y=5)
    Button(page,font='Tahoma 9 bold',image=setting,text='Setting',width=126,height=48,relief=FLAT,command=lambda:setting_page(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=659,y=5)
    
    Label(page,image=pikachu3).place(x=0,y=65)
    Label(page,text='Calculate Electrical Power',font='Tahoma 18 bold',bg='#fdd223').place(x=250,y=80)
    Button(page,text='กำลังไฟฟ้า',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep1(parent)).place(x=100,y=130)
    Button(page,text='กระแสไฟฟ้า',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep2(parent)).place(x=250,y=130)
    Button(page,text='ความต่างศักดิ์',font='Tahoma 14 bold',bg='#FF8C00',command=lambda:cep3(parent)).place(x=400,y=130)
    Button(page,text='ความต้านทาน',font='Tahoma 14 bold',bg='#CC6600',command=lambda:cep4(parent)).place(x=570,y=130)
 
   
    Label(page,text='กำลังไฟฟ้า',font='Tahoma 14 bold',bg='#f7c522').place(x=195,y=190)
    Label(page,text='กระแสไฟฟ้า',font='Tahoma 14 bold',bg='#f3bc21').place(x=185,y=250)
    Label(page,text='ความต่างศักดิ์',font='Tahoma 14 bold',bg='#f0b720').place(x=170,y=310)
    Label(page,text='ความต้านทาน',font='Tahoma 14 bold',bg='#eeaf22').place(x=170,y=370)
 
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_p,bg='#FFDAB9',validate='key',vcmd=vcmd).place(x=300,y=190)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_i,bg='#FFDAB9',validate='key',vcmd=vcmd).place(x=300,y=250)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_v,bg='#FFDAB9',validate='key',vcmd=vcmd).place(x=300,y=310)
    Entry(page,font='Tahoma 14 ',width=25,state='readonly',textvariable=spy_r,validate='key',vcmd=vcmd).place(x=300,y=370)
 
   
    Label(page,text='บาท/ยูนิต',font='Tahoma 14 bold',bg='#f7c522').place(x=560,y=190)
    Label(page,text='บาท',font='Tahoma 14 bold',bg='#f3bc21').place(x=560,y=250)
    Label(page,text='บาท',font='Tahoma 14 bold',bg='#f0b720').place(x=560,y=310)
    Label(page,text='ร้อยละ',font='Tahoma 14 bold',bg='#eeaf22').place(x=560,y=370)

    Button(page,text='คำนวณ',font='Tahoma 14 bold',width=21,height=2,command=cal_r,bg='#EEDD82',fg='black').place(x=300,y=500)
    Button(page,text='ล้างค่า',font='Tahoma 14 bold',width=15,height=2,command=spy_setzero,bg='#EEDD82',fg='black').place(x=580,y=500)
 
def cal_r():
    i_var = float(spy_i.get())
    v_var = float(spy_v.get())
    resoult = v_var/i_var
    spy_r.set(resoult)
 
def eplus_page(parent):
    clear_frame(parent)
    set_zerospy()
    page = Frame(parent,width=800, height=600, bg='#FFDEAD').place(x=0,y=0)
    Label(page,bg='white',width=13,height=4).place(x=0,y=0)
    Label(page,bg='black',width=115,height=4).place(x=0,y=0)
   
    Button(page,font='Tahoma 9 ',image=pikachu2,height=50,relief=FLAT,width=87,bg='#BEBEBE',command=lambda:main_page(parent)).place(x=5,y=5)
    Button(page,font='Tahoma 9 bold',image=bill,text='Calculate \nElectricity Bill',width=126,height=48,relief=FLAT,command=lambda:ceb(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=103,y=5)
    Button(page,font='Tahoma 9 bold',image=fan,text='Calculate Unit',width=126,height=48,relief=FLAT,command=lambda:calculate_unit(parent),compound=LEFT,bg='#FFCC00',fg='#708090').place(x=242,y=5)
    Button(page,font='Tahoma 9 bold',image=lightning,text='Calculate \nElectrical Power',width=126,height=48,relief=FLAT,command=lambda:cep(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=381,y=5)
    Button(page,font='Tahoma 9 bold',image=calculators,text='Calculator',width=126,height=48,relief=FLAT,command=lambda:calculator(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=520,y=5)
    Button(page,font='Tahoma 9 bold',image=setting,text='Setting',width=126,height=48,relief=FLAT,command=lambda:setting_page(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=659,y=5)
    
    Label(page,image=pikachu3).place(x=0,y=65)
    Label(page,text='Add Electric Equipment',font='Tahoma 18 bold',bg='#fdd223').place(x=280,y=80)
    Label(page,text='ชื่อเครื่องใช้ไฟฟ้า',font='Tahoma 14 bold',bg='#fbcb23').place(x=135,y=140)
    Label(page,text='ใช้กำลังไฟฟ้า',font='Tahoma 14 bold',bg='#f7c321').place(x=165,y=200)
    Label(page,text='เวลาที่ใช้เครื่องใช้ไฟฟ้า',font='Tahoma 14 bold',bg='#f2bb22').place(x=320,y=260)
    Label(page,text='ประมาณ',font='Tahoma 14 bold',bg='#efb621').place(x=210,y=320)
    Label(page,text='เป็นเวลา',font='Tahoma 14 bold',bg='#ecad22').place(x=210,y=380)
    # Label(page,text='จำนวน',font='Tahoma 14 bold',bg='#FFDEAD').place(x=222,y=440)
 
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_ename).place(x=300,y=140)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_epow,validate='key',vcmd=vcmd).place(x=300,y=200)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_hour,validate='key',vcmd=vcmd).place(x=300,y=320)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_day,validate='key',vcmd=vcmd).place(x=300,y=380)
    # Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_amount).place(x=300,y=440)
 
   

    Label(page,text='วัตต์ (w)',font='Tahoma 14 bold',bg='#f7c321').place(x=560,y=200)
    Label(page,text='ชั่วโมง/วัน',font='Tahoma 14 bold',bg='#efb621').place(x=560,y=320)
    Label(page,text='วัน',font='Tahoma 14 bold',bg='#ecad22').place(x=560,y=380)
    # Label(page,text='เครื่อง',font='Tahoma 14 bold',bg='#FFDEAD').place(x=560,y=440)
 
    Button(page,text='เพิ่ม',font='Tahoma 14 bold',width=28,height=2,command=lambda:unit_connect_database(parent),bg='#EEDD82',fg='black').place(x=240,y=500)
    Button(page,text='ย้อนกลับ',font='Tahoma 14 bold',width=9,height=2,command=lambda:calculate_unit(parent),bg='#EEDD82',fg='black').place(x=600,y=500)
    
 
def unit_connect_database(parent):
    if spy_ename.get() =="":
        messagebox.showwarning("Admin","กรุณากรอกชื่อก่อน.")
    elif spy_epow.get() =="":
        messagebox.showwarning("Admin","กรุณากรอกกำลังไฟก่อน.")
    elif spy_hour.get() =="":
        messagebox.showwarning("Admin","กรุณากรอกเวลาประมาณก่อน.")
    elif spy_day.get() =="":
        messagebox.showwarning("Admin","กรุณากรอกเป็นเวลาก่อน.")
    # elif spy_amount.get() =="":
    #     messagebox.showwarning("Admin","กรุณากรอกจำนวนก่อน")
    
    else :
        path = 'database/pikachu.db'
        conn = sqlite3.connect(path)
        sql = '''INSERT INTO electplus (electname ,epower,hour,day)
                VALUES(?,?,?,?)
                '''
        curr = conn.cursor()
        param = [spy_ename.get(),spy_epow.get(),spy_hour.get() ,spy_day.get()]
        curr.execute(sql,param)
        conn.commit()
        messagebox.showinfo("Admin :","Successfully")
        spy_ename.set('')
        spy_epow.set('')
        spy_hour.set('')
        spy_day.set('')
        # spy_amount.set('')
        calculate_unit(parent)
    
    return conn
 
def ebill_connect_database():
    path = 'database/pikachu.db'
    conn = sqlite3.connect(path)
    # sql = 'create table if not exists visitors (cid TEXT PRIMARY KEY, first_name TEXT NOT NULL, last_name TEXT NOT NULL, email TEXT NOT NULL, phone TEXT NOT NULL, check_in_date TEXT NOT NULL)'
    # curr = conn.cursor()
    # curr.execute()
    conn.commit()
    return conn
 
def set_uspy():
    conn = ebill_connect_database()
    curr = conn.cursor()
    sql = 'select * from eprice'
    curr.execute(sql)
    unit_set = curr.fetchone()
    conn.close()
       
    spy_ft.set(unit_set[1])
    spy_epr.set(unit_set[2])
    spy_svfee.set(unit_set[3])
    spy_vat.set(unit_set[4])
    # print(unit_set[2])
 
 
def setting_page(parent):
    clear_frame(parent)
    set_uspy()
    page = Frame(parent,width=800, height=600, bg='#ADFF2F').place(x=0,y=0)
    Label(page,bg='white',width=13,height=4).place(x=0,y=0)
    Label(page,bg='black',width=115,height=4).place(x=0,y=0)
 
    Button(page,font='Tahoma 9 ',image=pikachu2,height=50,relief=FLAT,width=87,bg='#BEBEBE',command=lambda:main_page(parent)).place(x=5,y=5)
    Button(page,font='Tahoma 9 bold',image=bill,text='Calculate \nElectricity Bill',width=126,height=48,relief=FLAT,command=lambda:ceb(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=103,y=5)
    Button(page,font='Tahoma 9 bold',image=fan,text='Calculate Unit',width=126,height=48,relief=FLAT,command=lambda:calculate_unit(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=242,y=5)
    Button(page,font='Tahoma 9 bold',image=lightning,text='Calculate \nElectrical Power',width=126,height=48,relief=FLAT,command=lambda:cep(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=381,y=5)
    Button(page,font='Tahoma 9 bold',image=calculators,text='Calculator',width=126,height=48,relief=FLAT,command=lambda:calculator(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=520,y=5)
    Button(page,font='Tahoma 9 bold',image=setting,text='Setting',width=126,height=48,relief=FLAT,command=lambda:setting_page(parent),compound=LEFT,bg='#FFCC00',fg='#708090').place(x=659,y=5)
    Label(page,image=pikachu3).place(x=0,y=65)
    Label(page,text='Setting',font='Tahoma 18 bold',bg='#fdd223').place(x=380,y=80)
 
    Label(page,text='ค่า Ft',font='Tahoma 14 bold',bg='#f9c921').place(x=240,y=150)
    Label(page,text='ค่าไฟฟ้า(สำหรับหอพัก)',font='Tahoma 14 bold',bg='#f5c120').place(x=90,y=210)
    Label(page,text='***หากไม่ใช่ = 0',font='Tahoma 14 bold',bg='#f5c120').place(x=580,y=210)
    Label(page,text='ค่าบริการรายเดือน',font='Tahoma 14 bold',bg='#f2bb22').place(x=130,y=270)
    Label(page,text='ภาษีมูลค่าเพิ่ม',font='Tahoma 14 bold',bg='#eeb424').place(x=170,y=330)
 
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_ft,validate='key',vcmd=vcmd).place(x=300,y=150)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_epr,validate='key',vcmd=vcmd).place(x=300,y=210)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_svfee,validate='key',vcmd=vcmd).place(x=300,y=270)
    Entry(page,font='Tahoma 14 ',width=25,textvariable=spy_vat,validate='key',vcmd=vcmd).place(x=300,y=330)
 
    Button(page,text='ยืนยัน',font='Tahoma 14 bold',width=20,height=2,command=lambda:update_setting(parent,spy_ft.get(),spy_epr.get(),spy_svfee.get(),spy_vat.get()),bg='#EEDD82',fg='black').place(x=300,y=380)
 
def update_history(parent,spy_unit,spy_ft,spy_svfee,spy_paid,spy_mount,spy_year):
    if spy_year =="":
        messagebox.showwarning("Admin","กรุณากรอกปีก่อน.")
    else :
        conn = ebill_connect_database()
        curr = conn.cursor()
        sql = 'INSERT INTO history (unit,ft,svfee,result,mount,year) VALUES(?,?,?,?,?,?)'
        curr.execute(sql, [spy_unit,spy_ft,spy_svfee,spy_paid,spy_mount,spy_year])
        conn.commit()
        conn.close()
        messagebox.showinfo("Admin :","Successfully")
        history(parent)

def update_setting(parent,spy_ft,spy_epr,spy_svfee,spy_vat):
    conn = ebill_connect_database()
    curr = conn.cursor()
    sql = 'update eprice set ft = ?,eprice = ?,svfee = ?,vat= ? where type = ?'
    curr.execute(sql, [spy_ft, spy_epr,spy_svfee,spy_vat,unit])
    conn.commit()
    conn.close()
    messagebox.showinfo("Admin :","Successfully")
    ceb(parent)
 
def calculator(parent):
    clear_frame(parent)
    page = Frame(parent,width=800, height=600, bg='#CCFF99').place(x=0,y=0)
    Label(page,bg='white',width=13,height=4).place(x=0,y=0)
    Label(page,bg='black',width=115,height=4).place(x=0,y=0)
 
    Button(page,font='Tahoma 9 ',image=pikachu2,height=50,relief=FLAT,width=87,bg='#BEBEBE',command=lambda:main_page(parent)).place(x=5,y=5)
    Button(page,font='Tahoma 9 bold',image=bill,text='Calculate \nElectricity Bill',width=126,height=48,relief=FLAT,command=lambda:ceb(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=103,y=5)
    Button(page,font='Tahoma 9 bold',image=fan,text='Calculate Unit',width=126,height=48,relief=FLAT,command=lambda:calculate_unit(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=242,y=5)
    Button(page,font='Tahoma 9 bold',image=lightning,text='Calculate \nElectrical Power',width=126,height=48,relief=FLAT,command=lambda:cep(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=381,y=5)
    Button(page,font='Tahoma 9 bold',image=calculators,text='Calculator',width=126,height=48,relief=FLAT,command=lambda:calculator(parent),compound=LEFT,bg='#FFCC00',fg='#708090').place(x=520,y=5)
    Button(page,font='Tahoma 9 bold',image=setting,text='Setting',width=126,height=48,relief=FLAT,command=lambda:setting_page(parent),compound=LEFT,bg='#FFFF00',fg='#0000FF').place(x=659,y=5)
    Label(page,image=pikachu3).place(x=0,y=65)
    Label(page,textvariable=equa,font=("Tahoma", "62"),bg='#F5F5DC',width=10,fg='black').place(x=25,y=155,anchor=CENTER,rely=0,relx=0.5)
 
    btnlist = ['AC','Clear','%','÷','7','8','9','x','4','5','6','-','1','2','3','+','0','.','=']
    i_row = 0
    i_column = 0
    span = 1
    for i in range(len(btnlist)):
        btn = Button(parent,text=btnlist[i] ,font=("Tahoma", "19", "bold"),bg='white',width=8,borderwidth=1,command=lambda x=i: press(btnlist[x]))
        if i < 2 or btnlist[i] == '=':
            if i == 0:
                btn.configure(command=delete_all)
            elif i == 1:
                btn.configure(command=delete_one)
            else:
                btn.configure(command=lambda: equal())
        if i % 4 == 0:
            i_row += 1
            i_column = 0
            if i_row == 5 and i_column == 0:
                span = 1
                btn.configure(width=8,padx=3)
        btn.grid(row=[i_row],column=[i_column],columnspan=[span],padx=32,pady=10,sticky='s')
        i_column += 1
 
express = ""
equa = StringVar()
 
def press(num):
    global express
    express = express + str(num)
    equa.set(express)
 
def equal():
    global express
    try:
        fixexpress = express.replace('x', '*' ).replace('÷', '/').replace('%' ,'/100')
        result = eval(fixexpress)
        equa.set(result)
        express = str(result)
    except Exception as e:
        equa.set("Error")
        express = ""
 
def delete_all():
    global express
    express = ''
    equa.set(express)
 
def delete_one():
    global express
    result = express[:-1]
    equa.set(result)
    express = result
 
 
 
def clear_frame(frame):
    for widgets in frame.winfo_children():
        widgets.destroy()
 
def MoneyValidation(S):
    if S.isdigit():
        return True
    root.bell()
    return False


img = PhotoImage(file='image/electric.png').subsample(8)
img2 = PhotoImage(file='image/electric.png').subsample(1)
img1 = PhotoImage(file='image/welcome.png').subsample(1)
setting = PhotoImage(file='image/setting.png').subsample(14)
fan = PhotoImage(file='image/fan.png').subsample(14)
bill = PhotoImage(file='image/bill.png').subsample(14)
calculators = PhotoImage(file='image/calculator.png').subsample(14)
lightning = PhotoImage(file='image/lightning.png').subsample(14)
pikachu = PhotoImage(file='image/pika.png').subsample(2)
pikachu2 = PhotoImage(file='image/pika2.png').subsample(6)
pikachu3 = PhotoImage(file='image/pika3.png').subsample(2)
pikachu4 = PhotoImage(file='image/pika4.png').subsample(5)
serch = PhotoImage(file='image/serch.png').subsample(23)

main = main_page(root)
# main = create_frame(root)
spy_mount = StringVar()
spy_year = StringVar()
units = StringVar()
spy_p,spy_v,spy_i,spy_r = StringVar(),StringVar(),StringVar(),StringVar()
spy_ft,spy_epr,spy_svfee,spy_vat,spy_unit= Variable(),Variable(),Variable(),Variable(),StringVar()
spy_paid = StringVar()
spy_ename,spy_epow,spy_hour,spy_day,spy_amount = StringVar(),StringVar(),StringVar(),StringVar(),StringVar()
findm,findy = StringVar(),StringVar()
find_m,find_y = StringVar(),StringVar()
unit = 'unit'
vcmd = (root.register(MoneyValidation), '%S')
root.mainloop()