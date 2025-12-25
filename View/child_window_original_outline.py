import tkinter as tk
from View.interface_designer import*
class Child_window_outline:

    def __init__(self, enter):
        self.enter = enter


    def call_window(self):
        global wind, hh
        wind = tk.Toplevel()
        wind.title('Нормальный исходный контур')

        wind.geometry('660x800')
        lbl_1 = Lbl(wind, 'Угол профиля исходного контура ', 10, 10)
        lbl_1.get_lbl()
        lbl_2 = Lbl(wind, 'Коэффициент высоты головки зуба исходного контура', 10, 40)
        lbl_2.get_lbl()
        lbl_3 = Lbl(wind, 'Коэффициент радиального зазора исходного контура', 10, 80)
        lbl_3.get_lbl()
        lbl_4 = Lbl(wind, 'Коэффициент радиуса кривизны переходной кривой', 10, 120)
        lbl_4.get_lbl()
        lbl_5 = Lbl(wind, 'в граничной точке профиля зуба исходного контура', 10, 160)
        lbl_5.get_lbl()


        e1 = Entr(wind, 450, 10, 20)
        e1 = e1.get_entr()
        e1.configure(state='disabled')

        e2 = Entr(wind, 450, 40, 1)
        e2 = e2.get_entr()
        e2.configure(state='disabled')
        e3 = Entr(wind, 450, 80, 0.25)
        e3 = e3.get_entr()
        e3.configure(state='disabled')
        e4 = Entr(wind, 450, 160, 0.38)
        e4 = e4.get_entr()
        e4.configure(state='disabled')

        hh = 'disabled'

        wind.grab_set()
        wind.focus_set()
        wind.wait_window()