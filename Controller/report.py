from docx import Document
from docx.shared import Inches, RGBColor
#from PIL import Image, ImageTk
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

class Report:

    def __init__(self, enter):
        self.enter = enter
        self.z_1 = str(enter.get('z_1'))
        self.z_2 = str(enter.get('z_2'))
        self.m = str(enter.get('m'))
        self.betta = str(enter.get('betta'))
        self.norm_kont = str(enter.get('Нормальный исходный контур'))
        self.alfa = str(enter.get('alfa'))
        self.h_a_zv = str(enter.get('h_a_zv'))
        self.rho_f_zv = str(enter.get('h_a_zv'))
        self.c_zv = str(enter.get('c_zv'))
        self.b_1 = str(enter.get('b_1'))
        self.b_2 = str(enter.get('b_2'))
        self.x_1 = str(enter.get('x_1'))
        self.x_2 = str(enter.get('x_2'))


        self.a_w = str(enter.get('a_w'))
        self.d_1 = str(enter.get('d_1'))
        self.d_2 = str(enter.get('d_2'))
        self.d_a_1 = str(enter.get('d_a_1'))
        self.d_a_2 = str(enter.get('d_a_2'))
        self.d_f_1 = str(enter.get('d_f_1'))
        self.d_f_2 = str(enter.get('d_f_2'))
        self.d_w_1 = str(enter.get('d_w_1'))
        self.d_w_2 = str(enter.get('d_w_2'))
        self.d_b_1 = str(enter.get('d_b_1'))
        self.d_b_2 = str(enter.get('d_b_2'))
        self.alfa_t_w = str(enter.get('alfa_t_w'))


        self.s_c_1_ = str(enter.get('s_c_1_'))
        self.s_c_2_ = str(enter.get('s_c_2_'))
        self.h_c_1_ = str(enter.get('h_c_1_'))
        self.h_c_2_ = str(enter.get('h_c_2_'))

        self.rho_s_1 = str(enter.get('rho_s_1'))
        self.rho_s_2 = str(enter.get('rho_s_2'))


        self.rho_p_1 = str(enter.get('rho_p_1'))
        self.rho_p_2 = str(enter.get('rho_p_2'))

        self.z_w_r_1 = str(enter.get('z_w_r_1'))
        self.z_w_r_2 = str(enter.get('z_w_r_2'))

        self.W_1 = str(enter.get('W_1'))
        self.W_2 = str(enter.get('W_2'))

        self.rho_w_1 = str(enter.get('rho_w_1'))
        self.rho_w_2 = str(enter.get('rho_w_2'))

        self.rho_a_1 = str(enter.get('rho_a_1'))
        self.rho_a_2 = str(enter.get('rho_a_2'))

        self.D = str(enter.get('D'))
        self.D = str(enter.get('D'))

        self.alfa_D_1 = str(enter.get('alfa_D_1'))
        self.alfa_D_2 = str(enter.get('alfa_D_2'))

        self.d_D_1 = str(enter.get('d_D_1'))
        self.d_D_2 = str(enter.get('d_D_2'))

        self.rho_m_1 = str(enter.get('rho_m_1'))
        self.rho_m_2 = str(enter.get('rho_m_2'))

        self.M_1 = str(enter.get('M_1'))
        self.M_2 = str(enter.get('M_2'))

        self.s_n_1 = str(enter.get('s_n_1'))
        self.s_n_2 = str(enter.get('s_n_2'))

        self.x_min_1 = str(enter.get('x_min_1'))
        self.x_min_2 = str(enter.get('x_min_2'))

        self.rho_l_1 = str(enter.get('rho_l_1'))
        self.rho_l_2 = str(enter.get('rho_l_2'))

        self.s_n_a_1 = str(enter.get('s_n_a_1'))
        self.s_n_a_2 = str(enter.get('s_n_a_2'))

        self.epsilon_alfa = str(enter.get('epsilon_alfa'))
        self.epsilon_gamma = str(enter.get('epsilon_gamma'))

        self.sigma_p_1 = str(enter.get('sigma_p_1'))
        self.sigma_p_2 = str(enter.get('sigma_p_2'))


        self.criterion_rho_s_1 = enter.get('criterion_rho_s_1')
        self.criterion_rho_s_2 = enter.get('criterion_rho_s_2')

        self.criterion_rho_w_1 = enter.get('criterion_rho_w_1')
        self.criterion_rho_w_2 = enter.get('criterion_rho_w_2')

        self.criterion_rho_m_1 = enter.get('criterion_rho_m_1')
        self.criterion_rho_m_2 = enter.get('criterion_rho_m_2')

        self.criterion_d_D_1 = enter.get('criterion_d_D_1')
        self.criterion_d_D_2 = enter.get('criterion_d_D_2')

        self.criterion_df_D_1 = enter.get('criterion_df_D_1')
        self.criterion_df_D_2 = enter.get('criterion_df_D_2')

        self.criterion_x_min_1 = enter.get('criterion_x_min_1')
        self.criterion_x_min_1 = enter.get('criterion_x_min_2')

        self.criterion_rho_l_1 = enter.get('criterion_rho_l_1')
        self.criterion_rho_l_2 = enter.get('criterion_rho_l_2')
        self.criterion_rho_l_1_inter = enter.get('criterion_rho_l_1_inter')
        self.criterion_rho_l_2_inter = enter.get('criterion_rho_l_2_inter')

        self.criterion_s_n_a_1 = enter.get('criterion_s_n_a_1')
        self.criterion_s_n_a_2 = enter.get('criterion_s_n_a_2')

        self.N_vh = str(enter.get('N_vh'))
        self.n_vh = str(enter.get('n_vh'))
        self.n_vih = str(enter.get('n_vih'))
        self.a_w = str(enter.get('a_w'))
        self.m = str(enter.get('m'))
        self.t = str(enter.get('t'))
        self.marka = str(enter.get('marka'))
        self.mark_mat = str(enter.get('mark_mat'))
        self.IS_KON = str(enter.get('IS_KON'))

        self.alfa = str(enter.get('alfa'))
        self.a = str(enter.get('a'))
        self.DOP_NA_NAPRAV_ZUB = str(enter.get('DOP_NA_NAPRAV_ZUB'))
        self.F_betta = str(enter.get('F_betta'))

        self.DOP_NA_PARALLEL = str(enter.get('DOP_NA_PARALLEL'))
        self.fx = str(enter.get('fx'))
        self.fy = str(enter.get('fy'))
        self.fx_fy = str(enter.get('fx_fy'))


        self.Predel_otklon_shaga = str(enter.get('Predel_otklon_shaga'))
        self.f_p_b = str(enter.get('f_p_b'))
        self.max_delta = str(enter.get('max_delta'))
        self.min_delta = str(enter.get('min_delta'))

        self.d_max_d_min = str(enter.get('d_max_d_min'))
        self.delta = str(enter.get('delta'))
        self.h_a_shtr = str(enter.get('h_a_shtr'))
        self.c_shtr = str(enter.get('c_shtr'))

        self.h_d_shtr = str(enter.get('h_d_shtr'))
        self.b_w_shtr = str(enter.get('b_w_shtr'))
        self.u = str(enter.get('u'))
        self.T_vh = str(enter.get('T_vh'))

        self.u_ut = str(enter.get('u_ut'))
        self.n_vih_ut = str(enter.get('n_vih_ut'))
        self.betta = str(enter.get('betta'))
        self.m_t = str(enter.get('m_t'))

        self.t_t = str(enter.get('t_t'))
        self.alfa_t = str(enter.get('m_t'))
        self.alfa_t_w = str(enter.get('alfa_t_w'))
        self.betta_b = str(enter.get('betta_b'))

        self.d_w_1 = str(enter.get('d_w_1'))
        self.d_w_2 = str(enter.get('d_w_2'))
        self.b_w_shtr = str(enter.get('b_w_shtr'))

        self.D_e_1 = str(enter.get('D_e_1'))
        self.D_e_2 = str(enter.get('D_e_2'))

        self.D_i_1 = str(enter.get('D_i_1'))
        self.D_i_2 = str(enter.get('D_i_2'))

        self.d_b_1 = str(enter.get('d_b_1'))
        self.d_b_2 = str(enter.get('d_b_2'))

        self.a_w = str(enter.get('a_w'))

        self.d_a_shtr_1 = str(enter.get('d_a_shtr_1'))
        self.d_a_shtr_2 = str(enter.get('d_a_shtr_2'))

        self.alfa_a_1 = str(enter.get('alfa_a_1'))
        self.alfa_a_2 = str(enter.get('alfa_a_2'))

        self.ksi_a = str(enter.get('ksi_a'))
        self.W_t_1 = str(enter.get('W_t_1'))

        self.K_p = str(enter.get('K_p'))
        self.K_I = str(enter.get('K_I'))

        self.K_pol = str(enter.get('K_pol'))
        self.K_e = str(enter.get('K_e'))

        self.L_k = str(enter.get('L_k'))
        self.L_sh = str(enter.get('L_sh'))
        self.C = str(enter.get('C'))

        self.K_1 = str(enter.get('K_1'))
        self.f_m = str(enter.get('f_m'))


        self.d_m = str(enter.get('d_m'))
        self.K_sh = str(enter.get('K_sh'))

        self.gamma_1_shtr = str(enter.get('gamma_1_shtr'))
        self.gamma_2_shtr = str(enter.get('gamma_2_shtr'))

        self.gamma_1 = str(enter.get('gamma_1'))
        self.gamma_2 = str(enter.get('gamma_2'))
        self.gamma_0 = str(enter.get('gamma_0'))

        self.d_vn = str(enter.get('d_vn'))
        self.lambda_b_w = str(enter.get('lambda_b_w'))

        self.H = str(enter.get('H'))
        self.ksi = str(enter.get('ksi'))

        self.d_H_gamma = str(enter.get('d_H_gamma'))
        self.K_H_betta = str(enter.get('K_H_betta'))
        self.K_F_betta = str(enter.get('K_F_betta'))

        self.V_okr = str(enter.get('V_okr'))
        self.f_f = str(enter.get('f_f'))

        self.j = str(enter.get('j'))
        self.delta = str(enter.get('delta'))

        self.W_t_din = str(enter.get('W_t_din'))
        self.W_h_t = str(enter.get('W_h_t'))

        self.W_f_t = str(enter.get('W_f_t'))
        self.k_t = str(enter.get('k_t'))

        self.A_betta = str(enter.get('A_betta'))
        self.sigma_H = str(enter.get('sigma_H'))

        self.V_summ = str(enter.get('V_summ'))
        self.HB_p = str(enter.get('HB_p'))

        self.sigma_H_lim = str(enter.get('sigma_H_lim'))
        self.S_H_W = str(enter.get('S_H_W'))

        self.A_fi = str(enter.get('A_fi'))
        self.HB_c = str(enter.get('HB_c'))

        self.sigma_H_gl_lim = str(enter.get('sigma_H_gl_lim'))
        self.S_H_gl = str(enter.get('S_H_gl'))
        self.Y_betta = str(enter.get('Y_betta'))

        self.z_pr_1 = str(enter.get('z_pr_1'))
        self.z_pr_2 = str(enter.get('z_pr_2'))

        self.Y_1 = str(enter.get('Y_1'))
        self.Y_2 = str(enter.get('Y_2'))

        self.sigma_F_1 = str(enter.get('sigma_F_1'))
        self.sigma_F_2 = str(enter.get('sigma_F_2'))
        self.d_m = str(enter.get('d_m'))

        self.k_upr = str(enter.get('k_upr'))
        self.gamma = str(enter.get('gamma'))

        self.k_x_F_1 = str(enter.get('k_x_F_1'))
        self.k_x_F_2 = str(enter.get('k_x_F_2'))

        self.sigma_vr = str(enter.get('sigma_vr'))
        self.sigma_F_lim = str(enter.get('sigma_F_lim'))

        self.S_F_1 = str(enter.get('S_F_1'))
        self.S_F_2 = str(enter.get('S_F_2'))

        self.S_H_W = str(enter.get('S_H_W'))
        self.S_H_GL = str(enter.get('S_H_GL'))

        self.S_F = str(enter.get('S_F'))
        self.alfa_d = str(enter.get('alfa_d'))

        self.alfa_t_d = str(enter.get('alfa_t_d'))
        self.P_okr = str(enter.get('P_okr'))

        self.P_r = str(enter.get('P_r'))
        self.betta_t_d = str(enter.get('betta_t_d'))

        self.P_s = str(enter.get('P_s'))
        self.P_p = str(enter.get('P_p'))

        self.omega_1 = str(enter.get('omega_1'))
        self.omega_2 = str(enter.get('omega_2'))

        self.u_1 = str(enter.get('u_1'))
        self.u_2 = str(enter.get('u_2'))

        self.U_summ = str(enter.get('U_summ'))
        self.f= str(enter.get('f'))

        self.alfa = str(enter.get('alfa'))
        self.V_okr = str(enter.get('V_okr'))

        self.K = str(enter.get('K'))
        self.rho_z = str(enter.get('rho_z'))
        self.nu = str(enter.get('nu'))

        self.eta_v = str(enter.get('eta_v'))
        self.eta_z = str(enter.get('eta_z'))

        self.z_summ = str(enter.get('z_summ'))
        self.psi_p = str(enter.get('psi_p'))

        self.psi_3 = str(enter.get('psi_3'))
        self.eta_m = str(enter.get('eta_m'))
        self.d_t = str(enter.get('d_t'))

        self.gamma = str(enter.get('gamma'))
        self.c_m = str(enter.get('c_m'))

        self.G_zac = str(enter.get('G_zac'))


















    def set_cell_color(self, cell, color):
        self.cell_xml_element = cell._tc
        self.table_cell_properties = self.cell_xml_element.get_or_add_tcPr()
        self.shade_obj = OxmlElement('w:shd')
        self.shade_obj.set(qn('w:fill'), color)
        self.table_cell_properties.append(self.shade_obj)



    def reporter(self):
        document = Document()
        document.add_heading('Расчет эвольвентного зацепления', 0)
        document.add_page_break()
        p = document.add_paragraph()
        text_1 = p.add_run('Таблица 1 - Исходные данные')
        # text_1.font.color.rgb = RGBColor(255,9,0)


        table = document.add_table(rows = 42, cols = 3)
        table.style = 'Table Grid'

        table.cell(0,0).text = 'Наименование и значение параметра'
        table.cell(0,1).text = 'Ведущее'
        table.cell(0,2).text = 'Ведомое'

        table.cell(1,0).text = 'Число зубьев'
        table.cell(1,1).text = self.z_1
        table.cell(1,2).text = self.z_2

        table.cell(2,0).text = 'Модуль'
        table.cell(2,1).text = self.m
        table.cell(2,2).text = self.m

        table.cell(3,0).text = 'Угол наклона зуба на делительном цилиндре'
        table.cell(3,1).text = self.betta
        table.cell(3,2).text = self.betta


        table.cell(4,0).text = 'Нормальный исходный контур'
        table.cell(4,1).text = self.norm_kont
        table.cell(4,2).text = self.norm_kont

        table.cell(5,0).text = 'Угол профиля исходного контура'
        table.cell(5,1).text = self.alfa
        table.cell(5,2).text = self.alfa

        table.cell(6,0).text = 'Коэффициент высоты головки зуба'
        table.cell(6,1).text = self.h_a_zv
        table.cell(6,2).text = self.h_a_zv

        table.cell(7,0).text = 'Коэффициент радиального зазора исходного контура'
        table.cell(7,1).text = self.c_zv
        table.cell(7,2).text = self.c_zv

        table.cell(8,0).text = 'Коэффициент радиуса кривизны переходной кривой в граничной точке профиля зуба исходного контура'
        table.cell(8,1).text = self.rho_f_zv
        table.cell(8,2).text = self.rho_f_zv


        table.cell(9,0).text = 'Ширина зубчатого венца'
        table.cell(9,1).text = self.b_1
        table.cell(9,2).text = self.b_2


        table.cell(10,0).text = 'Коэффициент смещения исходного контура'
        table.cell(10,1).text = self.x_1
        table.cell(10,2).text = self.x_2

        table.cell(11,0).text = 'Степень точности'
        table.cell(11,1).text = 'Степень точности'
        table.cell(11,2).text = 'Степень точности'


        table.cell(12,0).text = 'Определяемые параметры'

        table.cell(13,0).text = 'Межосевое расстояние'
        table.cell(13,1).text = self.a_w
        table.cell(13,2).text = self.a_w

        table.cell(14,0).text = 'Делительный диаметр'
        table.cell(14,1).text = self.d_1
        table.cell(14,2).text = self.d_2

        table.cell(15, 0).text = 'Диаметр вершин зубьев'
        table.cell(15, 1).text = self.d_a_1
        table.cell(15, 2).text = self.d_a_2
        self.set_cell_color(table.cell(15, 2),'f90a0a')

        table.cell(16, 0).text = 'Диаметр впадин зубьев'
        table.cell(16, 1).text = self.d_f_1
        table.cell(16, 2).text = self.d_f_2

        table.cell(17, 0).text = 'Начальный диаметр'
        table.cell(17, 1).text = self.d_w_1
        table.cell(17, 2).text = self.d_w_2

        table.cell(18, 0).text = 'Основной диаметр'
        table.cell(18, 1).text = self.d_b_1
        table.cell(18, 2).text = self.d_b_2

        table.cell(19, 0).text = 'Угол зацепления'
        table.cell(19, 1).text = self.alfa_t_w
        table.cell(19, 2).text = self.alfa_t_w

        table.cell(20, 0).text = 'Контролируемые и измерительные параметры'

        table.cell(21, 0).text = 'Постоянная хорда'
        table.cell(21, 1).text = self.s_c_1_
        table.cell(21, 2).text = self.s_c_1_

        table.cell(22, 0).text = 'Высота до постоянной хорды'
        table.cell(22, 1).text = self.h_c_1_
        table.cell(22, 2).text = self.h_c_2_

        table.cell(23, 0).text = 'Радиус кривизны разноименных профилей зуба в точках, определяющих постоянную хорду'
        table.cell(23, 1).text = self.rho_s_1
        table.cell(23, 2).text = self.rho_s_2

        # table.cell(24, 0).text = 'Радиус кривизны активного профиля зуба в нижней точке'
        # table.cell(24, 1).text = self.rho_p_1
        # table.cell(24, 2).text = self.rho_p_2

        table.cell(24, 0).text = 'Условие'
        table.cell(24, 1).text = str(self.criterion_rho_s_1.get('condition'))
        table.cell(24, 2).text = str(self.criterion_rho_s_1.get('condition'))

        table.cell(25, 0).text = 'Число зубьев в длине общей нормали'
        table.cell(25, 1).text = self.z_w_r_1
        table.cell(25, 2).text = self.z_w_r_2

        table.cell(26, 0).text = 'Длина общей нормали'
        table.cell(26, 1).text = self.W_1
        table.cell(26, 2).text = self.W_2

        table.cell(27, 0).text = 'Радиус кривизны разноименных профилей зубьев в точках, определяющих длину общей нормали'
        table.cell(27, 1).text = self.rho_w_1
        table.cell(27, 2).text = self.rho_w_2

        table.cell(28,0).text = 'Радиус кривизны профиля в точке на окружности вершин'
        table.cell(28, 1).text = self.rho_a_1
        table.cell(28, 2).text = self.rho_a_2

        table.cell(29, 0).text = 'Диаметр измерительного ролика'
        table.cell(29, 1).text = self.D
        table.cell(29, 2).text = self.D

        table.cell(30, 0).text = 'Угол профиля на окружности, проходящей через центр ролика'
        table.cell(30, 1).text = self.alfa_D_1
        table.cell(30, 2).text = self.alfa_D_2

        table.cell(31, 0).text = 'Диаметр окружности, проходящей через центр ролика'
        table.cell(31, 1).text = self.d_D_1
        table.cell(31, 2).text = self.d_D_2

        table.cell(32, 0).text = 'Радиус кривизны разноименных профилей зубьев в точках контакта поверхности ролика с главными поверхностями зубьев'
        table.cell(32, 1).text = self.rho_m_1
        table.cell(32, 2).text = self.rho_m_2

        table.cell(33,0).text = 'Размер по роликам'
        table.cell(33, 1).text = self.M_1
        table.cell(33, 2).text = self.M_2


        table.cell(34,0).text = 'Нормальная толщина зуба по делительной окружности'
        table.cell(34, 1).text = self.s_n_1
        table.cell(34, 2).text = self.s_n_1

        table.cell(35, 0).text = 'Проверка качества зацепления по геометрическим показателям'

        table.cell(36, 0).text = 'Коэффициент наименьшего смещения'
        table.cell(36, 1).text = self.x_min_1
        table.cell(36, 2).text = self.x_min_2

        table.cell(37, 0).text = 'Радиус кривизны в граничной точке профиля зуба'
        table.cell(37, 1).text = self.rho_l_1
        table.cell(37, 2).text = self.rho_l_2

        table.cell(38, 0).text = 'Нормальная толщина зуба на поверхности вершин'
        table.cell(38, 1).text = self.s_n_a_1
        table.cell(38, 2).text = self.s_n_a_2

        table.cell(39, 0).text = 'Удельное скольжение профилей зубьев в нижних точках активных профилей зубьев'
        table.cell(39, 1).text = self.sigma_p_1
        table.cell(39, 2).text = self.sigma_p_2

        table.cell(40, 0).text = 'Коэффициент торцового перекрытия'
        table.cell(40, 1).text = self.epsilon_alfa
        table.cell(40, 2).text = self.epsilon_alfa

        table.cell(41, 0).text = 'Коэффициент перекрытия'
        table.cell(41, 1).text = self.epsilon_gamma
        table.cell(41, 2).text = self.epsilon_gamma

        print('Я начал')
        p_1 = document.add_paragraph()
        text_1 = p_1.add_run('Таблица 2 - Расчет на прочность зубчатой передачи')

        table_1 = document.add_table(rows=111, cols=3)
        table_1.style = 'Table Grid'
        table_1.cell(0, 0).text = 'Мощность электродвигателя'
        table_1.cell(0, 1).text = self.N_vh
        table_1.cell(0, 2).text = self.N_vh

        table_1.cell(1, 0).text = 'Частота вращения'
        table_1.cell(1, 1).text = self.n_vh
        table_1.cell(1, 2).text = self.n_vih

        table_1.cell(2, 0).text = 'Межосевое расстояние'
        table_1.cell(2, 1).text = self.a_w
        table_1.cell(2, 2).text = self.a_w

        table_1.cell(3, 0).text = 'Число зубьев'
        table_1.cell(3, 1).text = self.z_1
        table_1.cell(3, 2).text = self.z_2

        table_1.cell(4, 0).text = 'Модуль зуба'
        table_1.cell(4, 1).text = self.m
        table_1.cell(4, 2).text = self.m

        table_1.cell(5, 0).text = 'Рабочая ширина полушеврона'
        table_1.cell(5, 1).text = self.b_w_shtr
        table_1.cell(5, 2).text = self.b_w_shtr

        table_1.cell(6, 0).text = 'Расстояние между серединами подшипников'
        table_1.cell(6, 1).text = self.L_k
        table_1.cell(6, 2).text = self.L_sh

        table_1.cell(7, 0).text = 'Рабочая ширина полушеврона'
        table_1.cell(7, 1).text = self.b_w_shtr
        table_1.cell(7, 2).text = self.b_w_shtr

        table_1.cell(8, 0).text = 'Температура смазки, вприскиваемого на зубчатое зацепление'
        table_1.cell(8, 1).text = self.t
        table_1.cell(8, 2).text = self.t

        table_1.cell(9, 0).text = 'Марка смазки'
        table_1.cell(9, 1).text = self.marka
        table_1.cell(9, 2).text = self.marka

        table_1.cell(10, 0).text = 'Исходный контур'
        table_1.cell(10, 1).text = self.IS_KON
        table_1.cell(10, 2).text = self.IS_KON

        table_1.cell(11, 0).text = 'Угол зацепления'
        table_1.cell(11, 1).text = self.alfa
        table_1.cell(11, 2).text = self.alfa

        table_1.cell(12, 0).text = 'ГОСТ на Допуск направления зуба'
        table_1.cell(12, 1).text = self.DOP_NA_NAPRAV_ZUB
        table_1.cell(12, 2).text = self.DOP_NA_NAPRAV_ZUB
        #
        table_1.cell(13, 0).text = 'Допуск на направление зуба'
        table_1.cell(13, 1).text = self.F_betta
        table_1.cell(13, 2).text = self.F_betta

        # table_1.cell(14, 0).text = 'ГОСТ на Допуск параллельность зуба'
        # table_1.cell(14, 1).text = self.DOP_NA_PARALLEL
        # table_1.cell(14, 2).text = self.DOP_NA_PARALLEL

        table_1.cell(15, 0).text = 'Допуск на параллельность зуба'
        table_1.cell(15, 1).text = self.fx
        table_1.cell(15, 2).text = self.fy

        table_1.cell(16, 0).text = 'Отношение допуска параллельности на перекос зуба'
        table_1.cell(16, 1).text = self.fx_fy
        table_1.cell(16, 2).text = self.fx_fy

        # table_1.cell(17, 0).text = 'Допуск на предельное отношение шага'
        # table_1.cell(17, 1).text = self.Predel_otklon_shaga
        # table_1.cell(17, 2).text = self.Predel_otklon_shaga
        #
        # table_1.cell(18, 0).text = 'Предельные отклонения шага зацепления'
        # table_1.cell(18, 1).text = self.f_p_b
        # table_1.cell(18, 2).text = self.f_p_b
        #
        table_1.cell(19, 0).text = 'Максимальный зазор в подшипнике'
        table_1.cell(19, 1).text = self.max_delta
        table_1.cell(19, 2).text = self.max_delta

        table_1.cell(20, 0).text = 'Минимальный зазор в подшипнике'
        table_1.cell(20, 1).text = self.min_delta
        table_1.cell(20, 2).text = self.min_delta

        table_1.cell(21, 0).text = 'Разность между максимальным и минимальным зазором в подшипнике'
        table_1.cell(21, 1).text = self.d_max_d_min
        table_1.cell(21, 2).text = self.d_max_d_min

        table_1.cell(22, 0).text = 'Глубина азотирования'
        table_1.cell(22, 1).text = self.delta
        table_1.cell(22, 2).text = self.delta

        table_1.cell(23, 0).text = 'Коэффициент высоты головки зуба'
        table_1.cell(23, 1).text = self.h_a_shtr
        table_1.cell(23, 2).text = self.h_a_shtr

        table_1.cell(24, 0).text = 'Коэффициент радиального зазора'
        table_1.cell(24, 1).text = self.c_shtr
        table_1.cell(24, 2).text = self.c_shtr

        table_1.cell(25, 0).text = 'Коэффициент высоты модификации'
        table_1.cell(25, 1).text = self.h_d_shtr
        table_1.cell(25, 2).text = self.h_d_shtr

        table_1.cell(26, 0).text = 'Рабочая ширина полушеврона без скоса на зубьяхаксимальный зазор в подшипнике'
        table_1.cell(26, 1).text = self.b_w_shtr
        table_1.cell(26, 2).text = self.b_w_shtr

        table_1.cell(27, 0).text = 'Передаточное число'
        table_1.cell(27, 1).text = self.u
        table_1.cell(27, 2).text = self.u

        table_1.cell(28, 0).text = 'Крутящий момент'
        table_1.cell(28, 1).text = self.T_vh
        table_1.cell(28, 2).text = self.T_vh

        table_1.cell(29, 0).text = 'Уточненное передаточное число'
        table_1.cell(29, 1).text = self.u_ut
        table_1.cell(29, 2).text = self.u_ut

        table_1.cell(30, 0).text = 'Уточненная частота вращения на выходе'
        table_1.cell(30, 1).text = self.n_vih_ut
        table_1.cell(30, 2).text = self.n_vih_ut

        table_1.cell(31, 0).text = 'Угол наклона зуба'
        table_1.cell(31, 1).text = self.betta
        table_1.cell(31, 2).text = self.betta

        table_1.cell(32, 0).text = 'Торцовый модуль'
        table_1.cell(32, 1).text = self.m_t
        table_1.cell(32, 2).text = self.m_t

        table_1.cell(33, 0).text = 'Торцовый шаг'
        table_1.cell(33, 1).text = self.t_t
        table_1.cell(33, 2).text = self.t_t

        table_1.cell(34, 0).text = 'Угол профиля в торцовом сечении'
        table_1.cell(34, 1).text = self.alfa_t
        table_1.cell(34, 2).text = self.alfa_t

        table_1.cell(35, 0).text = 'Угл наклона зуба на основном цилиндре'
        table_1.cell(35, 1).text = self.betta_b
        table_1.cell(35, 2).text = self.betta_b

        table_1.cell(36, 0).text = 'Диаметр делительной окружности'
        table_1.cell(36, 1).text = self.d_w_1
        table_1.cell(36, 2).text = self.d_w_2

        table_1.cell(37, 0).text = 'Диаметр окружности выступов'
        table_1.cell(37, 1).text = self.D_e_1
        table_1.cell(37, 2).text = self.D_e_2

        table_1.cell(38, 0).text = 'Диаметр окружности впадин'
        table_1.cell(38, 1).text = self.D_i_1
        table_1.cell(38, 2).text = self.D_i_2

        table_1.cell(39, 0).text = 'Диаметр основной окружности'
        table_1.cell(39, 1).text = self.d_b_1
        table_1.cell(39, 2).text = self.d_b_2

        table_1.cell(40, 0).text = 'Межосевое расстояние'
        table_1.cell(40, 1).text = self.a_w
        table_1.cell(40, 2).text = self.a_w

        table_1.cell(41, 0).text = 'Диаметр окружности модификации'
        table_1.cell(41, 1).text = self.d_a_shtr_1
        table_1.cell(41, 2).text = self.d_a_shtr_2

        table_1.cell(42, 0).text = 'Угол профиля по диаметру окружности модификации'
        table_1.cell(42, 1).text = self.alfa_a_1
        table_1.cell(42, 2).text = self.alfa_a_2

        table_1.cell(43, 0).text = 'Коэффициент торцового перекрытия'
        table_1.cell(43, 1).text = self.ksi_a
        table_1.cell(43, 2).text = self.ksi_a

        table_1.cell(44, 0).text = 'Номинальня окружная линейная нагрузка'
        table_1.cell(44, 1).text = self.W_t_1
        table_1.cell(44, 2).text = self.W_t_1

        table_1.cell(45, 0).text = 'Коэффициент, учитывающий неравномерность распределения мощности'
        table_1.cell(45, 1).text = self.K_p
        table_1.cell(45, 2).text = self.K_p

        table_1.cell(46, 0).text = 'Коэффициент, учитывающий динамическую нагрузку от двигателя'
        table_1.cell(46, 1).text = self.K_I
        table_1.cell(46, 2).text = self.K_I

        table_1.cell(47, 0).text = 'Коэффициент, учитывающий концентрацию нагрузки в полюсе зацепления'
        table_1.cell(47, 1).text = self.K_pol
        table_1.cell(47, 2).text = self.K_pol

        table_1.cell(48, 0).text = 'Коэффициент, учитывающий неравномерность распределения нагрузки вследствие действия осевой силы'
        table_1.cell(48, 1).text = self.K_sh
        table_1.cell(49, 2).text = self.K_sh

        table_1.cell(49, 0).text = 'Угол, обусловленный неточностью расточки постелей под подшипники'
        table_1.cell(49, 1).text = self.gamma_1_shtr
        table_1.cell(49, 2).text = self.gamma_2_shtr

        table_1.cell(50, 0).text = 'Угол перекрещивания осей шестерни и колеса'
        table_1.cell(50, 1).text = self.gamma_1
        table_1.cell(50, 2).text = self.gamma_1

        table_1.cell(51, 0).text = 'Разность действительных углов в направлении зубьев'
        table_1.cell(51, 1).text = self.gamma_2
        table_1.cell(51, 2).text = self.gamma_2

        table_1.cell(53, 0).text = 'Угол перекрещивания осей'
        table_1.cell(53, 1).text = self.gamma_0
        table_1.cell(53, 2).text = self.gamma_0

        table_1.cell(54, 0).text = 'Жесткость зубьев'
        table_1.cell(54, 1).text = self.C
        table_1.cell(54, 2).text = self.C

        table_1.cell(55, 0).text = 'Диаметр внутренней расточки вал-шестерни'
        table_1.cell(55, 1).text = self.d_vn
        table_1.cell(55, 2).text = self.d_vn

        table_1.cell(56, 0).text = 'Отностиельная ширина шестерни, работающий на изгиб и кручение'
        table_1.cell(56, 1).text = self.lambda_b_w
        table_1.cell(56, 2).text = self.lambda_b_w

        table_1.cell(57, 0).text = 'Максимальная составляющая коэффициента неравномерности от изгиба и кручения'
        table_1.cell(57, 1).text = self.H
        table_1.cell(57, 2).text = self.H

        table_1.cell(58, 0).text = 'Поправочный коэффициент'
        table_1.cell(58, 1).text = self.ksi
        table_1.cell(58, 2).text = self.ksi

        table_1.cell(59, 0).text = 'Составляющая коэффициента неравномерности от перекрещивания осей'
        table_1.cell(59, 1).text = self.d_H_gamma
        table_1.cell(59, 2).text = self.d_H_gamma

        table_1.cell(60, 0).text = 'Коэффициент неравномерности при расчете на контактную прочность'
        table_1.cell(60, 1).text = self.K_H_betta
        table_1.cell(60, 2).text = self.K_H_betta

        table_1.cell(61, 0).text = 'Коэффициент неравномерности при расчете на изломную прочность'
        table_1.cell(61, 1).text = self.K_F_betta
        table_1.cell(61, 2).text = self.K_F_betta

        table_1.cell(62, 0).text = 'Окружная скорость в зацеплении'
        table_1.cell(62, 1).text = self.V_okr
        table_1.cell(62, 2).text = self.V_okr

        table_1.cell(63, 0).text = 'Динамическая нагрузка в зацеплении'
        table_1.cell(63, 1).text = self.W_t_din
        table_1.cell(63, 2).text = self.W_t_din

        table_1.cell(64, 0).text = 'Расчетная линейная нагрузка при определении контактной прочности'
        table_1.cell(64, 1).text = self.W_h_t
        table_1.cell(64, 2).text = self.W_h_t

        table_1.cell(65, 0).text = 'Расчетная линейная нагрузка при определении изломной прочности'
        table_1.cell(65, 1).text = self.W_f_t
        table_1.cell(65, 2).text = self.W_f_t

        table_1.cell(66, 0).text = 'Коэффициент нагрузки'
        table_1.cell(66, 1).text = self.k_t
        table_1.cell(66, 2).text = self.k_t

        table_1.cell(67, 0).text = 'Геометрический параметр'
        table_1.cell(67, 1).text = self.A_betta
        table_1.cell(67, 2).text = self.A_betta

        table_1.cell(68, 0).text = 'Действующее контактное напряжение'
        table_1.cell(68, 1).text = self.sigma_H
        table_1.cell(68, 2).text = self.sigma_H

        table_1.cell(69, 0).text = 'Суммарная скорость качания'
        table_1.cell(69, 1).text = self.V_summ
        table_1.cell(69, 2).text = self.V_summ

        table_1.cell(70, 0).text = 'Предельная контактная усталость'
        table_1.cell(70, 1).text = self.sigma_H_lim
        table_1.cell(70, 2).text = self.sigma_H_lim

        table_1.cell(71, 0).text = 'Запас прочности против контактных разрушения'
        table_1.cell(71, 1).text = self.S_H_W
        table_1.cell(71, 2).text = self.S_H_W

        table_1.cell(72, 0).text = 'Коэффициент'
        table_1.cell(72, 1).text = self.A_fi
        table_1.cell(72, 2).text = self.A_fi

        table_1.cell(73, 0).text = 'Твердость сердцевины'
        table_1.cell(73, 1).text = self.HB_c
        table_1.cell(73, 2).text = self.HB_c

        table_1.cell(74, 0).text = 'Предельное глубинное контактное напряжение'
        table_1.cell(75, 1).text = self.sigma_H_gl_lim
        table_1.cell(75, 2).text = self.sigma_H_gl_lim

        table_1.cell(76, 0).text = 'Запас прочности против глубинных контактных разрушений'
        table_1.cell(76, 1).text = self.S_H_gl
        table_1.cell(76, 2).text = self.S_H_gl

        table_1.cell(77, 0).text = 'Коэффициент, учитывающий наклонное расположение контактных линий'
        table_1.cell(77, 1).text = self.Y_betta
        table_1.cell(77, 2).text = self.Y_betta

        table_1.cell(78, 0).text = 'Приведенное число зубьев'
        table_1.cell(78, 1).text = self.z_pr_1
        table_1.cell(78, 2).text = self.z_pr_2

        table_1.cell(79, 0).text = 'Коэффициент формы зуба'
        table_1.cell(79, 1).text = self.Y_1
        table_1.cell(79, 2).text = self.Y_2

        table_1.cell(80, 0).text = 'Действующее изгибное напряжение'
        table_1.cell(80, 1).text = self.sigma_F_1
        table_1.cell(80, 2).text = self.sigma_F_2

        table_1.cell(81, 0).text = 'Отношение толщины азотированного слоя к модулю'
        table_1.cell(81, 1).text = self.d_m
        table_1.cell(81, 2).text = self.d_m

        table_1.cell(82, 0).text = 'Коэффициент'
        table_1.cell(82, 1).text = self.k_upr
        table_1.cell(82, 2).text = self.k_upr

        table_1.cell(83, 0).text = 'Коэффициент, учитывающий влияние азотированного слоя на прочность'
        table_1.cell(83, 1).text = self.gamma
        table_1.cell(83, 2).text = self.gamma

        table_1.cell(84, 0).text = 'Масштабный фактор'
        table_1.cell(84, 1).text = self.k_x_F_1
        table_1.cell(84, 2).text = self.k_x_F_2

        table_1.cell(85, 0).text = 'Временное, действующее изгибное напряжение'
        table_1.cell(85, 1).text = self.sigma_vr
        table_1.cell(85, 2).text = self.sigma_vr

        table_1.cell(86, 0).text = 'Предельное изгибающее напряжение'
        table_1.cell(86, 1).text = self.sigma_F_lim
        table_1.cell(86, 2).text = self.sigma_F_lim

        table_1.cell(87, 0).text = 'Расчетный запас по изгибной прочности зубьев'
        table_1.cell(87, 1).text = self.S_F_1
        table_1.cell(87, 2).text = self.S_F_2

        # table_1.cell(88, 0).text = 'Допустимы запас прочности против контактных разрушений'
        # table_1.cell(88, 1).text = self.S_H_W
        # table_1.cell(88, 2).text = self.S_H_W
        #
        # table_1.cell(89, 0).text = 'Допустимы запас прочности против глубинных разрушений'
        # table_1.cell(89, 1).text = self.S_H_GL
        # table_1.cell(89, 2).text = self.S_H_GL
        #
        # table_1.cell(90, 0).text = 'Допустимы запас прочности против изгибной разрушений'
        # table_1.cell(90, 1).text = self.S_F
        # table_1.cell(90, 2).text = self.S_F
        #
        # table_1.cell(91, 0).text = 'Угол действия усилия на подшипник'
        # table_1.cell(91, 1).text = self.alfa_t_d
        # table_1.cell(91, 2).text = self.alfa_t_d
        #
        # table_1.cell(92, 0).text = 'Окружное усилие'
        # table_1.cell(92, 1).text = self.P_okr
        # table_1.cell(92, 2).text = self.P_okr
        #
        # table_1.cell(93, 0).text = 'Радиальная сила'
        # table_1.cell(93, 1).text = self.P_r
        # table_1.cell(93, 2).text = self.P_r
        #
        # table_1.cell(94, 0).text = 'Осевая сила'
        # table_1.cell(94, 1).text = self.P_s
        # table_1.cell(94, 2).text = self.P_s
        #
        # table_1.cell(95, 0).text = 'Усилие на подшипники'
        # table_1.cell(95, 1).text = self.P_p
        # table_1.cell(95, 2).text = self.P_p
        #
        # table_1.cell(96, 0).text = 'Циклическая скорость'
        # table_1.cell(96, 1).text = self.omega_1
        # table_1.cell(96, 2).text = self.omega_2
        #
        # table_1.cell(97, 0).text = 'Окружная скорость'
        # table_1.cell(97, 1).text = self.u_1
        # table_1.cell(97, 2).text = self.u_2
        #
        # table_1.cell(98, 0).text = 'Суммарная окружная скорость в зацеплении'
        # table_1.cell(98, 1).text = self.U_summ
        # table_1.cell(98, 2).text = self.U_summ
        #
        # table_1.cell(99, 0).text = 'Коэффициент трения в зубчатой паре'
        # table_1.cell(99, 1).text = self.f
        # table_1.cell(99, 2).text = self.f
        #
        # table_1.cell(100, 0).text = 'Коэффициент при смазке проливанием'
        # table_1.cell(100, 1).text = self.alfa
        # table_1.cell(100, 2).text = self.alfa
        #
        # table_1.cell(101, 0).text = 'Коэффициент, учитывающий высотную коррекцию'
        # table_1.cell(101, 1).text = self.K
        # table_1.cell(101, 2).text = self.K
        #
        # table_1.cell(102, 0).text = 'Плотность смазки'
        # table_1.cell(102, 1).text = self.rho_z
        # table_1.cell(102, 2).text = self.rho_z
        #
        # table_1.cell(103, 0).text = 'Кинематическая вязкость масла'
        # table_1.cell(103, 1).text = self.nu
        # table_1.cell(103, 2).text = self.nu
        #
        # table_1.cell(104, 0).text = 'Эта В'
        # table_1.cell(104, 1).text = self.eta_v
        # table_1.cell(104, 2).text = self.eta_v
        #
        # table_1.cell(105, 0).text = 'Для цилиндрических зубчатых передач некорригированных и с высотной коррекцией'
        # table_1.cell(105, 1).text = self.eta_z
        # table_1.cell(105, 2).text = self.eta_z
        #
        # table_1.cell(105, 0).text = 'Суммарное количество зубьев'
        # table_1.cell(105, 1).text = self.z_summ
        # table_1.cell(105, 2).text = self.z_summ
        #
        # table_1.cell(106, 0).text = 'Коэффициент потерь'
        # table_1.cell(106, 1).text = self.psi_p
        # table_1.cell(106, 2).text = self.psi_p
        #
        # table_1.cell(106, 0).text = 'Коэффициент'
        # table_1.cell(106, 1).text = self.eta_m
        # table_1.cell(106, 2).text = self.eta_m
        #
        # table_1.cell(107, 0).text = 'Повышение температуры масла при циркуляционной смазке'
        # table_1.cell(107, 1).text = self.d_t
        # table_1.cell(107, 2).text = self.d_t
        #
        # table_1.cell(108, 0).text = 'Удельный вес масла'
        # table_1.cell(108, 1).text = self.gamma
        # table_1.cell(108, 2).text = self.gamma
        #
        # table_1.cell(109, 0).text = 'Удельная теплоемкость масла'
        # table_1.cell(109, 1).text = self.c_m
        # table_1.cell(109, 2).text = self.c_m
        #
        # table_1.cell(110, 0).text = 'Количество смазки, необходимое для отвода тепла'
        # table_1.cell(110, 1).text = self.G_zac
        # table_1.cell(110, 2).text = self.G_zac
        print('Я закончил')
        document.save('Расчет эвольвентного зацепления.docx')
























