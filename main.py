#ДР 15 ВАРИАНТ
import sqlite3
from pathlib import Path
folder = Path(__file__).resolve().parent
con = sqlite3.connect(folder / "app.db")
#Создание таблицы
con.execute("""
CREATE TABLE IF NOT EXISTS rooms (
       id INTEGER PRIMARY KEY,
       name TEXT,
       category TEXT,
       value INTEGER
)
""")
#Исходные данные: аудитория, корпус, количество мест
data = [
    ("Аудитория 101", "Корпус А", 25),
    ("Аудитория 102", "Корпус А", 60),
    ("Лекционный зал А-1", "Корпус А", 120),
    ("Компьютерный класс А-3", "Корпус А", 20),
    ("Аудитория 201", "Корпус Б", 30),
    ("Аудитория 202", "Корпус Б", 45),
    ("Лаборатория Б-5", "Корпус Б", 15),
    ("Актовый зал", "Корпус В", 200),
    ("Семинарская В-2", "Корпус В", 18),
    ("Аудитория 305", "Корпус В", 35),
]
count = con.execute("SELECT COUNT(*) FROM rooms").fetchone()[0]
if count == 0:
    con.executemany(
        "INSERT INTO rooms (name, category, value) VALUES (?, ?, ?)",
        data
    )
    con.commit()

#Шаг 3. Все записи
print("Все записи:")
rows = con.execute("SELECT * FROM rooms ORDER BY id").fetchall()
for row in rows:
    print(row)

#Шаг 4. Выбранная категория
chosen_category = "Корпус А"
print("\nВыбранная категория (Корпус А):")
rows = con.execute(
    "SELECT * FROM rooms WHERE category = ?",
(chosen_category,)
).fetchall()
for row in rows:
    print(row)

#Шаг 5. Фильтр по числу: больше 30 мест
limit = 30
print("\nФильтр (мест больше 30):")
rows = con.execute(
    "SELECT * FROM rooms WHERE value > ?",
    (limit,)
).fetchall()
for row in rows:
    print(row)

#Шаг 6. Сортировка по убыванию количества мест
print("\nСортировка (по количеству мест, DESC):")
rows = con.execute(
    "SELECT * FROM rooms ORDER BY value DESC, id ASC"
).fetchall()
for row in rows:
    print(row)

#Шаг 7. Изменение: в аудитории 101 установили 40 мест
record_id = 1
new_value = 40
con.execute(
    "UPDATE rooms SET value = ? WHERE id = ?",
    (new_value, record_id)
)
con.commit()
print("\nПосле изменения:")
print(con.execute(
    "SELECT * FROM rooms WHERE id = ?",
(record_id,)
).fetchone())

#Шаг 8. Удаление другой записи (id = 8, «Актовый зал»)
record_id = 8
con.execute(
    "DELETE FROM rooms WHERE id = ?",
(record_id,)
)
con.commit()
print("\nПосле удаления:")
for row in con.execute("SELECT * FROM rooms ORDER BY id"):
    print(row)
con.close()