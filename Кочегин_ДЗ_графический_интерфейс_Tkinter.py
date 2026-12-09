#Заданиие 1. Создайте приложение "Счетчик кликов". 
#Приложение должно содержать кнопку и метку, отображающую количество нажатий на кнопку. 
#При каждом нажатии на кнопку значение счетчика должно увеличиваться на 1.

import tkinter as tk

count = 0

#функция для увеличения счетчика
def count_click():
    global count
    count = count + 1
    label_count.config(text="Количество нажатий: " + str(count))

root = tk.Tk()
root.title("Счетчик кликов")

label_count = tk.Label(root, text="Количество нажатий: 0")
label_count.pack(pady=10)

button = tk.Button(root, text="Нажми меня", command=count_click)
button.pack(pady=10)

root.mainloop()

#Задание 2. Создайте приложение "Конвертер температур". 
#Приложение должно позволять пользователю вводить значение температуры в градусах Цельсия и конвертировать его в градусы Фаренгейта. 
#Результат конвертации должен отображаться на экране.

#функция для конвертации температуры
def convert_temperature():
    try:
        celsius = float(entry_temperature.get())
        fahrenheit = celsius * 9 / 5 + 32
        label_result.config(text="Результат: " + str(round(fahrenheit, 2)) + " °F")
    except ValueError:
        label_result.config(text="Ошибка! Введите число.")

root = tk.Tk()
root.title("Конвертер температур")

label_instruction = tk.Label(root, text="Введите температуру в градусах Цельсия:")
label_instruction.pack(pady=10)

entry_temperature = tk.Entry(root, width=20)
entry_temperature.pack(pady=5)

button_convert = tk.Button(root, text="Конвертировать", command=convert_temperature)
button_convert.pack(pady=10)

label_result = tk.Label(root, text="Результат: ")
label_result.pack(pady=10)

root.mainloop()