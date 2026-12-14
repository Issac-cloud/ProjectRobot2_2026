# Notice and attribution

This repository contains code used for an educational project at NUIST and SETU.

- `tasks/task1_led_display/microbit_display.py` is based on the Task 1 LED display
  example supplied with the project tutorial.
- `tasks/task2_face_recognition/K210/main.py` and
  `tasks/task3_sha256/K210/main.py` are based on the Yahboom Tiny:bit Pro
  face-recognition example: <https://www.yahboom.net/study/Tinybit-Pro/7724/>.
  The same K210 program is used for Tasks 2 and 3 because it already includes the
  enrolment, recognition and SHA-256 code.
- `tasks/task2_face_recognition/microbit/microbit_k210.py` and its Task 3 copy are the
  micro:bit UART display program supplied with the tutorial.
- `tasks/task3_sha256/PC/face_hash.py` is the host-side SHA-256 verification script
  supplied with the tutorial.

The host tests in `tests/`, the Agile artefacts in `docs/agile/`, the README and the
project reports are original additions for this project.

The KPU model files on the microSD card
(`/sd/KPU/yolo_face_detect/face_detect_320x240.kmodel`,
`/sd/KPU/face_recognization/ld5.kmodel` and
`/sd/KPU/face_recognization/feature_extraction.kmodel`) are third-party files supplied
with the hardware. They are not redistributed here. Their licences and the licences of
the MaixPy firmware, the micro:bit runtime and the Yahboom libraries remain in force.

The SHA-256 algorithm is defined in NIST FIPS 180-4. SHA-256 is used for the Task 3
digest and is not a proprietary algorithm.

No warranty is provided. This is an educational prototype, not a security product.
