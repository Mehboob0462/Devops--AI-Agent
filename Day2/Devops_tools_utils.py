from pathlib import Path
from collections import Counter
import subprocess

LEVEL = ("INFO", "ERROR", "WARN")

path = Path("C:/Python/day2/app.log")

# Read log file
def read_log_file(path):
    return path.read_text(encoding="utf-8")

# Count log levels
def count_log_level(text):

    counter = Counter({
        "INFO": 0,
        "ERROR": 0,
        "WARN": 0
    })

    for line in text.splitlines():

        tokens = line.split()

        for level in LEVEL:

            if f"[{level}]" in tokens:
                counter[level] += 1

    return counter


# Main program
text = read_log_file(path)

result = count_log_level(text)

print(result)


def show_docker_containers():
    return subprocess.run(["docker", "ps", "-a"], capture_output=True, text=True).stdout
    