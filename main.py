import circle                   #импорты
import is_even
import sum
import temperature

def main():
    x = int(input("Выберите файл : Circle(1), Is_even(2) , Sum(3), Temperature(4) "))       #вывод функций
    match x:
        case 1 :
            circle.main()
        case 2 :
            is_even.main()
        case 3 :
            sum.main()
        case 4 : 
            temperature.main()
        case _:
            print("До свидания!")
    
if __name__ == '__main__':  #инструкция для запуска, для импорта в другие файлы
    main()
