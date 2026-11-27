"""Собирает MP4 из кадров, сохранённых командой `python bloom3d.py --record`."""

import argparse
import shutil
import subprocess
from pathlib import Path


def find_ffmpeg():
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg:
        return ffmpeg
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError as exc:
        raise SystemExit(
            "ffmpeg не найден. Установите ffmpeg или выполните: pip install imageio-ffmpeg"
        ) from exc


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frames", default="frames3d", help="папка с кадрами f_0000.png")
    parser.add_argument("--output", default="bloom3d.mp4", help="выходной MP4")
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--vertical", action="store_true", help="создать вертикальное видео 1080x1920 с чёрными полями")
    args = parser.parse_args()

    frames = Path(args.frames)
    pattern = str(frames / "f_%04d.png")
    ffmpeg = find_ffmpeg()

    if args.vertical:
        vf = "scale=1080:-2,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black,setsar=1"
    else:
        vf = "scale=trunc(iw/2)*2:trunc(ih/2)*2,setsar=1"

    cmd = [
        ffmpeg, "-y", "-framerate", str(args.fps), "-i", pattern,
        "-vf", vf, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart", args.output,
    ]
    subprocess.run(cmd, check=True)
    print(f"Готово: {args.output}")


if __name__ == "__main__":
    main()
