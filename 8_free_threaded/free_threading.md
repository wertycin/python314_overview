### Free threading Python

Установка нестабильной версии free-threaded python 3.14:
```bash
uv python install 3.14t
```

Результаты замера времени работы скриптов:

### No threading and no multiprocessing
```bash
python3.14 8_free_threaded/sample.py
```
```
Time: 470
```
### Multiprocessing
```bash
python3.14 8_free_threaded/sample_multiprocessing.py
```
```
Time: 160
```
### Threading with GIL
```bash
python3.14 8_free_threaded/sample_threading.py
```
```
Time: 475
```
### Threading without GIL
```bash
python3.14t -X gil=0 8_free_threaded/sample_threading.py
```
```
Time: 210
```