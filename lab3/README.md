# Практическая работа №3. Введение в однородные координаты

Студент: Шарманов Даниил Андреевич  
Группа: 1.1

## Цель работы

Реализовать базовые матричные преобразования на плоскости и композицию преобразований в однородных координатах с помощью `pygame` и `numpy`.

## Файлы

- `task01_point.py` - преобразование точки по матрице `T = [[1, 3], [4, 1]]`.
- `task02_primitives.py` - примитивы `pygame` (окружность, линии, текст).
- `task03_segment.py` - преобразование отрезка по матрице `T = [[1, 3], [4, 1]]`.
- `task04_midpoints.py` - преобразование отрезка `L`, отметка и соединение середин.
- `task05_parallel.py` - параллельные отрезки и расчёт начальных и конечных наклонов.
- `task06_intersecting.py` - преобразование пересекающихся отрезков с масштабированием на 100 и смещением в окно.
- `task07_rotate_triangle.py` - поворот треугольника на 90° против часовой стрелки.
- `task08_reflect_triangle.py` - отражение треугольника относительно `y = x`.
- `task09_scale_triangle.py` - масштабирование треугольника в 2 раза.
- `task10_limacon.py` - улитка Паскаля в полярных координатах.
- `task11_simple.py` - 20 преобразований квадрата (`m = 0.9`, `alpha = pi/32`).
- `project/squares/` - основная задача №11 (перенос `ManySquares` с C на Python с классами `Origin`, `Unit`, `ReferenceFrame`, `Drawer` и 50 итерациями в однородных координатах 3x3).

## Запуск

```bash
pip install pygame numpy
python task01_point.py
```

Для основной задачи №11:

```bash
cd project
python -m squares.main
```

## Скриншоты

### Задача 1
![Задача 1](screenshots/task01.png)

### Задача 2
![Задача 2](screenshots/task02.png)

### Задача 3
![Задача 3](screenshots/task03.png)

### Задача 4
![Задача 4](screenshots/task04.png)

### Задача 5
![Задача 5](screenshots/task05.png)

### Задача 6
![Задача 6](screenshots/task06.png)

### Задача 7
![Задача 7](screenshots/task07.png)

### Задача 8
![Задача 8](screenshots/task08.png)

### Задача 9
![Задача 9](screenshots/task09.png)

### Задача 10
![Задача 10](screenshots/task10.png)

### Задача 11 (часть 1)
![Задача 11 часть 1](screenshots/task11_simple.png)

### Задача 11 (основная, Square Funnel)
![Задача 11 основная](screenshots/task11_funnel.png)
