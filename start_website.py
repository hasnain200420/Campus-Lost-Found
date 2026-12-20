"""Start the Campus Lost & Found website safely.

- If the website is already running, just opens it in the browser.
- Otherwise starts the Flask app, waits until it really responds (first start
  can take 15-20 seconds because the ML libraries are loaded), and only then
  opens the browser.
"""
import subprocess
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
URL = "http://127.0.0.1:5000"
ALREADY_RUNNING = 42

_opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def site_is_up():
    try:
        with _opener.open(URL, timeout=2) as response:
            return response.status == 200
    except Exception:
        return False


def main():
    if site_is_up():
        print("The website is already running. Opening it in your browser...")
        webbrowser.open(URL)
        time.sleep(1)
        return ALREADY_RUNNING

    print("Starting the Campus Lost & Found website...")
    print("Please wait 15-20 seconds. The browser will open by itself when ready.")
    print("Keep this window open while using the website. Close it to stop the website.\n")

    server = subprocess.Popen([sys.executable, str(ROOT / "run.py")], cwd=str(ROOT))
    try:
        ready = False
        for _ in range(90):
            if server.poll() is not None:
                break
            if site_is_up():
                ready = True
                break
            time.sleep(1)

        if ready:
            print(f"\nWebsite is ready: {URL}\n")
            webbrowser.open(URL)
            server.wait()
        else:
            print("\nThe website could not start. Read the messages above for the reason.")
            if server.poll() is None:
                server.terminate()
            return 1
    except KeyboardInterrupt:
        print("\nStopping the website...")
        server.terminate()
        try:
            server.wait(timeout=5)
        except Exception:
            server.kill()
    return 0


if __name__ == "__main__":
    sys.exit(main())
