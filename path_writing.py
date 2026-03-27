from pathlib import Path

path = Path('C:/Users/natha/.vscode/Week10/programming.txt')
path.write_text("I love programming")

content = """I love programming.
Programming is so fun.
I love making games."""

path.write_text(content)