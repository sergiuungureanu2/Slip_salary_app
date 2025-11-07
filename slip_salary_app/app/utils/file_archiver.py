import os
import shutil
from datetime import datetime

def archive_file(file_path: str, archive_dir: str = "archive") -> str:
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    os.makedirs(archive_dir, exist_ok=True)

    filename = os.path.basename(file_path)
    timestamp = datetime.now().strftime("%Y_%m_%d_%H%M%S")
    archived_name = f"{timestamp}_{filename}"
    archived_path = os.path.join(archive_dir, archived_name)

    shutil.move(file_path, archived_path)

    return archived_path
