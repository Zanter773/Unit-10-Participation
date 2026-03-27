from pathlib import Path
import json

path = Path('C:Users/natha/.vscode/Week10/numbers.json')
contents = path.read_text()
numbers = json.loads(contents)

print(numbers)