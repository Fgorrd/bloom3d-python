# Bloom 3D — ASCII-анимация на Python

Точный код из второго приложенного ролика (`bloom3d.py`): цветок, нарисованный
ASCII-символами, распускается, а затем разлетается. Написан на Python + numpy + pygame.

Исходник: [edwardjones7/ascii-art](https://github.com/edwardjones7/ascii-art),
файл `bloom/bloom3d.py`. Лицензия MIT (см. `LICENSE`).

## Запуск

Нужен Python 3.10+.

```powershell
cd bloom3d-python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python bloom3d.py
```

Управление:

- `Space` — запустить анимацию заново;
- `Esc` — выход.

Шрифт подбирается автоматически: Consolas (Windows), Menlo (macOS),
DejaVu Sans Mono / Liberation Mono (Linux), поэтому вид символов немного зависит
от системы.

## Экспорт в видео

```powershell
python bloom3d.py --record
python export_video.py --output bloom3d.mp4
```

Для вертикального формата 1080×1920 (как в приложенных роликах):

```powershell
python export_video.py --output bloom3d_vertical.mp4 --vertical
```

`export_video.py` использует `ffmpeg` из PATH; если его нет, установите
`pip install imageio-ffmpeg`.

## Что можно менять

В начале `bloom3d.py` находятся все основные параметры:

- `DURATION` — длительность;
- `MESSAGE` / `TYPED` — текст;
- `RAMP` — набор символов для яркости;
- `LAYERS` — слои лепестков;
- `BLOW_START` — момент, когда цветок начинает разлетаться;
- `W`, `H`, `FONT_SIZE`, `SCALE`, `ELEV` — размер, шрифт, масштаб и ракурс.
