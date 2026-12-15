# Product Backlog

**Product:** RobotProject2 — micro:bit face recognition with an on-demand SHA-256 digest  
**Product Owner:** Si Chengyou  
**Status:** all stories accepted at the end of Sprint 3

## Epics

| Epic | Goal | Stories |
| --- | --- | --- |
| E1 — LED feedback | Give the robot a simple visual output that does not need the camera | US1, US2 |
| E2 — Face recognition | Enrol two faces and map them to digits, with an unknown state | US3, US4, US5 |
| E3 — SHA-256 hashing | Produce and inspect a fixed-length digest of a matched face template | US6, US7, US8 |

## User stories

| ID | Epic | User story | Acceptance criteria | Priority | Status |
| --- | --- | --- | --- | --- | --- |
| US1 | E1 | As a user, I want the micro:bit to show **1** when the program starts, so that I can see that it is running. | After power-up the 5×5 LED matrix shows 1. The camera is not required. | Must | Done |
| US2 | E1 | As a user, I want button **A** to cycle the display 1 → 2 → 3 → 1, so that I can choose a number. | Each press advances one step; 3 wraps to 1; the number stays visible until the next press. | Must | Done |
| US3 | E2 | As an operator, I want to enrol two different faces with **K1**, so that the robot can recognise them. | One face in view; K1 adds it; the LCD reports `Enrolled face ID 1` / `2`; the same face is not enrolled twice; restarting clears both. | Must | Done |
| US4 | E2 | As a user, I want the micro:bit to show **1** or **2** for a recognised face, so that the identity mapping is visible. | K210 `Face ID 1` → micro:bit `1`; K210 `Face ID 2` → micro:bit `2`; the digit stays while packets arrive and clears about 2 s after the face leaves. | Must | Done |
| US5 | E2 | As a user, I want an unknown face to show **?**, so that a stranger is not silently misidentified. | A detected but unmatched face produces `unregistered` on the K210 and `?` on the micro:bit. No face produces no new symbol. | Must | Done |
| US6 | E3 | As a privacy-conscious user, I want K1 on a matched face to hash its template, so that only a fixed-length digest is exposed. | Hashing is available only after two faces are enrolled and only for a matched face; the LCD shows the first 16 hex characters. | Must | Done |
| US7 | E3 | As a developer, I want the full digest on the serial console and a short digest on the LCD, so that I can verify the result. | The serial line contains a 64-character hexadecimal SHA-256 digest; the LCD shows `ID n SHA-256 <16 hex>`; K1 on an unmatched face does not hash. | Must | Done |
| US8 | E3 | As a developer, I want a host-side SHA-256 check, so that I can confirm determinism without the camera. | Fixed 64-byte sample: same input gives the same digest, a one-byte change gives a different digest; both checks print `True`. | Should | Done |

## Definition of Ready

A story is ready when the hardware is available, the acceptance criterion is observable,
and the UART packet or button sequence is known.

## Definition of Done

See `definition_of_done.md`. In short: code committed on the developer branch, merged to
`main`, tested on the real hardware (or with the documented host test for PC-only logic),
documented in the README, and evidenced by a screenshot, log or test output.

## Prioritisation

1. **LED feedback** first: it is the simplest increment and validates the micro:bit
   workflow.
2. **Face recognition** second: it delivers the main value of the project.
3. **SHA-256** third: it is a privacy extension that depends on a matched face.

The K210 program already contains the hashing code, so the Task 2 increment was tested
without the Task 3 hash trigger; the Task 3 increment validated the trigger and outputs.
