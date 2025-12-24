def f():
    try:
        return 'try'
    finally:
        return 'finally'

f()

# python3.14 1_finally.py 
# /Users/isrudnev/projects/python314_overview/1_finally.py:5: SyntaxWarning: 'return' in a 'finally' block
#   return 'finally'