from pathlib import Path
from config import ASCII_LOGOS

def get_ascii(os_id: str):
    file = ASCII_LOGOS / os_id

    if not file.exists():
        return 'unknown'

    ascii_logo = file.read_text(encoding='utf-8')

    return ascii_logo

def bytesToGib(bytes: int):
    return f'{(bytes /  1024**3):.2f}'