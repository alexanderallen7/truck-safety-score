import sys
import time

from tss import guard


def test_a_step_that_finishes_keeps_its_exit_code():
    assert guard.run([sys.executable, "-c", "raise SystemExit(5)"], stop_at=0, every=0.2)[0] == 5


def test_a_step_is_stopped_when_the_disk_gets_low(tmp_path):
    sign = tmp_path / "still_running"
    code = f"import time, pathlib\nwhile True:\n    pathlib.Path({str(sign)!r}).write_text(str(time.time()))\n    time.sleep(0.1)"
    readings = iter([30.0] * 10 + [19.0] * 5)
    stopped, lowest = guard.run([sys.executable, "-c", code], stop_at=20, free=lambda: next(readings), every=0.2)
    assert (stopped, lowest) == (guard.LOW_DISK, 19.0)
    time.sleep(0.5)
    last = sign.read_text()
    time.sleep(0.8)
    assert sign.read_text() == last          # the step itself is gone, along with whatever started it


def test_nothing_starts_when_the_disk_is_already_low(tmp_path):
    made = tmp_path / "made"
    assert guard.run([sys.executable, "-c", f"open({str(made)!r}, 'w')"], stop_at=20, free=lambda: 17.4)[0] == guard.LOW_DISK
    assert not made.exists()
