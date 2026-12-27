"""Local development launcher. Uses only the Python standard library."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import time
from urllib.request import urlopen
import webbrowser

ROOT = Path(__file__).resolve().parent
BACK = ROOT / "backend"
FRONT = ROOT / "frontend"
SITE = "http://127.0.0.1:3000"
API = "http://127.0.0.1:8000/api/v1/portfolio/"


def install_if_changed(source, marker, command):
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if not marker.exists() or marker.read_text() != digest:
        subprocess.run(command, cwd=source.parent, check=True)
        marker.write_text(digest)


def prepare():
    npm = shutil.which("npm.cmd" if os.name == "nt" else "npm")
    if not npm or not shutil.which("node"):
        raise RuntimeError("Установите Node.js 24 с npm.")
    env = BACK / ".venv"
    if not env.exists() and (BACK / "venv").is_dir():
        env = BACK / "venv"
    python = env / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not python.exists():
        subprocess.run([sys.executable, "-m", "venv", env], check=True)

    print("Проверяю зависимости…", flush=True)
    install_if_changed(BACK / "requirements.txt", env / ".requirements.sha256",
                       [python, "-m", "pip", "install", "-r", "requirements.txt"])
    install_if_changed(FRONT / "package-lock.json", FRONT / "node_modules/.lock.sha256",
                       [npm, "ci"])

    def manage(*args):
        subprocess.run([python, "manage.py", *args], cwd=BACK, check=True)

    manage("migrate", "--noinput")
    if not (BACK / "staticfiles/staticfiles.json").exists():
        manage("collectstatic", "--noinput")
    manage("shell", "-c", "from portfolio.models import Profile; "
           "from django.core.management import call_command; "
           "Profile.objects.filter(pk=1).exists() or call_command('seed_portfolio')")
    return python


def ready(url):
    try:
        with urlopen(url, timeout=4) as response:
            payload = json.load(response)
            return "projects" in payload and "profile" in payload
    except (OSError, ValueError):
        return False


def launch(children, cwd, command, url):
    process = subprocess.Popen(command, cwd=cwd)
    children.append(process)
    deadline = time.monotonic() + 90
    while time.monotonic() < deadline and process.poll() is None:
        if ready(url):
            return
        time.sleep(0.5)
    raise RuntimeError(f"Сервер не ответил по адресу {url}. Проверьте сообщения выше.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()
    children = []
    try:
        running = set()
        for port, url in [(8000, API), (3000, SITE + "/api/portfolio")]:
            with socket.socket() as sock:
                if sock.connect_ex(("127.0.0.1", port)) == 0:
                    if not ready(url):
                        raise RuntimeError(f"Порт {port} занят. Освободите его и повторите запуск.")
                    running.add(port)
        if running != {8000, 3000}:
            python = prepare()
        if 8000 not in running:
            launch(children, BACK, [python, "manage.py", "runserver", "127.0.0.1:8000",
                                    "--noreload"], API)
        if 3000 not in running:
            launch(children, FRONT, ["node", "node_modules/@nuxt/cli/bin/nuxi.mjs",
                   "dev", "--host", "127.0.0.1", "--port", "3000"], SITE + "/api/portfolio")
        print(f"Сайт {SITE}   Админка http://127.0.0.1:8000/admin/", flush=True)
        if not args.no_browser:
            webbrowser.open(SITE)
        if children:
            print("Для остановки нажмите Ctrl+C.", flush=True)
            while all(p.poll() is None for p in children):
                time.sleep(1)
            raise RuntimeError("Один из серверов завершил работу.")
    finally:
        for process in reversed(children):
            if process.poll() is None:
                process.terminate()
            process.wait()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Остановлено.")
    except (OSError, RuntimeError, subprocess.CalledProcessError) as error:
        sys.exit(f"Ошибка запуска: {error}")
