from pathlib import Path
from datetime import datetime

def save_analysis(markdown_text: str) -> str:
    folder = Path("CaptureAnalysis")
    folder.mkdir(parents=True, exist_ok=True)

    filename = datetime.now().strftime("analysis_%Y%m%d_%H%M%S.md")
    file_path = folder / filename

    file_path.write_text(markdown_text, encoding="utf-8")
    return str(file_path)