from Processes.tools import*
from Processes.Koefficient_1 import*
import numpy as np
import math
import pandas as pd

class UPSD:

    def __init__(self, enter):
        self.enter = enter
        print(enter)

        # Изменения для Артура 16_09



    def  calc_x(self):  # Функция расчета
        pd.set_option('display.max_columns', None)  # Все столбцы
        pd.set_option('display.width', None)

        def ln(x):
            x = math.log(x)
            return x

        def sqrt(x):
            x = math.sqrt(x)
            return x

        def cos(x):
            x = math.cos(x)
            return x

        def sin(x):
            x = math.sin(x)
            return x

        def th(x):
            x = math.tanh(math.pi / x)
            return x

        # 2
        def get_phi_ki(z_p):
            phi_k = list()
            for i in range(1, 5):
                phi_k.append(math.pi * (2 * i - 1) / z_p)
            return phi_k

        # 3
        def get_phi_1i(theta_e, phi_k, theta_p):
            phi_1 = list()
            theta_p = theta_p * 0.5
            for j in range(len(theta_e)):
                mass = list()
                for i in range(4):
                    mass.append((theta_e[j] + phi_k[i] + theta_p))
                phi_1.append(mass)
            return phi_1

        # 4
        def get_phi_2i(phi_1, theta_k):
            phi_2 = list()
            for j in range(len(phi_1)):
                mass = list()
                for i in range(4):
                    mass.append((phi_1[j][i] - theta_k))
                phi_2.append(mass)
            return (phi_2)

        # 5
        def get_h_1i(E, phi_1, delta_h, delta):
            h_1 = list()
            for j in range(len(phi_1)):
                mass = list()
                for i in range(4):
                    mass.append((1 - E * cos(phi_1[j][i])) + delta_h / delta)
                h_1.append(mass)
            return (h_1)

        # 6
        def get_h_2i(E, phi_2):
            h_2 = list()
            for j in range(len(phi_2)):
                mass = list()
                for i in range(4):
                    mass.append((1 - E * cos(phi_2[j][i])))
                h_2.append(mass)
            return (h_2)

        # 7
        def get_E_0i(h_1, h_2):
            main = list()
            for j in range(len(h_1)):
                mass = list()
                for i in range(4):
                    mass.append((h_1[j][i] - h_2[j][i]) / h_2[j][i])
                main.append(mass)
            return (main)

        # 8
        def get_X_i(h_2, beta, mu_1, omega, R, theta_p, c_1, p_1, delta):
            main = list()
            # theta_p = theta_p * 0.5
            for j in range(len(h_2)):
                mass = list()
                for i in range(4):
                    mass.append(beta * mu_1 * omega * R ** 2 * theta_p / (h_2[j][i] ** 2 * c_1 * p_1 * delta ** 2))
                main.append(mass)
            return (main)

        # 11
        def get_phi_pi(phi_k, theta_p, theta_pi):
            main = list()
            # theta_p = theta_p * 0.5
            for j in range(len(theta_pi)):
                mass = list()
                for i in range(4):
                    mass.append(phi_k[i] - theta_p * (theta_pi[j][i] - 0.5))
                main.append(mass)
            return (main)

        # 12
        def get_P_x(P_i, h_2, phi_p):
            main = list()
            for j in range(3):
                mass = 0
                for i in range(4):
                    mass = mass + (P_i[j][i] / h_2[j][i] ** 2 * sin(phi_p[j][i]))

                main.append(mass)
            return (main)

        # 13
        def get_P_y(P_i, h_2, phi_p):
            main = list()
            for j in range(3):
                mass = 0
                for i in range(4):
                    mass = mass + (P_i[j][i] / h_2[j][i] ** 2 * cos(phi_p[j][i]))

                main.append(mass)
            return (main)

        def get_t_max(t_1, X_i, t_max_, beta):
            main = list()
            for j in range(len(X_i)):
                mass = list()
                for i in range(4):
                    mass.append(t_1 + 6 * X_i[j][i] * t_max_[i] / beta)

                main.append(mass)
            return (main)

        def get_N_summ(N_i_, h_2):
            main = list()
            mass = 0
            for j in range(len(h_2)):
                for i in range(4):
                    mass = mass + N_i_[i] / h_2[j][i]

            return mass

        def get_Q_ri(E_0, lamda):
            main = list()
            for j in range(len(E_0)):
                mass = list()
                for i in range(4):
                    mass.append(0.13 * E_0[j][i] + 0.09 * (lamda - 2))

                main.append(mass)
            return (main)

        def get_Q_r(Q_ri, omega, R, delta, B, h_2):
            main = list()
            mass = 0
            for j in range(len(h_2)):
                for i in range(4):
                    mass = mass + omega * R * delta * B * (Q_ri[j][i] * h_2[j][i])
            return mass

        def get_phi_mp(theta_e_, z_p):
            main = list()
            mass = list()
            for i in range(1, 5):
                mass.append(theta_e_[0] + 2 * math.pi * (i - 1) / z_p)

            main.append(mass)
            return (main)

        def get_Q_mp(b_k, delta, delta_p, mu_1, l, h_mp):
            main = list()
            mass = 0
            for j in range(len(h_mp)):
                for i in range(4):
                    mass = mass + b_k * delta ** 3 * delta_p * (h_mp[j][i] ** 3) / (12 * mu_1 * l)
            return mass

        def get_P_ix(mu_1, omega, R, theta_p, B, delta, lamda, P_ix_, h_2x):
            main = list()
            for j in range(len(h_2x)):
                mass = list()
                for i in range(4):
                    mass.append(mu_1 * omega * R ** 3 * theta_p ** 2 * B * 2 * P_ix_[j][i] / (
                                delta ** 2 * lamda * h_2x[j][i] ** 2))

                main.append(mass)
            return (main)

        def get_h_pix(delta, E_1, phi_p, delta_h, theta_p_):
            main = list()
            for j in range(len(phi_p)):
                mass = list()
                for i in range(4):
                    mass.append(delta * (1 - E_1 * cos(phi_p[j][i])) + delta_h * (1 - theta_p_[j][i]))

                main.append(mass)
            return (main)

        def get_C_i(P_iy, P_ix, h_piy, h_pix):
            main = list()
            for j in range(len(P_iy)):
                mass = list()
                for i in range(4):
                    mass.append(abs((P_iy[j][i] - P_ix[j][i]) / (h_piy[j][i] - h_pix[j][i])))

                main.append(mass)
            return (main)

        def get_C_x(C_i, phi_p):
            main = 0
            for j in range(len(P_iy)):
                for i in range(4):
                    main = main + C_i[j][i] * cos(math.pi / 2 - phi_p[j][i]) ** 2

            return (main)

        def get_C_y(C_i, phi_p):
            main = 0
            for j in range(len(P_iy)):
                for i in range(4):
                    main = main + C_i[j][i] * cos(0 - phi_p[j][i]) ** 2

            return (main)

        def get_mu_avg(mu_1, mu_max):
            main = list()
            for j in range(len(mu_max)):
                mass = list()
                for i in range(4):
                    mass.append(0.5 * (mu_1 + mu_max[j][i]))

                main.append(mass)
            return (main)

        def get_h_p_(delta, E, phi_p, delta_h, theta_p_):
            main = list()
            for j in range(len(phi_p)):
                mass = list()
                for i in range(4):
                    mass.append(1 - E * cos(phi_p[j][i]) + delta_h * (1 - theta_p_[j][i]) / delta)

                main.append(mass)
            return (main)

        def get_KD_i(mu_avg, h_p_):
            main = list()
            for j in range(len(h_p_)):
                mass = list()
                for i in range(4):
                    mass.append(mu_avg[j][i] / h_p_[j][i] ** 3)

                main.append(mass)
            return (main)

        table_list1 = []
        E_mass = [0, 0.2, 0.4, 0.6, 0.8]
        for i in range(len(E_mass)):
            E = E_mass[i]
            d = 0.04
            B = 0.03
            b_k = 0.004
            delta = 0.05 * 10 ** -3
            delta_h = 0.05 * 10 ** -3
            z_p = 4
            l = 0.005
            n = 25000
            delta_p = 0.146 * 10 ** 6
            t_0 = 40
            t_2 = 60
            X_max = 5
            alpha = 0.62
            R = 0.5 * d
            theta_p = 2 * math.pi / z_p - b_k / R
            theta_k = theta_p * 0.75
            # theta_p = theta_p * 0.5
            lamda = 2 * R * theta_p / B
            omega = math.pi * n / 30

            t_1 = t_2
            t_k = t_1 + 30

            mu_1 = 0.013
            t_1 = 60
            mu_k = 0.00507

            beta = (1 / (t_k - t_1)) * ln(mu_1 / mu_k)

            p_1 = 864
            c_1 = 1998

            E_d = 1 - sqrt((beta * mu_1 * omega * R ** 2 * theta_p / (c_1 * p_1 * delta ** 2 * X_max)))

            theta_e = [0.175, 0.35, 0.525]

            theta_e_ = 0.31
            P_y_ = 0.1397
            P_y = mu_1 * omega * R ** 3 * theta_p ** 2 * B * P_y_ * 2 / (delta ** 2 * lamda)

            phi_k = get_phi_ki(z_p)

            phi_1 = get_phi_1i(theta_e, phi_k, theta_p)
            phi_2 = get_phi_2i(phi_1, theta_k)
            h_1 = get_h_1i(E, phi_1, delta_h, delta)
            h_2 = get_h_2i(E, phi_2)
            E_0 = get_E_0i(h_1, h_2)
            X_i = get_X_i(h_2, beta, mu_1, omega, R, theta_p, c_1, p_1, delta)

            P_i = [
                [0.0671, 0.0739, 0.0570, 0.0713],  # Столбец 1: P1-P4
                [0.0688, 0.0717, 0.0568, 0.0710],  # Столбец 2: P1-P4
                [0.0707, 0.0698, 0.0572, 0.0707]  # Столбец 3: P1-P4
            ]

            theta_pi = [
                [0.5462, 0.5202, 0.4936, 0.5207],  # Столбец 1: θp1-θp4
                [0.5450, 0.5154, 0.4937, 0.5258],  # Столбец 2: θp1-θp4
                [0.5432, 0.5112, 0.4938, 0.5316]  # Столбец 3: θp1-θp4
            ]
            phi_p = get_phi_pi(phi_k, theta_p, theta_pi)
            P_x = get_P_x(P_i, h_2, phi_p)
            P_y = get_P_y(P_i, h_2, phi_p)

            ############ ПОЛУЧЕНИЕ ГРАФИК 3.23 ######################
            theta_e_ = [0.31]  # ОБЯЗАТЕЛЬНО ДОЛЖЕН БЫТЬ МАССИВ ИЗ ОДНОГО ЧИСЛА!
            P_y_ = 0.1397

            ##############################
            P_y = mu_1 * omega * R ** 3 * theta_p ** 2 * B * P_y_ * 2 / (delta ** 2 * lamda)

            phi_1 = get_phi_1i(theta_e_, phi_k, theta_p)
            phi_2 = get_phi_2i(phi_1, theta_k)
            h_1 = get_h_1i(E, phi_1, delta_h, delta)
            h_2 = get_h_2i(E, phi_2)
            E_0 = get_E_0i(h_1, h_2)
            X_i = get_X_i(h_2, beta, mu_1, omega, R, theta_p, c_1, p_1, delta)
            h_min = delta * (1 - E)
            ######### ДАННЫЕ ИЗ ТАБЛИЦЫ 3.30 ############
            t_max_ = [0.2269, 0.3202, 0.3592, 0.2645]

            t_max_i = get_t_max(t_1, X_i, t_max_, beta)
            t_max = max(t_max_i[0])

            ######### ДАННЫЕ ИЗ ТАБЛИЦЫ 3.29 ############
            N_i_ = [0.6878, 0.8374, 0.8935, 0.7357]

            N_ = get_N_summ(N_i_, h_2)
            N_gd = mu_1 * omega ** 2 * R ** 3 * theta_p * B * N_ / delta

            Re_mp = p_1 * omega * R * b_k / mu_1
            N_mp = 0.664 * p_1 * omega ** 3 * R ** 3 * b_k * B * z_p / sqrt(Re_mp)

            N_y = 2 * math.pi * R ** 3 * omega ** 2 * mu_1 * 2 * l / delta
            N_p = N_gd + N_mp + N_y

            Q = 1 / (c_1 * p_1 * (
                        t_2 - t_0))  # В МЕТОДИЧКЕ (t2-t1), НО ВЫШЕ t2 = t1 = 60 ПОЛУЧАЕТСЯ ДЕЛЕНИЕ НА 0, ПОЭТОМУ Я ВЗЯЛ t0 = 40
            Q_n = N_p * Q

            Q_ri = get_Q_ri(E_0, lamda)
            Q_r = get_Q_r(Q_ri, omega, R, delta, B, h_2)

            phi_mp = get_phi_mp(theta_e_, z_p)
            h_mp = get_h_2i(E, phi_mp)
            Q_mp = get_Q_mp(b_k, delta, delta_p, mu_1, l, h_mp)

            Q_k = Q_n - 2 * (Q_r + Q_mp)

            S_k = Q_k / (alpha * sqrt(2 * delta_p / p_1))

            z_k = 8
            S_k1 = S_k / z_k

            E_1 = E - 0.02
            E_2 = E + 0.02
            ########### ДЛЯ Е_1
            h_1x = get_h_1i(E_1, phi_1, delta_h, delta)
            h_2x = get_h_2i(E_1, phi_2)
            E_0x = get_E_0i(h_1x, h_2x)
            X_ix = get_X_i(h_2x, beta, mu_1, omega, R, theta_p, c_1, p_1, delta)

            P_ix_ = [[0.0692, 0.0723, 0.0576, 0.0714]]

            P_ix = get_P_ix(mu_1, omega, R, theta_p, B, delta, lamda, P_ix_, h_2x)

            theta_p_ = [[0.5453, 0.5165, 0.4937, 0.5246]]
            phi_p = get_phi_pi(phi_k, theta_p, theta_p_)
            h_pix = get_h_pix(delta, E_1, phi_p, delta_h, theta_p_)

            ########### ДЛЯ Е_2
            h_1y = get_h_1i(E_2, phi_1, delta_h, delta)
            h_2y = get_h_2i(E_2, phi_2)
            E_0y = get_E_0i(h_1y, h_2y)
            X_iy = get_X_i(h_2y, beta, mu_1, omega, R, theta_p, c_1, p_1, delta)

            P_iy_ = [[0.0675, 0.0721, 0.0559, 0.0709]]

            P_iy = get_P_ix(mu_1, omega, R, theta_p, B, delta, lamda, P_iy_, h_2y)

            theta_p_ = [[0.5453, 0.5165, 0.4937, 0.5246]]
            phi_p = get_phi_pi(phi_k, theta_p, theta_p_)
            h_piy = get_h_pix(delta, E_2, phi_p, delta_h, theta_p_)

            C_i = get_C_i(P_iy, P_ix, h_piy, h_pix)
            C = 0.5 * (C_i[0][0] + C_i[0][1] + C_i[0][2] + C_i[0][3])

            C_x = get_C_x(C_i, phi_p)
            C_y = get_C_y(C_i, phi_p)

            mu_max = [[0.00868, 0.011, 0.0109, 0.00834]]
            mu_avg = get_mu_avg(mu_1, mu_max)

            h_p_ = get_h_p_(delta, E, phi_p, delta_h, theta_p_)

            KD_i = get_KD_i(mu_avg, h_p_)
            KD = 0.5 * (KD_i[0][0] + KD_i[0][1] + KD_i[0][2] + KD_i[0][3])

            KDX = get_C_x(KD_i, phi_p)
            KDY = get_C_y(KD_i, phi_p)

            K = KD * R ** 3 * theta_p ** 3 * B * (1 - 0.31 * lamda * th(math.pi / lamda)) / delta ** 3
            K_x = KDX * R ** 3 * theta_p ** 3 * B * (1 - 0.31 * lamda * th(math.pi / lamda)) / delta ** 3
            K_y = KDY * R ** 3 * theta_p ** 3 * B * (1 - 0.31 * lamda * th(math.pi / lamda)) / delta ** 3

            table_list1.append([E, theta_e_, P_y, N_p, Q_n, t_max, h_min, S_k, C, C_x, C_y, K, K_x, K_y])

        df1 = pd.DataFrame(
            data=table_list1,  # данные
            columns=['E', 'theta_e', 'P_y', 'N_p', 'Q_n', 't_max', 'h_min', 'S_k', 'C', 'C_x', 'C_y', 'K', 'K_x', 'K_y']
            # имена столбцов
        )

        print(df1)
        pass

    def packer(self):
        self.calc_x()














