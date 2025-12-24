### Interpreters

Результаты замера времени работы скриптов:

### No interpreters
```bash
python3.14 9_free_threaded/sample.py
```
```
Time: 472
```
### Каждый интерпретатор в отдельном потоке
```bash
python3.14 9_interpreters/sample_interpreters.py
```
```
Time: 149
```
### Каждый интерпретатор в отдельном потоке с помощью встроенного метода call_in_thread
```bash
python3.14 9_interpreters/sample_call_in_threads.py
```
```
Time: 142
```
*Из PEP-734:*

call_in_thread() is roughly equivalent to:
```python
def task():
    interp.call(func)
t = threading.Thread(target=task)
t.start()
```