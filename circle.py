import math     #imports

def dannie():                                       #ввод данных
    radius = float(input("Введите Ваш радиус : "))
    return  radius

def square(radius: float):                  #нахождение площади 
    square = math.pi * int(radius ** 2)
    return print("Ваша площадь круга : ", square)

def length(radius: float):                  #нахождение длины
    length = 2 * math.pi * radius
    return print("Ваша длинна окружности : ", length)
    
def main():                 #общий запуск функций
    infa = dannie()
    length(infa)
    square(infa)

if __name__ == '__main__':  #инструкция для запуска, для импорта в другие файлы
    main()