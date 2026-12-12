from pathlib import Path

app_root_dir = Path(__file__).resolve().parent
main = app_root_dir / "main" 
chat = main/"chat"
tool = main/"tool"
user_data=app_root_dir/"user_data"
history=user_data/"history"
