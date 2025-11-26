def spis():                                                 #ввод данных
    a = (input("Введите Ваш список : \n")).split()
    return a
def slojenie(a):                                #сложение
    x = sum(a)
    return print("Сумма Ваших чисел равна ", x)
          
def main():               #общий запуск функций  
    z = spis()
    slojenie(z)


if __name__ == '__main__':  #инструкция для запуска, для импорта в другие файлы
    main()