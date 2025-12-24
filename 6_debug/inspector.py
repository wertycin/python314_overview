import sys
import tempfile
import os
import time

pid = int(sys.argv[1])

code = """
import sys
import threading
import inspect

print("=== Remote inspect ===")

frames = sys._current_frames()
for t in threading.enumerate():
    frame = frames.get(t.ident)
    if frame:
        stack = inspect.getouterframes(frame)
        funcs = [f.function for f in stack]
        print(f"Поток {t.name}: call stack -> " + " → ".join(funcs))
"""

with tempfile.NamedTemporaryFile("w", delete = False, suffix=".py") as f:
    f.write(code)
    path = f.name

os.chmod(path, 0o644)
sys.remote_exec(pid, path)

time.sleep(6)
os.unlink(path)
