import urllib.request
import sys


def check_url(url):
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            print(f"PASS: {url} - HTTP {response.status}")
            return response.status < 400
    except Exception as error:
        print(f"FAIL: {url} - {error}")
        return False


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "https://github.com"

    if check_url(target):
        sys.exit(0)
    else:
        sys.exit(1)
