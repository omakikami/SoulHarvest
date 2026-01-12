from PIL import Image, ImageTk
from pathlib import Path
import sys


# noinspection PyBroadException,PyProtectedMember
def resource_path(relative_path):
    """Obtiene la ruta correcta tanto en PyCharm como en el .exe"""
    try:
        base_path = sys._MEIPASS  # PyInstaller
    except Exception:
        base_path = Path(__file__).parent  # Desarrollo

    return Path(base_path) / relative_path


im_path = resource_path("imgs")


def Select(img):
    picOpen = Image.open(im_path / img)
    picResize = picOpen.resize((24, 24))
    picTk = ImageTk.PhotoImage(picResize)
    return picTk


def resize(img, a, b):
    picOpen = Image.open(im_path / img)
    picResize = picOpen.resize((a, b))
    picTk = ImageTk.PhotoImage(picResize)
    return picTk
