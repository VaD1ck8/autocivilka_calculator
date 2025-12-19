# AutoCivilka Calculator

Python-бібліотека для розрахунку вартості автоцивілки
(модель банківської операції).

## Функціонал
- Розрахунок вартості поліса
- Гнучкі коефіцієнти
- Простий API

## Приклад
```python
from autocivilka import calculate_price

price = calculate_price("medium", "kyiv")
print(price)
