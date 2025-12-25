
from Controller.Materials import*
from Controller.Original_outline import original_outline
from Controller.Original_outline import*
import math
class Initial_data_processing:

    def __init__(self, input_1):
        self.input_1 = input_1

    def unpacking(self):
        self.R2 = float(self.input_1.get('Наружный радиус подушки'))
        self.R1 = float(self.input_1.get('Внутренний радиус подушки'))
        self.theta_ppi = float(self.input_1.get("Угол охвата подушки"))
        self.phi_p = float(self.input_1.get("Степень нереверсивности подушки"))
        self.z_p = int(self.input_1.get("Число подушек на одной стороне"))
        self.delta = float(self.input_1.get("Суммарный осевой зазор в подшипнике"))
        self.R_g = float(self.input_1.get("Наружный радиус упорного гребня"))
        self.L_g = float(self.input_1.get("Толщина упорного гребня"))
        self.R_k1 = float(self.input_1.get("Внутренний радиус корпуса подшипника над упорным гребнем"))
        self.R_v1 = float(self.input_1.get("Внутренний радиус подпятника над шейкой вала"))
        self.R_v2 = float(self.input_1.get("Радиус шейки вала под подпятником на рабочей стороне"))
        self.R_k2 = float(self.input_1.get("Радиус шейки вала под подпятником на нерабочей стороне"))
        self.L_v1 = float(self.input_1.get("Осевая длина свободного участка над шейкой вала на рабочей стороне"))
        self.L_v2 = float(self.input_1.get("Осевая длина свободного участка над шейкой вала на нерабочей стороне"))
        self.delta_1min = float(self.input_1.get("Минимальный радиальный зазор в первом уплотнительном кольце"))
        self.delta_1max = float(self.input_1.get("Максимальный радиальный зазор в первом уплотнительном кольце"))
        self.delta_2min = float(self.input_1.get("Минимальный радиальный зазор в первом уплотнительном кольце"))
        self.delta_2max = float(self.input_1.get("Минимальный радиальный зазор во втором уплотнительном кольце"))
        self.B_1 = float(self.input_1.get("Ширина первого уплотнительного кольца"))
        self.B_2 = float(self.input_1.get("Ширина второго уплотнительного кольца"))
        self.R_y1 = float(self.input_1.get("Радиус шейки вала под первым уплотнительным кольцом"))
        self.R_y2 = float(self.input_1.get("Радиус шейки вала под вторым уплотнительным кольцом"))
        self.n = float(self.input_1.get("Частота вращения ротора"))
        self.delta_p = float(self.input_1.get("Перепад давления смазки на входе и выходе из подшипника"))
        self.t_0  = float(self.input_1.get("Температура смазки на входе в подшипник"))
        self.mark = int(self.input_1.get("Марка применяемой смазки"))
        self.F_A = float(self.input_1.get("Нагрузка на подшипник"))




    def cheking_type_culc(self):
        if self.self.calc_type == [1,0,0]:
            self.calc_type == 'Расчет по межосевому расстоянию'
        return self.calc_type


    def sender(self):
        exit_initial = {
        }

    def packer(self):

        initial_data = {
            'R2': self.R2,
            'R1': self.R1,
            'theta_ppi': self.theta_ppi,
            'phi_p': self.phi_p,
            'z_p':self.z_p,
            'delta': self.delta,
            'R_g': self.R_g,
            'L_g': self.L_g,
            'R_k1': self. R_k1,
            'R_v1': self.R_v1,
            'R_v2': self.R_v2,
            'R_k2': self.R_k2,
            'L_v1': self.L_v1,
            'L_v2': self.L_v2,
            'delta_1min': self.delta_1min,
            'delta_1max': self.delta_1max,
            'delta_2min': self.delta_2min,
            'delta_2max': self.delta_2max,
            'B_1': self.B_1,
            'B_2': self.B_2,
            'R_y1': self.R_y1,
            'R_y2': self.R_y2,
            'n': self.n,
            'delta_p': self.delta_p,
            't_0': self.t_0,
            'mark': self.mark,
            'F_A': self.F_A,

        }

        return initial_data


class Sender_initial_data:

    def __init__(self, enter):
        self.enter = enter

    def sender_initial(self):
        test = Initial_data_processing(self.enter)
        test.unpacking()
        massage = test.packer()
        return massage

