# Глаз, следящий за курсором (EXE)

Интерактивный глаз на HTML/CSS/JS, упакованный в Windows `.exe`.

## Запуск (готовый EXE)
Скачайте `EyeCursor.exe` из раздела **Actions → Build Windows EXE → Artifacts**
(или из **Releases**, если собирали по тегу `v*`). Двойной клик запускает окно
с глазом, который следит за курсором мыши.

> Требуется **WebView2 Runtime** (встроен в Windows 10/11). При его отсутствии
> Windows предложит установить его автоматически.

## Как собрать самому (через GitHub)
1. Сделайте push в любую ветку → в разделе Actions запустится сборка EXE.
2. Или создайте тег `v1.0.0` и запушьте его → EXE появится в Releases.

Локально (Windows):
```bash
pip install pywebview pyinstaller
pyinstaller --onefile --windowed --name EyeCursor --add-data "index.html;." app.py
# результат в dist/EyeCursor.exe
```

## Файлы
- `index.html` — глаз (HTML/CSS/JS).
- `app.py` — обёртка на pywebview, открывающая `index.html` в окне.
- `.github/workflows/build-exe.yml` — сборка EXE на GitHub Actions.
