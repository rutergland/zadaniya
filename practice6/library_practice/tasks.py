import os
import django
import sqlite3
import json


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from library.models import AvailableTable, Book, BookCopy, BookSelection


def main():
    # Задание 1. Напишите четыре ORM-запроса по своему варианту.
    # Добавьте в личную подборку книги из пятого пункта.
    #1
    first = list(Book.objects.filter(author="Пушкин").order_by("id").values_list("id", "title"))
    print(first)
    #2
    second = list(Book.objects.order_by("-publication_year", "id")[:5].values_list("id", "title", "publication_year"))
    print(second)
    #3
    third = list(BookCopy.objects.filter(book__genre="повесть").order_by("book__id").values_list("book__id", "book__title", "available_copies"))
    print(third)
    #4
    fourth = BookCopy.objects.filter(available_copies__gt=0).count()
    print(fourth)
    # Задание 3. Сохраните пять полученных результатов в results.sqlite3.
    fifth = list(BookSelection.objects.order_by("book_id").values_list("book_id", flat=True))
    conn = sqlite3.connect("results.sqlite3")
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS results ("
                "task_no INTEGER PRIMARY KEY,"
                " result_json TEXT NOT NULL"
                ")")
    cur.execute("INSERT OR REPLACE INTO results (task_no, result_json) VALUES (?, ?)", (1, json.dumps(first, ensure_ascii=False)))
    cur.execute("INSERT OR REPLACE INTO results (task_no, result_json) VALUES (?, ?)", (2, json.dumps(second, ensure_ascii=False)))
    cur.execute("INSERT OR REPLACE INTO results (task_no, result_json) VALUES (?, ?)", (3, json.dumps(third, ensure_ascii=False)))
    cur.execute("INSERT OR REPLACE INTO results (task_no, result_json) VALUES (?, ?)", (4, json.dumps(fourth, ensure_ascii=False)))
    cur.execute("INSERT OR REPLACE INTO results (task_no, result_json) VALUES (?, ?)", (5, json.dumps(fifth, ensure_ascii=False)))
    conn.commit()
    conn.close()
    conn = sqlite3.connect("results.sqlite3")
    cur = conn.cursor()
    print(cur.execute("SELECT task_no, result_json FROM results ORDER BY task_no").fetchall())
    conn.close()
    
if __name__ == "__main__":
    main()
