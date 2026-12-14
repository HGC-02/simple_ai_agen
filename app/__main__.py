import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
print(Path(__file__).resolve().parent)
from main import home 
test = False
if not test:
    home.main()
