"""Обертка: открывает index.html в нативном окне через pywebview.

При сборке в EXE (PyInstaller --onefile) HTML-файл попадает во временную
папку sys._MEIPASS, поэтому путь к нему резолвится через resource_path().
"""
import os
import sys

import webview


def resource_path(relative_path: str) -> str:
    """Абсолютный путь к ресурсу — и для разработки, и для собранного EXE."""
    base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base_path, relative_path)


def main() -> None:
    html_path = resource_path("index.html")
    with open(html_path, "r", encoding="utf-8") as fh:
        html = fh.read()

    webview.create_window(
        "Глаз за курсором",
        html=html,
        width=820,
        height=520,
        resizable=True,
        background_color="#090a0f",
    )
    webview.start()


if __name__ == "__main__":
    main()
