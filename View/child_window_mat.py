
from View.interface_designer import*
import tkinter


# Данный модуль используется для добавления кастомного материала

class Child_window:


    def __init__(self, name = 'Материал ведущего колеса'):
        self.name = name



    def child_window_call(self):  # Дочернее окно для добавления материала ведущего колеса
        global exit_1, material_type, leading_material, material_type

        # Задача функции открывать окно, добавлять пользовательский материал, сохранять и выдавать значения в виде списка

        root = tkinter.Toplevel()  # Создаем дочернее окно
        root.config(bg="#777777")
        root.geometry('500x750')
        root.title(self.name)
        root.resizable(False, False)
        material_type = 'inbuilt'


        #region
        lbl_ch1 = Lbl(root, 'Марка материала', 0, 10)
        lbl_ch1.get_lbl()

        lbl_ch2 = Lbl(root, 'Модуль упругости', 0, 50)
        lbl_ch2.get_lbl()

        lbl_ch3 = Lbl(root, 'Коэффициент Пуассона', 0, 90)
        lbl_ch3.get_lbl()

        ch_e1 = Entr(root, 300, 10)
        ch_e1.get_entr()

        ch_e2 = Entr(root, 300, 50)
        ch_e2.get_entr()

        ch_e3 = Entr(root, 300, 90)
        ch_e3.get_entr()

        labels_leading = [lbl_ch1.text, lbl_ch2.text, lbl_ch3.text]
        entered_leading = [ch_e1.get_entr(), ch_e2.get_entr(), ch_e3.get_entr()]


        #endregion

        def destroer():  # Функция сохранения значения и закрытия окна
            global exit_1, leading_material, material_type
            material_type = 'added'
            def decoder(mass, hp):  ## Функция получения значения
                for i in mass:
                    hp.append(i.get())
                return hp

            entered_leading_ex = []
            exit_1 = decoder(entered_leading, entered_leading_ex)

            leading_material = {
                'Тип материала': material_type,
                'Марка материала': exit_1[0],
                "Модуль упругости": exit_1[1],
                "Коэффициент Пуассона": exit_1[2],
            }

            print("Матерал сохранен")

            root.destroy()


        btn_2 = Btn(root, 'Сохранить', 300, 600, destroer)
        btn_2.get_btn()

        # ------ Закрепляем фокус на дочернем окне ---------
        root.grab_set()
        root.focus_set()
        root.wait_window()

    def getter(self):
        return leading_material

    def matt(self):
        return material_type