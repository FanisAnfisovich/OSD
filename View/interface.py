# ------- Разработка клиентской части программы ----------

from tkinter import*
from View.child_window_mat import*
from PIL import Image, ImageTk
from View.child_window_reference import*
from View.child_window_original_outline import*
from View.child_window_settings import*
from View.test_2 import*

# import os
# import sys

app = App()  # Задаем коренное окно
app.title('ZN УСПД')

app.iconbitmap(r"..\View\img\test_1.ico")

app.geometry('830x1350')
app.resizable(False, False)

canvas = tkinter.Canvas(app, width=3000, height=3000, highlightthickness=0)
canvas.pack(fill="both", expand=True)
image_path = r"..\View\img\1.png"
bg_image = Image.open(image_path)
bg_image_tk = ImageTk.PhotoImage(bg_image)
canvas.create_image(0, 0, image=bg_image_tk, anchor="nw", tags="background")

frame = Frm(app, 50, 35)
frame.get_frm()

row_1 = 0  # Для регулирования 0-й отметки по Y-ку
colomn_1 = 80 # Для регулирования расстояния между колоннами
colomn_2 = 500
colomn_3 = 600
colomn_2_5 = (colomn_3 + colomn_2) / 2

# region

# ---------Добавь марку масла---------------------------
lbl_3 = Lbl(app, 'Наружный радиус подушки, мм', colomn_1,  row_1 + 100)
lbl_3.get_lbl()

lbl_4 = Lbl(app, 'Внутренний радиус подушки, мм', colomn_1,  row_1 + 140)
lbl_4.get_lbl()

lbl_5 = Lbl(app, 'Угол охвата подушки, градус', colomn_1,  row_1 + 180)
lbl_5.get_lbl()

lbl_6 = Lbl(app, 'Степень нереверсивности подушки', colomn_1, row_1 + 220)
lbl_6.get_lbl()

lbl_7 = Lbl(app, 'Число подушек на одной стороне', colomn_1,  row_1 + 260)
lbl_7.get_lbl()

lbl_8 = Lbl(app, 'Суммарный осевой', colomn_1,  row_1 + 300)
lbl_8.get_lbl()

lbl_9 = Lbl(app, 'Зазор в подшипнике, мм', colomn_1,  row_1 + 320)
lbl_9.get_lbl()

lbl_10 = Lbl(app, 'Наружный радиус упорного гребня, мм', colomn_1,  row_1 + 360)
lbl_10.get_lbl()

lbl_11 = Lbl(app, 'Толщина упорного гребня', colomn_1,  row_1 + 400)
lbl_11.get_lbl()

lbl_12 = Lbl(app, 'Внутренний радиус корпуса', colomn_1,  row_1 + 440)
lbl_12.get_lbl()

lbl_13 = Lbl(app, 'подшипника над упорным гребнем, мм', colomn_1,  row_1 + 460)
lbl_13.get_lbl()

lbl_17 = Lbl(app, 'Внутренний радиус подпятника', colomn_1,  row_1 + 500)
lbl_17.get_lbl()

lbl_18 = Lbl(app, 'над шейкой вала, мм', colomn_1,  row_1 + 520)
lbl_18.get_lbl()

lbl_14 = Lbl(app, 'Рабочая сторона', colomn_2-70,  row_1 + 560)
lbl_14.get_lbl()

lbl_15 = Lbl(app, 'Нерабочая сторона', colomn_3,  row_1 + 560)
lbl_15.get_lbl()

lbl_16 = Lbl(app, 'Радиус шейки вала под подпятником', colomn_1,  row_1 + 600)
lbl_16.get_lbl()

lbl_18 = Lbl(app, 'Осевая длина свободного', colomn_1,  row_1 + 640)
lbl_18.get_lbl()

lbl_18 = Lbl(app, 'участка над шейкой вала', colomn_1,  row_1 + 660)
lbl_18.get_lbl()

lbl_19 = Lbl(app, 'Первое кольцо', colomn_2-50,  row_1 + 700)
lbl_19.get_lbl()

lbl_20 = Lbl(app, 'Второе кольцо', colomn_3,  row_1 + 700)
lbl_20.get_lbl()

lbl_21 = Lbl(app, 'Радиальный зазор', colomn_1, row_1 + 740)
lbl_21.get_lbl()

lbl_21 = Lbl(app, 'в уплотнительных кольцах', colomn_1, row_1 + 760)
lbl_21.get_lbl()

lbl_22 = Lbl(app, 'Максимум', colomn_1 + 50, row_1 + 800)
lbl_22_ = lbl_22.get_lbl()

lbl_23 = Lbl(app, 'Минимум', colomn_1 + 50, row_1 + 840)
lbl_23_ = lbl_23.get_lbl()

lbl_24 = Lbl(app, 'Ширина уплотнительных колец', colomn_1, row_1 + 880)
lbl_24.get_lbl()

lbl_25 = Lbl(app, 'Радиус шейки вала под уплотнительными кольцами', colomn_1, row_1 + 920)
lbl_25.get_lbl()

lbl_26 = Lbl(app, 'Частота вращения ротора', colomn_1, row_1 + 960)
lbl_26.get_lbl()

lbl_27 = Lbl(app, 'Перепад давления смазки на входе', colomn_1, row_1 + 1000)
lbl_27.get_lbl()

lbl_28 = Lbl(app, 'и выходе из подшипника, Па', colomn_1, row_1 + 1020)
lbl_28.get_lbl()

lbl_29 = Lbl(app, 'Температура смазки на входе, Па', colomn_1, row_1 + 1060)
lbl_29.get_lbl()

lbl_30 = Lbl(app, 'в подшипник, град Ц', colomn_1, row_1 + 1080)
lbl_30.get_lbl()

lbl_31 = Lbl(app, 'Марка смазки', colomn_1, row_1 + 1120)
lbl_31.get_lbl()

lbl_32 = Lbl(app, 'Диаметр дроссельного отверстия в жиклере', colomn_1, row_1 + 1160)
lbl_32_ = lbl_32.get_lbl()

lbl_33 = Lbl(app, 'Нагрузка на подшипник', colomn_1, row_1 + 1160)

lbl_33_ = lbl_33.get_lbl()



# endregion

#region
e_1 = Entr(app, colomn_2,  row_1 + 100, 0.074)  # Наружный радиус подушки
e_1 = e_1.get_entr()
primer = Limiter(app) # Валидатор, только целые числа
function = primer.widjet()  # Валидатор, только целые числа
e_1.configure(validate = 'key', validatecommand = function)  # Валидатор, только целые числа

e_2 = Entr(app, colomn_2,  row_1 + 140, 0.044)  # Внутренний радиус подушки
e_2 = e_2.get_entr()

e_3 = Entr(app, colomn_2,  row_1 + 180, 35)  # Угол охвата подушки
e_3 = e_3.get_entr()

e_4 = Entr(app, colomn_2,  row_1 + 220, 0.5)  # Степень нереверсивности
e_4 = e_4.get_entr()

e_5 = Entr(app, colomn_2,  row_1 + 260, 6)  # Число подушек на одной стороне
e_5 = e_5.get_entr()

e_6 = Entr(app, colomn_2,  row_1 + 310, 0.00035)  # Суммарный осевой зазор в подшипнике
e_6 = e_6.get_entr()

e_7 = Entr(app, colomn_2,  row_1 + 360,0.076) # Наружный радиус упорного гребня
e_7 = e_7.get_entr()

e_8 = Entr(app, colomn_2,  row_1 + 400, 0.024) # Толщина упорного гребня
e_8 = e_8.get_entr()

e_9 = Entr(app, colomn_2,  row_1 + 450, 0.090) # Внутренний радиус корпуса подшипника над упорным гребнем
e_9 = e_9.get_entr()

e_10 = Entr(app, colomn_2_5 - 60,  row_1 + 510, 0.042) # Внутренний радиус подпятника над шейкой вал
e_10 = e_10.get_entr()
e_10.configure(width=40)

e_11 = Entr(app, colomn_2_5 - 60,  row_1 + 600, 0.0375) # Радиус шейки вала под подпятником рабочей стороны
e_11 = e_11.get_entr()
e_11.configure(width=40)

e_12 = Entr(app, colomn_2_5 + 25 ,  row_1 + 600, 0.039) # Радиус шейки вала под подпятником нерабочей стороны
e_12 = e_12.get_entr()
e_12.configure(width=40)

e_13 = Entr(app, colomn_2_5 - 60 ,  row_1 + 650, 0.025) # Осевая дина свободного участка над шейкой вала на рабочей стороне
e_13 = e_13.get_entr()

e_14 = Entr(app, colomn_2_5 + 25 ,  row_1 + 650, 0.035) # Осевая дина свободного участка над шейкой вала на нерабочей стороне
e_14 = e_14.get_entr()

e_15 = Entr(app, colomn_2_5 - 60,  row_1 + 750, 0) # Радиальный зазор первого уплотнительного кольца
e_15_ = e_15.get_entr()

e_16 = Entr(app, colomn_2_5 + 60 ,  row_1 + 750, 0) # Радиальный зазор второго уплотнительного кольца
e_16_ = e_16.get_entr()

e_17 = Entr(app, colomn_2_5 - 60, row_1 + 800, 0.00025)  # Радиальный зазор в первом уплотнительном кольце максимум
e_17_ = e_17.get_entr()

e_18 = Entr(app, colomn_2_5 + 25, row_1 + 800, 0.0003)  # Радиальный зазор во втором уплотнительном кольце максимум
e_18_ = e_18.get_entr()


e_19 = Entr(app, colomn_2_5 - 60, row_1 + 840, 0.0002)  # Радиальный зазор в первом уплотнительном кольце минимум
e_19_ = e_19.get_entr()


e_20 = Entr(app, colomn_2_5 + 25, row_1 + 840, 0.0002)  # Радиальный зазор во втором уплотнительном кольце минимум
e_20_ = e_20.get_entr()

e_21 = Entr(app, colomn_2_5 - 60, row_1 + 880, 0.015)  # Ширина первого уплотнительного кольца
e_21 = e_21.get_entr()

e_22 = Entr(app, colomn_2_5 + 25, row_1 + 880, 0.005)  # Ширина второго уплотнительного кольца
e_22 = e_22.get_entr()

e_23 = Entr(app, colomn_2_5 - 60, row_1 + 920, 0.0375)  # Радиус шейки вала под первым уплотнительным кольцом
e_23 = e_23.get_entr()

e_24 = Entr(app, colomn_2_5 + 25, row_1 + 920, 0.025)  # Радиус шейки вала под вторым уплотнительным кольцом
e_24 = e_24.get_entr()

e_25 = Entr(app, colomn_2_5, row_1 + 960, 10500)  # Частота вращения ротора
e_25 = e_25.get_entr()

e_26 = Entr(app, colomn_2_5, row_1 + 1000, 0.146*10**6)  # Перепад давления смазки на входе и выходе из подшипника
e_26 = e_26.get_entr()

e_27 = Entr(app, colomn_2_5, row_1 + 1060,40)  # Температура смазки на входе в подшипник
e_27 = e_27.get_entr()

values_cmbx_6 = ['ТП-22с', 'ТП-30']  # Марка смазки
cmbx_6 = Cbbx(app, values_cmbx_6, colomn_2_5, row_1 + 1120)
cmbx_6 = cmbx_6.get_cbbx()

e_28 = Entr(app, colomn_2_5, row_1 + 1160, 9800)  # Нагрузка на подшипник
e_28_ = e_28.get_entr()

e_29 = Entr(app, colomn_2_5, row_1 + 1160, 0)  # Диаметр дроссельного отверстия в жиклере
e_29_ = e_29.get_entr()


# --------------------------Массивы Виджетов ----------------------------
def collector():
    pass

Mark = {
    'ТП-22с':0,
    'ТП-30':1,
}

# Работа с дочерними окнами


# region
x = 0
y = 1


def switcher():
    global x, y, z, e_17__, e_18__, e_19__, e_20__
    if x == 0:
        lbl_32_.configure(text='')
        lbl_33_.configure(text='Нагрузка на подшипник')
        lbl_22_.configure(text='Максимум')
        lbl_23_.configure(text='Минимум')
        e_15_.destroy()
        e_16_.destroy()
        e_29_.destroy()
        e_17__ = e_17.get_entr()
        e_18__ = e_18.get_entr()
        e_19__ = e_19.get_entr()
        e_20__ = e_20.get_entr()
        e_28__ = e_28.get_entr()
        try:
            e_15__.destroy()
            e_16__.destroy()
            e_29__.destroy()
        except:
            pass
    x += 1

    if y == 1:
        y -= 1
    else:
        x -= 1

def switcher_1():
    global x, y, e_15__, e_16__, e_29__
    if y == 0:
        e_3.configure(state='normal')
        lbl_33_.configure(text='')
        lbl_32_.configure(text='Диаметр дроссельного отверстия')
        lbl_22_.configure(text='')
        lbl_23_.configure(text='')
        e_15__ = e_15.get_entr()
        e_16__ = e_16.get_entr()
        e_29__ = e_29.get_entr()
        e_17__.destroy()
        e_18__.destroy()
        e_19__.destroy()
        e_20__.destroy()
        e_28_.destroy()


    else:
        y -= 1
    e_15_.destroy()
    e_16_.destroy()
    e_17_.destroy()
    e_18_.destroy()
    e_19_.destroy()
    e_20_.destroy()

    y += 1
    if x == 1:
        x -= 1



#region
_1 = 'Один'
_2 = 'Два'
_3 = 'Три'
_4 = StringVar()
_5 = StringVar()
_6 = StringVar()

#endregion
r_btn_1 = Rbtn(app, 'По заданной нагрузке', colomn_1+40, row_1 + 40, _4, switcher)
r_btn_1_ = r_btn_1.get_rbtn()
r_btn_1_.invoke()
  # Срабатывает при загрузке приложения

r_btn_2 = Rbtn(app, 'По зазорам', colomn_3 ,  row_1 + 40, _4, switcher_1)
r_btn_2__ = r_btn_2.get_rbtn()


#endregion

# Работа с выходными данными

def exit_1():
    try:
        interface_exit = {'Наружный радиус подушки': e_1.get(),
                                   'Внутренний радиус подушки': e_2.get(),
                                   "Угол охвата подушки": e_3.get(),
                                   "Степень нереверсивности подушки": e_4.get(),
                                   "Число подушек на одной стороне": e_5.get(),
                                   "Суммарный осевой зазор в подшипнике": e_6.get(),
                                   "Наружный радиус упорного гребня": e_7.get(),
                                   "Толщина упорного гребня": e_8.get(),
                                   "Внутренний радиус корпуса подшипника над упорным гребнем": e_9.get(),
                                   "Внутренний радиус подпятника над шейкой вала": e_10.get(),
                                   'Радиус шейки вала под подпятником на рабочей стороне': e_11.get(),
                                   'Радиус шейки вала под подпятником на нерабочей стороне': e_12.get(),
                                   'Осевая длина свободного участка над шейкой вала на рабочей стороне': e_13.get(),
                                   'Осевая длина свободного участка над шейкой вала на нерабочей стороне': e_14.get(),
                                   'Радиальный зазор в первом уплотнительном кольце': e_15__.get(),
                                   'Радиальный зазор во втором уплотнительном кольце': e_16__.get(),
                                   'Максимальный радиальный зазор в первом уплотнительном кольце': e_17__.get(),
                                   'Максимальный радиальный зазор во втором уплотнительном кольце': e_18__.get(),
                                   'Минимальный радиальный зазор в первом уплотнительном кольце': e_19__.get(),
                                   'Минимальный радиальный зазор во втором уплотнительном кольце': e_20__.get(),
                                   'Ширина первого уплотнительного кольца': e_21.get(),
                                   'Ширина второго уплотнительного кольца': e_22.get(),
                                   'Радиус шейки вала под первым уплотнительным кольцом': e_23.get(),
                                   'Радиус шейки вала под вторым уплотнительным кольцом': e_24.get(),
                                   'Частота вращения ротора': e_25.get(),
                                   'Перепад давления смазки на входе и выходе из подшипника': e_26.get(),
                                   'Температура смазки на входе в подшипник': e_27.get(),
                                   'Марка применяемой смазки': Mark.get(cmbx_6.get()),
                                   'Нагрузка на подшипник': e_28.get(),
                                   'Диаметр дроссельного отверстия в жиклере': e_29.get(),
                                   }
    except:
        interface_exit = {'Наружный радиус подушки': e_1.get(),
                           'Внутренний радиус подушки': e_2.get(),
                           "Угол охвата подушки": e_3.get(),
                           "Степень нереверсивности подушки": e_4.get(),
                           "Число подушек на одной стороне": e_5.get(),
                           "Суммарный осевой зазор в подшипнике": e_6.get(),
                           "Наружный радиус упорного гребня": e_7.get(),
                           "Толщина упорного гребня": e_8.get(),
                           "Внутренний радиус корпуса подшипника над упорным гребнем": e_9.get(),
                           "Внутренний радиус подпятника над шейкой вала": e_10.get(),
                           'Радиус шейки вала под подпятником на рабочей стороне': e_11.get(),
                           'Радиус шейки вала под подпятником на нерабочей стороне': e_12.get(),
                           'Осевая длина свободного участка над шейкой вала на рабочей стороне': e_13.get(),
                           'Осевая длина свободного участка над шейкой вала на нерабочей стороне': e_14.get(),
                           'Максимальный радиальный зазор в первом уплотнительном кольце': e_17__.get(),
                           'Максимальный радиальный зазор во втором уплотнительном кольце': e_18__.get(),
                           'Минимальный радиальный зазор в первом уплотнительном кольце': e_19__.get(),
                           'Минимальный радиальный зазор во втором уплотнительном кольце': e_20__.get(),
                           'Ширина первого уплотнительного кольца': e_21.get(),
                           'Ширина второго уплотнительного кольца': e_22.get(),
                           'Радиус шейки вала под первым уплотнительным кольцом': e_23.get(),
                           'Радиус шейки вала под вторым уплотнительным кольцом': e_24.get(),
                           'Частота вращения ротора': e_25.get(),
                           'Перепад давления смазки на входе и выходе из подшипника': e_26.get(),
                           'Температура смазки на входе в подшипник': e_27.get(),
                           'Марка применяемой смазки': Mark.get(cmbx_6.get()),
                           'Нагрузка на подшипник': e_28_.get(),

                           }
    return interface_exit




def reference():
    global reference_1
    reference_1 = Child_window_ref('Reference')
    reference_1.call_window()


def child_outline():
    child_outline = Child_window_outline('Outline')
    child_outline.call_window()

def child_settings():
    child_settings = Child_window_settings('Settings')
    child_settings.call_window()




def chenger_6(event):
    btn_7.configure(state='disabled')

def Test_1(event):
    try:
        hh = reference_1.returner()
        btn_7.configure(state = hh)
    except:
        pass



btn_7 = Btn(app, 'Справка', 70,  1250, reference, 'normal', '#010412', '#011016', '#FF0000')  # ----- Справка
btn_7=btn_7.get_btn()
btn_7.bind("<ButtonRelease>",chenger_6)
btn_7.bind("<Enter>",Test_1)

# endregion

def kook():
    app.mainloop()
