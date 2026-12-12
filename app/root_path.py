from pathlib import Path

app_root_dir = Path(__file__).resolve().parent
main = app_root_dir / "main" 
chat = main/"chat"
tool = main/"tool"
