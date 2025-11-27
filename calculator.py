# calculator.py
class PaintCalculator:
    BASE_PRICE = 12000

    # Коэффициенты цветов
    COLOR_COEFFS = {
        "белый": 1.0,
        "синий": 1.0,
        "желтый": 1.1,
        "красный": 1.0,
        "перламутровый": 1.2,
        "серый металлик": 1.3
    }

    # Коэффициенты деталей
    PART_COEFFS = {
        "капот": 1.0,
        "передняя дверь": 1.2,
        "задняя дверь": 1.1,
        "передний бампер": 1.0,
        "задний бампер": 1.0,
        "крыша": 1.1
    }

    def calculate_cost(self, part_name, color):
        part = part_name.lower()
        col = color.lower()

        if part not in self.PART_COEFFS:
            raise ValueError(f"Деталь '{part_name}' не найдена в базе.")
        
        if col not in self.COLOR_COEFFS:
            raise ValueError(f"Цвет '{color}' не найден в базе.")

        part_factor = self.PART_COEFFS[part]
        color_factor = self.COLOR_COEFFS[col]

        return self.BASE_PRICE * part_factor * color_factor