### PDB

Запустим приложение app.py:
```bash
python3.14 6_debug.py/app.py
```
Увидим pid:
```
App pid: 35100
```
Запустим инспектор в отдельном терминале:
```bash
sudo python3.14 -m pdb -p 35100
```
Сможем читать значения переменных и запускать функции:
```
> /Users/isrudnev/projects/python314_overview/6_debug.py/app.py(13)task1()
-> time.sleep(5)
(Pdb) print(cnt)
(Pdb) task3()
```
В терминале, где запущено app.py увидим:
```
sleeping
sleeping
sleeping
40
Очень важная функция
```