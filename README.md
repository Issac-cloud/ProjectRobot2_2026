# ProjectRobot2_2026 — Using Agile with a micro:bit Robot: Face Recognition

**Student:** Si Chengyou  
**NUIST ID:** 202483890019  
**SETU ID:** 20114322  
**Module:** Project Semester 5 (IoT)  
**Repository:** https://github.com/Issac-cloud/ProjectRobot2_2026

This repository contains the source code, Agile artefacts and test evidence for three
increments built on a BBC micro:bit V2 robot with a Yahboom Tiny:bit Pro base and a K210
vision module.

| Task | Increment | Main files |
| --- | --- | --- |
| 1 | Show 1, 2 and 3 on the micro:bit LED matrix; button A cycles the number | `tasks/task1_led_display/` |
| 2 | Enrol up to two faces and map Face ID 1/2 to micro:bit digits 1/2; unknown face shows `?` | `tasks/task2_face_recognition/` |
| 3 | Hash a matched face template with SHA-256 on K1; show 16 hex characters on the LCD and the full digest on the serial console | `tasks/task3_sha256/` |

The K210 program is the **same** program for Tasks 2 and 3: it already contains the
enrolment, recognition and SHA-256 code. The micro:bit program for Tasks 2 and 3 is also
shared. Task 1 uses a **different** micro:bit program (it does not use the K210 camera).

## Hardware

- BBC micro:bit V2
- Yahboom Tiny:bit Pro expansion board / wheeled base
- Yahboom K210 camera module (camera, LCD, K1 button, microSD card)
- microSD card with the original KPU models in `/sd/KPU/face_recognization/` and `/sd/KPU/yolo_face_detect/`
- Battery pack and USB cables
- Optional: a PC with a serial terminal for the full SHA-256 digest

The robot can stay stationary for all three tasks. The camera faces the user; no motor
commands are used in this project.

## Repository layout

```
ProjectRobot2_2026/
├── README.md
├── NOTICE.md
├── docs/
│   ├── agile/
│   │   ├── product_backlog.md
│   │   ├── sprint_plan.md
│   │   ├── definition_of_done.md
│   │   └── burndown_chart.xlsx
│   ├── test_evidence.txt
│   └── figures/
├── tasks/
│   ├── task1_led_display/
│   ├── task2_face_recognition/
│   └── task3_sha256/
└── tests/
    ├── microbit.py
    └── test_uart_parser.py
```

## Flashing and running

### Task 1 — LED display

1. Open `tasks/task1_led_display/microbit_display.py` at <https://python.microbit.org/>.
2. Connect the micro:bit by USB and flash the file.
3. Power the robot. The display starts at **1**.
4. Press **A** three times to see **2**, **3** and **1** again. The camera is not needed.

If the micro:bit currently has the Task 2/3 program, this program must be flashed first
for the Task 1 demonstration, then the Task 2/3 program must be flashed again.

### Tasks 2 and 3 — face recognition and hashing

1. Back up the original `main.py` on the K210 TF card.
2. Copy `tasks/task2_face_recognition/K210/main.py` to the root of the TF card. Keep the
   original KPU models on the card.
3. Flash `tasks/task2_face_recognition/microbit/microbit_k210.py` to the micro:bit with
   <https://python.microbit.org/>.
4. Check the UART link: micro:bit **P1 TX** to K210 RX, micro:bit **P2 RX** to K210 TX,
   common ground, **115200 baud**.
5. Restart the robot. The K210 LCD shows the camera view when the models have loaded.
6. Show one face at a time and press **K1** to enrol two different people. The LCD shows
   `Enrolled face ID 1` and `Enrolled face ID 2`. Restarting the K210 clears both
   enrolments.
7. Show an enrolled face. The box turns green and the LCD shows `Face ID 1` or
   `Face ID 2`; the micro:bit shows the matching digit **1** or **2**.
8. Show an unknown face. The LCD shows `unregistered` and the micro:bit shows **?**.
   With no face in view, the micro:bit clears its digit after about two seconds.
9. For Task 3, show a matched face (green box) and press **K1**. The LCD shows
   `ID 1 SHA-256 <first 16 hex characters>`; the full 64-character digest is printed on
   the K210 serial console. Open the K210 USB serial port at **115200 8N1** to see it.
10. Optional host-side check: run `python tasks/task3_sha256/PC/face_hash.py` with
    Python 3. The script uses fixed bytes, not camera input, and prints `True` for both
    determinism checks.

The K210 code is shared by Tasks 2 and 3; it does not need to be flashed twice.

## UART protocol

The K210 sends one of these frames after a face detection result:

| Frame | Meaning | micro:bit display |
| --- | --- | --- |
| `$08Y00,#` | Matched face in slot 0 | `1` |
| `$08Y01,#` | Matched face in slot 1 | `2` |
| `$08N,#` | Face detected but not matched | `?` |
| `#` | No face detected | No new symbol; the current digit clears after 2 s |

The micro:bit parser strips `$` and `#`, checks the `08` prefix and the `Y` flag, and
reads the two slot digits. `DIGITS = "123"` supports a third slot, but
`ENROLLMENT_LIMIT = 2` means the face pipeline only produces slots 0 and 1.

## Tests

From the repository root:

```powershell
python tests/test_uart_parser.py
python tasks/task3_sha256/PC/face_hash.py
```

`tests/test_uart_parser.py` imports the real micro:bit program with a small CPython stub
and checks ten UART packets, the slot-to-digit mapping, and that the Task 2 and Task 3
firmware files are identical. The last test run passed 12 of 12 checks. The captured
output is in `docs/test_evidence.txt`.

## Agile roles and branches

The student acted as Product Owner, Scrum Master and Developer. Each role used a separate
Git branch; the branches were merged into `main` and are retained:

| Branch | Role | Main artefacts |
| --- | --- | --- |
| `product-owner` | Product Owner | epics, user stories, acceptance criteria, backlog |
| `scrum-master` | Scrum Master | sprint plan, Definition of Done, burndown workbook |
| `developer` | Developer | firmware, UART parser, host tests, README |
| `main` | Integration | merged increments and release tag `v1.0.0` |

The three timeboxes were: Sprint 1 (2 days, LED display), Sprint 2 (3 days, face
recognition) and Sprint 3 (2 days, SHA-256 hashing). The burndown data and chart are in
`docs/agile/burndown_chart.xlsx`.

## Privacy and safety notes

- No face images are written to the SD card. Camera frames and feature templates are
  processed in RAM. The SD card stores the KPU models, not biometric data.
- Restarting the K210 clears the two enrolled templates.
- The SHA-256 digest is a fingerprint of the feature vector, not encryption or
  anonymisation. It is printed to the LCD and serial console; do not log it for real
  users without a lawful basis and a retention plan.
- This is an educational demonstrator. It has no liveness detection and must not be used
  as an access-control or surveillance system.
- Use the robot only with the consent of the people in front of the camera. Do not leave
  it running unattended.

## Attribution

The K210 face-recognition program is based on the Yahboom Tiny:bit Pro face-recognition
example: <https://www.yahboom.net/study/Tinybit-Pro/7724/>. The micro:bit UART parser,
host tests, Agile artefacts and project documentation were added for this project. The
KPU model files are supplied with the hardware and are not redistributed in this
repository. See `NOTICE.md`.

## Demo video

The five-minute presentation video is uploaded to Bilibili. The URL is included in the
Technical Report cover page and in the report's Video Presentation section.
