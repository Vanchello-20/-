import tkinter as tk
from tkinter import messagebox, PhotoImage
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Выбор количества мостиков")
        self.attributes('-fullscreen', False)

        self.create_widgets()

    def create_widgets(self):
        message = tk.Label(self, text="Выберите количество мостиков:", font=("Arial", 14))
        message.pack(pady=10)

        self.bridges_var = tk.StringVar(self)
        self.bridges_var.set('1 "мостик" (5 элементов)')
        options = ['1 "мостик" (5 элементов)', '2 "мостика" (8 элементов)']

        dropdown = tk.OptionMenu(self, self.bridges_var, *options)
        dropdown.pack(pady=10)

        next_button = tk.Button(self, text="Далее", command=self.open_elements_input_window)
        next_button.pack(pady=20)

    def open_elements_input_window(self):
        if self.bridges_var.get() == '1 "мостик" (5 элементов)':
            n_elements = 5
            image_file = "Pictures/1.png"
        else:
            n_elements = 8
            image_file = "Pictures/2.png"

        ElementsInputWindow(n_elements, image_file)


def calculate_system_reliability(probabilities):
    if len(probabilities) == 5:
        p1 = probabilities[0]
        p2 = probabilities[1]
        p3 = probabilities[2]
        p4 = probabilities[3]
        p5 = probabilities[4]
        p1_2 = p1 * p2
        p3_4 = p3 * p4
        p1_5_4 = p1 * p5 * p4
        p3_5_2 = p3 * p5 * p2
        max_trace = float(max(p1_2, p3_4, p1_5_4, p3_5_2))
        if max_trace == p1_2:
            line = "1-2"
        elif max_trace == p3_4:
            line = "3-4"
        elif max_trace == p1_5_4:
            line = "1-5-4"
        else:
            line = "3-5-2"
        system_probability = p5 * (1 - (1 - p1) * (1 - p3)) * (1 - (1 - p2) * (1 - p4)) + (1 - p5) * (
                1 - (1 - p1 * p2) * (1 - p3 * p4))
        system_probability = round(system_probability, 4)
    else:
        p1 = probabilities[0]
        p2 = probabilities[1]
        p3 = probabilities[2]
        p4 = probabilities[3]
        p5 = probabilities[4]
        p6 = probabilities[5]
        p7 = probabilities[6]
        p8 = probabilities[7]
        q1, q2, q3, q4, q5, q6, q7, q8 = 1 - p1, 1 - p2, 1 - p3, 1 - p4, 1 - p5, 1 - p6, 1 - p7, 1 - p8
        p1_2_7 = p1 * p2 * p7
        p1_2_6_8 = p1 * p2 * p8 * p6
        p1_5_4_8 = p1 * p5 * p4 * p8
        p1_5_4_6_7 = p1 * p5 * p4 * p6 * p7
        p3_4_8 = p3 * p4 * p8
        p3_4_6_7 = p3 * p4 * p6 * p7
        p3_5_2_7 = p3 * p5 * p2 * p7
        p3_5_2_6_8 = p3 * p5 * p2 * p8 * p6
        qq1 = 1 - p1_2_7
        qq2 = 1 - p1_2_6_8
        qq3 = 1 - p1_5_4_8
        qq4 = 1 - p1_5_4_6_7
        qq5 = 1 - p3_4_8
        qq6 = 1 - p3_4_6_7
        qq7 = 1 - p3_5_2_7
        qq8 = 1 - p3_5_2_6_8
        prom1 = p5 * p6 * ((1 - q1 * q2) * (1 - q3 * q4) * (1 - q7 * q8))
        prom2 = q5 * q6 * (1 - q1 * q2) * (1 - (1 - p3 * p7) * (1 - p4 * p8))
        prom3 = p5 * q6 * (1 - q7 * q8) * (1 - (1 - p1 * p3) * (1 - p2 * p4))
        prom4 = q5 * q6 * (1 - (1 - p1 * p3 * p7) * (1 - p2 * p4 * p8))
        max_trace = float(max(p1_2_7, p1_2_6_8, p1_5_4_8, p1_5_4_6_7, p3_4_8, p3_4_6_7, p3_5_2_7, p3_5_2_6_8))
        if max_trace == p1_2_7:
            line = "1-2-7"
        elif max_trace == p1_2_6_8:
            line = "1-2-6-8"
        elif max_trace == p1_5_4_8:
            line = "1-5-4-8"
        elif max_trace == p1_5_4_6_7:
            line = "1-5-4-6-7"
        elif max_trace == p3_4_8:
            line = "3-4-8"
        elif max_trace == p3_4_6_7:
            line = "3-4-6-7"
        elif max_trace == p3_5_2_7:
            line = "3-5-2-7"
        else:
            line = "3-5-2-6-8"
        #system_probability = prom1 + prom2 + prom3 + prom4
        system_probability = 1 - qq1 * qq2 * qq3 * qq4 * qq5 * qq6 * qq7 * qq8
        system_probability = round(system_probability, 6)

    return system_probability, max_trace, line


class ElementsInputWindow(tk.Toplevel):
    def __init__(self, n_elements, image_file):
        super().__init__()
        self.plot_frame = None
        self.title("Ввод вероятностей безотказной работы элементов")
        self.n_elements = n_elements
        self.result_label = None
        self.image_label = None  

        self.create_widgets(image_file)

    def create_widgets(self, image_file):
        tk.Label(self, text="Введите вероятности безотказной \n работы элементов в формате (0.0 - 1.0):",
                 font=("Arial", 14)).pack(pady=10)

        main_frame = tk.Frame(self)
        main_frame.pack(expand=True, fill=tk.BOTH)

        self.image = PhotoImage(file=image_file)
        self.image_label = tk.Label(main_frame, image=self.image)
        self.image_label.pack(side=tk.LEFT, padx=(10, 20))

        input_frame = tk.Frame(main_frame)
        input_frame.pack(side=tk.LEFT, padx=(20, 10))

        self.entries = []

        for i in range(self.n_elements):
            element_frame = tk.Frame(input_frame)
            element_frame.pack(pady=5)

            label = tk.Label(element_frame, text=f"Элемент {i + 1}:", width=10)
            label.pack(side=tk.LEFT)

            entry = tk.Entry(element_frame)
            entry.pack(side=tk.LEFT)
            entry.insert(0, '0.')

            self.entries.append(entry)

        calculate_button = tk.Button(input_frame, text="Рассчитать", command=self.calculate_reliability)
        calculate_button.pack(pady=5)

        close_button = tk.Button(input_frame, text="Закрыть", command=self.destroy)
        close_button.pack(pady=5)

        self.result_frame = tk.Frame(main_frame)
        self.result_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.result_label = tk.Label(self.result_frame, text="", font=("Arial", 14))
        self.result_label.pack(pady=10)

        self.plot_frame = tk.Frame(self.result_frame)
        self.plot_frame.pack(expand=True, fill=tk.BOTH)

    def calculate_reliability(self):
        try:
            probabilities = []
            for entry in self.entries:
                prob = float(entry.get())
                if 0 <= prob <= 1:
                    probabilities.append(prob)
                else:
                    raise ValueError("Вероятность должна быть в пределах от 0.0 до 1.0")

            system_reliability, max_trace, max_line = calculate_system_reliability(probabilities)
            mx = max_trace
            self.result_label.config(
                text=f"Самая надежная линия: '{max_line}' P = {mx:.4f} \n Вероятность безотказной работы системы: {system_reliability:.4f}")

            if max_line == "1-2":
                new_image_file = "Pictures/1-2.png"
            elif max_line == "3-4":
                new_image_file = "Pictures/3-4.png"
            elif max_line == "1-5-4":
                new_image_file = "Pictures/1-5-4.png"
            elif max_line == "3-5-2":
                new_image_file = "Pictures/3-5-2.png"
            elif max_line == "1-2-6-8":
                new_image_file = "Pictures/1-2-6-8.png"
            elif max_line == "1-5-4-8":
                new_image_file = "Pictures/1-5-4-8.png"
            elif max_line == "1-2-7":
                new_image_file = "Pictures/1-2-7.png"
            elif max_line == "1-5-4-6-7":
                new_image_file = "Pictures/1-5-4-6-7.png"
            elif max_line == "3-4-8":
                new_image_file = "Pictures/3-4-8.png"
            elif max_line == "3-4-6-7":
                new_image_file = "Pictures/3-4-6-7.png"
            elif max_line == "3-5-2-7":
                new_image_file = "Pictures/3-5-2-7.png"
            elif max_line == "3-5-2-6-8":
                new_image_file = "Pictures/3-5-2-6-8.png"
            else:
                new_image_file = "Pictures/default.png" 

            self.image = PhotoImage(file=new_image_file)
            self.image_label.config(image=self.image)
            self.image_label.image = self.image  

            if len(probabilities) == 5:
                self.plot_sin(probabilities[4], probabilities)
            else:
                self.plot_sin3d(probabilities)

        except ValueError as e:
            messagebox.showerror("Ошибка", str(e))

    def plot_sin3d(self, probabilities):
        for widget in self.plot_frame.winfo_children():
            widget.destroy()

        z, zz = [], []
        for i in range(1000):
            for j in range(1000):
                s, _, _ = calculate_system_reliability(
                    [round(probabilities[0], 2), round(probabilities[1], 2), round(probabilities[2], 2), 
                     round(probabilities[3], 2), round(i / 1000, 2), round(j / 1000, 2),
                     round(probabilities[6], 2), round(probabilities[7], 2)])
                zz.append(s)
            z.append(zz)
            zz = []
        x = np.outer(np.linspace(0, len(z) / 1000, 1000), np.ones(1000))
        y = x.copy().T
        z = np.array(z)
        s, _, _ = calculate_system_reliability(probabilities)
        fig = plt.figure()
        ax = plt.axes(projection='3d')

        ax.plot_surface(x, y, z, cmap='viridis', edgecolor='none')
        ax.set_title('Зависимость ВБР системы от ВБР 5-го 6-го элементов')
        ax.set_xlabel('ВБР 5-го элемента')
        ax.set_ylabel('ВБР 6-го элемента')
        ax.scatter(probabilities[4], probabilities[5], s, color='r', s=50)
        ax.text(probabilities[4], probabilities[5], s, f"P5={probabilities[4]}, P6={probabilities[5]}", color='black')
        canvas = FigureCanvasTkAgg(fig, master=self.plot_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(expand=True, fill=tk.BOTH)

    def plot_sin(self, probability, probalities):
        for widget in self.plot_frame.winfo_children():
            widget.destroy()

        x = np.linspace(0, 1, 10)
        y = []
        for prob4 in x:
            temp_probalities = probalities.copy()
            temp_probalities[4] = prob4
            system_probability, _, _ = calculate_system_reliability(temp_probalities)
            y.append(system_probability)

        fig, ax = plt.subplots(figsize=(6, 4))
        ax.plot(x, y, marker='.', label='ВБР системы')
        ax.set_title('Зависимость ВБР системы от ВБР 5-го элемента')
        ax.set_xlabel('ВБР 5-го элемента')
        ax.set_ylabel('ВБР системы')
        ax.axvline(x=round(probability, 4), color='r', linestyle='--', label=f'Введённая ВБР 5-го элемента: {probability:.4f}')
        ax.legend()
        ax.grid()

        canvas = FigureCanvasTkAgg(fig, master=self.plot_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(expand=True, fill=tk.BOTH)


app = MainWindow()
app.mainloop()