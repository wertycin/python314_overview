## Фишки Python 3.14

Установка Python 3.14 с помощью uv:
```bash
uv python install 3.14
```
Запуск примеров:
```bash
python3.14 1_finally.py
```
или через uv
```bash
uv run --python 3.14 1_finally.py
```

##### 1. Предупреждение для return, break и continue внутри finally блока
[PEP 765 – Disallow return/break/continue that exit a finally block](https://peps.python.org/pep-0765/)

```
1_finally.py
```

##### 2. Добавление zstandart в стандартную библиотеку
[PEP 784 – Adding Zstandard to the standard library](https://peps.python.org/pep-0784/)

```
2_zstd.py
```

##### 3. Аннотации типов, объявляемых позднее
[PEP 649 – Deferred Evaluation Of Annotations Using Descriptors](https://peps.python.org/pep-0649/)

```
3_annotations.py
```

##### 4. Template strings
[PEP 750 – Template Strings](https://peps.python.org/pep-0750/)

```
4_template_strings.py
```

##### 5. Несколько exceptions
[PEP 758 – Allow except and except* expressions without parentheses](https://peps.python.org/pep-0758/)

```
5_exceptions.py
```

##### 6. Debug
[PEP 768 – Safe external debugger interface for CPython](https://peps.python.org/pep-0768/)

```
6_debug
```

##### 7. Just-in-time compiler

[PEP 744 – JIT Compilation](https://peps.python.org/pep-0744/)

##### 8. Free-threaded Python

[PEP 779 – Criteria for supported status for free-threaded Python](https://peps.python.org/pep-0779/)

```
8_free_threading
```

##### 9. Запуск нескольких интерпретаторов

[PEP 734 – Multiple Interpreters in the Stdlib](https://peps.python.org/pep-0734/)

```
9_interpreters
```