import tkinter
# -------------- Добавь расчет инволюты -----------------
class Tools():

    def __init__(self, mass = 0):
        self.mass = mass

    def getter_mass(self):
        if self.mass == 0:
            return 'Не выполнено'
        for i in self.mass:
            exit.append(i.get)





def ln(x):
    x = math.log(x)
    return x

def sqrt(x):
    x = math.sqrt(x)
    return x

def th(x):
    x=math.tanh(math.pi/x)
    return x


import math
#from numpy import trapz
#from scipy import integrate


def sin_ang(x):
    x = math.sin(x * math.pi / 180)
    return x


def sin_rad(x):
    x = math.sin(x)
    return x


def arc_sin_rad(x):
    x = math.asin(x)
    return x


def arc_sin(x):
    x = math.asin(x)
    x = x * 180 / math.pi
    return x


def cos_ang(x):
    x = math.cos(x * math.pi / 180)
    return x


def cos_rad(x):
    x = math.cos(x)
    return x


def arc_cos_rad(x):
    x = math.acos(x)
    return x


def arc_cos(x):
    x = math.acos(x)
    x = x * 180 / math.pi
    return x


def tg_ang(x):
    x = math.tan(x * math.pi / 180)
    return x


def tg_rad(x):
    x = math.tan(x)
    return x


def arc_tan_rad(x):
    x = math.atan(x)
    return x


def arc_tan(x):
    x = math.atan(x)
    x = x * 180 / math.pi
    return x


def cot_ang(x):
    x = 1 / math.tan(x * math.pi / 180)
    return x


def cot_rad(x):
    x = 1 / math.tan(x)
    return x


def arc_cot(x):
    x = math.pi / 2 - math.atan(x)
    x = x * 180 / math.pi
    return x


def arc_cot_rad(x):
    x = math.pi / 2 - math.atan(x)
    return x



def inv_rad(x):
    x = tg_rad(x) - x
    return x


def inv_ang(x):
    x = tg_ang(x) - x
    return x


def arc_inv_rad(x):

    delta = 1
    alfa = 0.5

    while delta > 10 ** (-7):
        delta = tg_rad(alfa) - alfa  - x
        x_1 = abs(delta)
        if x_1 > 10 ** (-7):

            alfa = alfa - delta / tg_rad(alfa) ** 2
        if x_1 < 10 ** (-7):
            break
    return alfa


def get_D(x):
    d_D_0 = [0.045, 0.048, 0.052, 0.058, 0.073, 0.088, 0.101, 0.115, 0.130, 0.144, 0.173, 0.183, 0.202,
             0.204, 0.229, 0.231, 0.260, 0.262, 0.289, 0.306, 0.333, 0.346, 0.367, 0.404, 0.407, 0.433,
             0.458, 0.462, 0.511, 0.524, 0.543, 0.577, 0.596, 0.611, 0.716, 0.722, 0.733, 0.754, 0.776,
             0.795, 0.815, 0.866, 0.895, 0.917, 1.010, 1.023, 1.035, 1.048, 1.086, 1.128, 1.155, 1.193, 1.222,
             1.275, 1.302, 1.333, 1.432, 1.443, 1.467, 1.553, 1.591, 1.629, 1.732, 1.790, 1.833, 2.021,
             2.045, 2.071, 2.095, 2.173, 2.309, 2.387, 2.444, 2.588, 2.598, 2.716, 2.864, 2.887, 2.933, 3.106,
             3.175, 3.182, 3.259, 3.464, 3.579, 3.623, 3.666, 4.091, 4.141, 4.345, 4.406, 4.659, 4.773, 4.980,
             5.176, 5.207, 5.431, 5.454, 5.727, 6.212, 6.518, 7.603, 7.247, 8.282, 8.690, 9.317, 9.776, 10.353,
             10.950, 11.388, 11.948, 12.423, 13.133, 14.493, 15.207, 16.565, 17.362, 18.634, 20.152, 20.706, 21.863,
             22.774, 23.896, 24.845, 26.069]
    for i in d_D_0:
        if i >=x:
            x = i
            break
    return x


















