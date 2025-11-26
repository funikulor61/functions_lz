def vvod():                                             #ввод данных
    chislo = int(input("Введите Ваше число : "))
    return chislo
def proverka_chetn(chislo):                         #проверка четности
    if chislo % 2 == 0:
        return print("Ваше число четное")
    else:
        return print("Ваше число нечетное")


def main():    #общий запуск функций
    x = vvod()
    proverka_chetn(x)


if __name__ == '__main__':  #инструкция для запуска, для импорта в другие файлы
    main()