import sys
import os

sys.path.append('../View/interface.py')
sys.path.append('../Processes/calculator.py')
from View.interface import *
from Controller.initial_data import *
from Processes.calculator import*
from Controller.report import*


def calc_gear():
    tut = exit_1()
    initial_data = Sender_initial_data(tut)
    massage = initial_data.sender_initial()
    calc = UPSD(massage)
    rezult = calc.packer()

    def report():
        report = Report(rezult)
        report.reporter()

    btn_2 = Btn(app, 'Отчет', colomn_3 + 25, 1250, report, 'normal', '#010310', '#021117',
                     '#FF0000')  # -------Отчет
    btn_2.get_btn()



btn_1 = Btn(app, 'Расчет', 350, 1250, calc_gear, 'normal', '#010310', '#021117', '#00AB6F')  # ------Расчет
btn_2_ = btn_1.get_btn()



kook()
