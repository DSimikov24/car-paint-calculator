# main.py
from calculator import PaintCalculator

def main():
    calc = PaintCalculator()
    
    print("--- Калькулятор покраски авто ---")
    try:
        part = input("Введите деталь (капот, крыша и т.д.): ")
        color = input("Введите цвет (белый, серый металлик и т.д.): ")
        
        cost = calc.calculate_cost(part, color)
        print(f"=== ИТОГОВАЯ СТОИМОСТЬ: {cost} РУБЛЕЙ ===")
    except ValueError as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()