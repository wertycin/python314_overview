# Python 3.13 - обязаны использовать кавычки,
# если тип данных определен позднее
def foo(y: "MyType" = None):
    ...

class MyType:
    ...

foo()

# Python 3.14 - можно не использовать кавычки
def foo(y: MyType = None):
    ...

class MyType:
    ...

foo()