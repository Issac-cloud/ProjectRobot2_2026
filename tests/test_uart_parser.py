"""Host-side tests for the UART face-symbol parser used by the micro:bit.

Run from the repository root:

    python tests/test_uart_parser.py

The test imports the real ``microbit_k210.py`` file from Task 2, using the
small ``tests/microbit.py`` stub so that it can run on CPython.
"""

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT / "tasks" / "task2_face_recognition" / "microbit"))

import microbit_k210 as firmware  # noqa: E402

CASES = [
    (b"08Y00", "1", "slot 0 maps to digit 1"),
    (b"08Y01", "2", "slot 1 maps to digit 2"),
    (b"08Y02", "3", "slot 2 maps to digit 3"),
    (b"08Y03", "?", "slot above the DIGITS table is rejected"),
    (b"08Y9", "?", "one-digit slot above the table is rejected"),
    (b"08N,", "?", "unmatched face becomes ?"),
    (b"08Y0", "1", "short packet with one slot digit is accepted"),
    (b"08Y", None, "packet without a slot digit is ignored"),
    (b"07Y00", None, "wrong message prefix is ignored"),
    (b"08X00", "?", "unknown match flag becomes ?"),
]


def main():
    failures = 0
    print("UART face-symbol parser tests")
    print("=" * 72)
    for packet, expected, description in CASES:
        actual = firmware.face_symbol(packet)
        ok = actual == expected
        failures += 0 if ok else 1
        status = "PASS" if ok else "FAIL"
        print(f"{status}  packet={packet!r:<14} expected={expected!r:<6} actual={actual!r:<6} {description}")

    print()
    print("Firmware identity checks")
    print("=" * 72)
    for rel in ("K210/main.py", "microbit/microbit_k210.py"):
        a = (ROOT / "tasks" / "task2_face_recognition" / rel).read_bytes()
        b = (ROOT / "tasks" / "task3_sha256" / rel).read_bytes()
        same = a == b
        failures += 0 if same else 1
        digest = hashlib.sha256(a).hexdigest()[:16]
        print(f"{'PASS' if same else 'FAIL'}  Task 2 and Task 3 share {rel}  (sha256:{digest})")

    print()
    print(f"Result: {len(CASES) + 2 - failures} passed, {failures} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
