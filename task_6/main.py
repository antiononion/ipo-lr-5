#ОТКРЫВАЕМ ПЕРВЫЙ ФАЙЛ И ЧИТАЕМ ВСЕ ЕГО СОДЕРЖИМОЕ
r = open('text.txt', 'r', encoding='utf-8')
lines = r.readlines()
#ОТКРЫВАЕМ ВТОРОЙ ФАЙЛ ДЛЯ ЗАПИСИ
w = open('output.txt', 'w', encoding='utf-8')
#СЧИТАЕМ ВСЕ ЕГО СТРОКИ НАЧИНАЯ С 1
for i, l in enumerate(lines, start=1):
#ЗАПИСЫВАЕМ РЕЗУЛЬТАТ В ВТОРОЙ ФАЙЛ C ПОМОЩЬЮ ФОРМАТИРОВАНИЯ СТРОКИ
    w.write(f"{i}: {l}")