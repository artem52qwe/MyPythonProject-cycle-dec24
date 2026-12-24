import tempfile
from pathlib import Path
import tkinter as tk
import app

with tempfile.TemporaryDirectory() as folder:
    app.FILE = Path(folder) / "test.json"
    root = tk.Tk()
    root.withdraw()
    w = app.Window(root)
    w.save()
    assert not app.FILE.exists()
    data = ['Шлем', '2', '150']
    for entry, value in zip(w.entries, data):
        entry.insert(0, value)
    w.save()
    assert w.rows == [data] and app.FILE.exists()
    w.sort(0)
    w.query.insert(0, "zzz")
    w.refresh()
    assert not w.table.get_children()
    assert app.Window(root).rows == [data]
    w.rows = [["Трос", "2", "50"], ["Шлем", "10", "20"]]
    w.sort(1)
    assert w.rows[0][1] == "10"
    root.destroy()
print("OK")
