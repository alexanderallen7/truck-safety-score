"""Run one step and stop it if the disk gets low.

    python -m tss.guard checks main

Windows grows its page file when a job uses a lot of memory, and that eats free disk for as long as the job runs.
This looks at free space every two seconds, stops the step it started at 20 GB, and prints the lowest it saw.
Sizes are in the units Windows shows.
"""
import shutil
import subprocess
import sys
import time

from tss.stage import ROOT

STOP_AT = 20.0
LOW_DISK = 3        # exit code


def free_gb():
    return shutil.disk_usage(ROOT).free / 2**30


def run(command, stop_at=STOP_AT, free=free_gb, every=2.0, look=None):
    """The step's exit code and the lowest free space seen. LOW_DISK if it was stopped or never started. look is called
    with the process id at each reading."""
    lowest = free()
    if lowest < stop_at:
        return LOW_DISK, lowest
    step = subprocess.Popen(command, cwd=ROOT)
    try:
        while True:
            try:
                return step.wait(timeout=every), min(lowest, free())
            except subprocess.TimeoutExpired:
                lowest = min(lowest, free())
                if look:
                    look(step.pid)
                if lowest < stop_at:
                    return LOW_DISK, lowest
    finally:
        if step.poll() is None:
            step.kill()
            step.wait()


if __name__ == "__main__":
    t = time.time()
    code, lowest = run([sys.executable, "-W", "ignore::FutureWarning", "-m", f"tss.{sys.argv[1]}", *sys.argv[2:]])
    print(f"{'STOPPED, disk is low' if code == LOW_DISK else f'exit {code}'}. Lowest free space {lowest:.1f} GB, {time.time() - t:.0f} s")
    sys.exit(code)
