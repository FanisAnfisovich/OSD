import tkinter as tkinter

import sys
from importlib.metadata import packages_distributions
import os
from tkinter import font

import customtkinter as ctk

class App(ctk.CTk):

    def __init__(self):
        super().__init__()


    # def get_io(self):
    #     self.root = Tk()
    #     return self.root


class Lbl:
    color_1 = 'red'  # Задаем цвет фона окна
    color_2 = '#202020'  # Задаем цвет текста
    color_3 = '#202020'
    font_1 = 'Calibri'
    font_2 = 'Grishenko Opiyat NBP'

    def __init__(self, window, text='', x_1=0, y_1=0):
        self.window = window
        self.text = text
        self.x_1 = x_1
        self.y_1 = y_1

    def get_lbl(self):
        a = ctk.CTkLabel(master=self.window, text=self.text, font =(Lbl.font_2, 14), fg_color=Lbl.color_2,  bg_color=Lbl.color_2)
        a.place(x=self.x_1, y=self.y_1)
        return a


class Entr(Lbl):

    def __init__(self, window, x_1=0, y_1=0, value = '0', state = 'normal'):
        super().__init__(window)
        self.x_1 = x_1
        self.y_1 = y_1
        self.value = value
        self.state = state

    def get_entr(self):
        a = ctk.CTkEntry(master=self.window,  width=90, textvariable=tkinter.StringVar(value=self.value), fg_color='#3c3f41', placeholder_text_color = 'white', state=self.state)
        a.place(x=self.x_1, y=self.y_1)
        return a


class Rbtn(Lbl):

    def __init__(self, window, text, x_1, y_1,  variable, command):
        super().__init__(window, text, x_1, y_1)

        self.variable = variable
        self.command = command

    def get_rbtn(self):
        a = ctk.CTkRadioButton(master=self.window, text=self.text, variable=self.variable,
                        command=self.command,  font=(Lbl.font_2,12), bg_color='#202020', hover_color = '#FF0000', border_color = '#091c04', fg_color = '#FF0000', corner_radius = 15 )
        a.place(x=self.x_1, y=self.y_1)
        return a


class Btn(Lbl):

    def __init__(self, window, text, x_1, y_1, command, state = 'normal', bg_color='#3c3f41', border_color='#3c3f41', fg_color='#3c3f41'):
        super().__init__(window, text, x_1, y_1)
        self.command = command
        self.state = state
        self.bg_color = bg_color
        self.border_color = border_color
        self.fg_color = fg_color

    def get_btn(self):
        a = ctk.CTkButton(master=self.window, text=self.text, command=self.command, font=(Lbl.font_2,16), width = 20,
                          fg_color=self.bg_color, height=15, border_color = self.border_color, bg_color=self.bg_color, text_color='white',hover_color = self.fg_color, state=self.state, corner_radius = 45)
        a.place(x=self.x_1, y=self.y_1)
        return a

class Cbbx(Lbl):

    def  __init__(self, window, text, x_1, y_1):
        super().__init__(window, text, x_1, y_1)

    def get_cbbx(self):

        a = ctk.CTkComboBox(master=self.window, values= self.text, width = 100)
        a.place(x = self.x_1, y = self.y_1)
        return a

class Frm(Lbl):

    def  __init__(self, window,x_2, y_2):
        super().__init__(window)
        self.x_2 = x_2
        self.y_2 = y_2


    def get_frm(self):
        a = ctk.CTkFrame(master=self.window, width=730, height=1200, fg_color='#202020', bg_color='#202020',
                         corner_radius=20)
        a.place(x=self.x_2, y=self.y_2)
        return a

# Валидатор для ввода только
class Limiter:

    def __init__(self, root):
        self.root = root

    def check(self, P):

        text = P  #e.get()
        parts = text.split('.')
        parts_number = len(parts)

        if parts_number > 2:
            return False
        if parts_number > 0 and parts[0]: # don't check empty string
            if not parts[0].isdecimal() or len(parts[0]) > 8:
                #print('wrong first part')
                return False
        if parts_number > 1 and parts[1]: # don't check empty string
            if not parts[1].isdecimal() or len(parts[1]) > 6:
                #print('wrong second part')
                return False
        return True

    def widjet(self):

        function = self.root.register(self.check), '%P'
        return function

