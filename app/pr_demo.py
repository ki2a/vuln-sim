import subprocess


def run(cmd):
    # Command injection, added in a pull request to exercise PR checks
    return subprocess.call(cmd, shell=True)
