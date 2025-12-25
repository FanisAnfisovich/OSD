
from View.interface_designer import*
import tkinter as tk

class Child_window_ref:

    def __init__(self, enter):
        self.enter = enter


    def call_window(self):
        global wind, hh
        wind = tk.Toplevel()
        wind.title(self.enter)
        hh = 'disabled'
        wind.protocol('WM_DELETE_WINDOW', self.TableSetupUsersInsert)


        # wind.grab_set()
        # wind.focus_set()
        # wind.wait_window()


    def TableSetupUsersInsert(self):
        global hh
        hh='enable'
        print('это я сработал')
        wind.destroy()

    def returner(self):
        return hh