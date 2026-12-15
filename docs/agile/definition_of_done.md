# Definition of Done

A user story is done only when all of the following are true.

- [ ] The acceptance criteria in the product backlog are met.
- [ ] The change is committed on the `developer` branch with a clear message.
- [ ] The branch is merged into `main`; the role branches are not deleted.
- [ ] The change is tested on the real micro:bit/K210 hardware, or by the documented
      host test when the logic does not need the hardware.
- [ ] The test result is recorded (log, screenshot or test output) in `docs/`.
- [ ] The README or task README explains how to reproduce the result.
- [ ] No face image, template or digest from a real volunteer is committed to the
      repository.
- [ ] The change has been reviewed against the privacy and safety notes.

## Increment-specific checks

### Task 1 — LED display

- [ ] The display shows 1 after power-up.
- [ ] Each press of A advances 1 → 2 → 3 → 1.
- [ ] The program runs without the camera.

### Task 2 — Face recognition

- [ ] Two distinct faces can be enrolled and are not confused.
- [ ] The same face is rejected as a second enrolment.
- [ ] Face ID 1 maps to micro:bit 1 and Face ID 2 maps to micro:bit 2.
- [ ] An unmatched face shows `?` on the micro:bit and `unregistered` on the K210.
- [ ] No face produces no new symbol; the digit clears after about two seconds.
- [ ] Two faces in frame do not produce a recognition result.
- [ ] Restarting the K210 clears both enrolments.

### Task 3 — SHA-256

- [ ] K1 on a matched face shows `ID n SHA-256 <16 hex>` on the LCD.
- [ ] The serial console shows a 64-character hexadecimal digest.
- [ ] K1 on an unmatched face does not hash.
- [ ] The host check prints `True` for the same-sample and changed-byte tests.
- [ ] The limitation that SHA-256 is not encryption or anonymisation is documented.

## Sprint review checklist

- [ ] The increment is demonstrated on the hardware.
- [ ] The burndown is updated with the actual remaining tasks.
- [ ] Feedback is recorded and any change is added to the backlog.
