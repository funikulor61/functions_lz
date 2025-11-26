def tempa():                                                                        #ввод данных
    tempC0 = float(input("Введите Вашу температуру в градусах Цельсия : "))
    return tempC0
def perevod(tempC0):                                            #перевод
    tempFa = float(tempC0 * 9 / 5) + 32
    return print("Вот Ваша температура в градусах по Фаренгейту : ", tempFa)

def main():             #общий запуск функций
    x = tempa()
    perevod(x)

if __name__ == '__main__':  #инструкция для запуска, для импорта в другие файлы
    main()