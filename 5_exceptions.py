# Python 3.13
try:
    ...
except (TimeoutError, ConnectionRefusedError):
    print("Error")

# Python 3.14
try:
    ...
except TimeoutError, ConnectionRefusedError:
    print("Error")