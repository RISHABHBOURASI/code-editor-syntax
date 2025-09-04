import tkinter as tk
from tkinter import scrolledtext
from pygments import lex
from pygments.lexers import PythonLexer
from pygments.styles import get_style_by_name
from pygments.token import Token

root = tk.Tk()
root.title("Python Code Editor")

editor = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=100, height=30, font=("Consolas", 12))
editor.pack()

def highlight(event=None):
    code = editor.get("1.0", tk.END)
    editor.mark_set("range_start", "1.0")
    for token, content in lex(code, PythonLexer()):
        editor.mark_set("range_end", "range_start + %dc" % len(content))
        editor.tag_add(str(token), "range_start", "range_end")
        editor.mark_set("range_start", "range_end")

# Pygments Styles
style = get_style_by_name("monokai")
for ttype, ndef in style:
    editor.tag_configure(str(ttype), foreground=ndef['color'])

editor.bind("<KeyRelease>", highlight)

root.mainloop()
