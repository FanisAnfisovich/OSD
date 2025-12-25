import tkinter as tk

class Child_window_settings:

    def __init__(self, enter):
        self.enter = enter


    def call_window(self):
        global wind, hh
        wind = tk.Toplevel()
        wind.title(self.enter)
        hh = 'disabled'

        wind.grab_set()
        wind.focus_set()
        wind.wait_window()