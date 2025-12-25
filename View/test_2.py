import tkinter as tk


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

