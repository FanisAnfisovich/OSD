from View.interface_designer import *
from tkinter import*
h = App()
k = h.get_io()






def test_1():
    kk = Toplevel(k)
    kk.grab_set()
    kk.focus_set()
    kk.wait_window()
    print(type(kk))
    print('Гамно')


btn_1 = Btn(k, 'Расчет', 10, 10, test_1)
btn_1.get_btn()

# btn_2 = Btn(ll, 'Расчет', 10, 10, test_1)
# btn_2.get_btn()

k.mainloop()
