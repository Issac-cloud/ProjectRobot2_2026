# Sprint Plan

The project used three time-boxed sprints. Calendar dates are deliberately shown as
project days (Day 1 to Day 7) so that the plan matches the burndown chart.

| Sprint | Timebox | Goal | Stories | Tasks |
| --- | --- | --- | --- | --- |
| Sprint 1 | 2 days (Day 1–2) | Show 1, 2 and 3 on the LED matrix and validate the robot platform | US1, US2 | 5 |
| Sprint 2 | 3 days (Day 3–5) | Enrol two faces, map them to digits and reject unknown faces | US3, US4, US5 | 6 |
| Sprint 3 | 2 days (Day 6–7) | Hash a matched template with SHA-256 and verify the output | US6, US7, US8 | 4 |

## Roles and branches

| Role | Branch | Responsibilities |
| --- | --- | --- |
| Product Owner | `product-owner` | epics, user stories, acceptance criteria, prioritisation |
| Scrum Master | `scrum-master` | sprint plan, Definition of Done, burndown, blocker removal |
| Developer | `developer` | firmware, UART parser, host tests, README |
| Integration | `main` | merge the role branches; tag the final release |

All branches are retained in the repository. The student acted in all three roles, so
each role used its own branch to keep the artefacts separate.

## Sprint 1 — LED display (2 days)

**Sprint Goal:** The robot starts with a visible digit and button A cycles 1 → 2 → 3 → 1.

**Tasks**

| ID | Task | Owner role | Estimate | Status |
| --- | --- | --- | --- | --- |
| S1-T1 | Verify the micro:bit/Tiny:bit Pro base and attach the K210 camera module | Developer | 0.5 day | Done |
| S1-T2 | Create the GitHub repository and the product-owner, scrum-master and developer branches | Scrum Master | 0.25 day | Done |
| S1-T3 | Implement the LED counter and button A handler (US1, US2) | Developer | 0.5 day | Done |
| S1-T4 | Flash and test the LED program; capture states 1, 2, 3 | Developer | 0.5 day | Done |
| S1-T5 | Update the README and record evidence | Product Owner | 0.25 day | Done |

**Sprint Review:** The LED program shows 1 at start-up and cycles correctly. The
test exposed no issues. The increment was merged to `main` on Day 2.

## Sprint 2 — Face recognition (3 days)

**Sprint Goal:** Two distinct faces can be enrolled; the micro:bit shows 1 or 2 for a
match and ? for an unknown face.

**Tasks**

| ID | Task | Owner role | Estimate | Status |
| --- | --- | --- | --- | --- |
| S2-T1 | Verify the K210 program and KPU models on the TF card; check the UART wiring | Developer | 0.5 day | Done |
| S2-T2 | Flash the micro:bit UART program and confirm incoming packets | Developer | 0.25 day | Done |
| S2-T3 | Validate the UART parser and the slot-to-digit mapping | Developer | 0.5 day | Done |
| S2-T4 | Enrol two volunteers and test duplicate-enrolment handling (US3) | Product Owner | 0.5 day | Done |
| S2-T5 | Test Face ID 1, Face ID 2, unknown face, no face and two faces in frame (US4, US5) | Developer | 0.75 day | Done |
| S2-T6 | Update documentation and capture demonstration evidence | Product Owner | 0.5 day | Done |

**Sprint Review:** Both volunteers were enrolled. Face 1 mapped to 1, face 2 to 2, an
unknown face to ?, and the digit cleared after about two seconds when the face left.
Feedback from the volunteers: hold one face at a time, keep the face steady, and avoid
strong backlighting. The increment was merged to `main` on Day 5.

## Sprint 3 — SHA-256 (2 days)

**Sprint Goal:** K1 on a matched face prints a 64-character SHA-256 digest and shows its
first 16 characters on the LCD.

**Tasks**

| ID | Task | Owner role | Estimate | Status |
| --- | --- | --- | --- | --- |
| S3-T1 | Validate the float32 packing and SHA-256 helper on the K210 | Developer | 0.5 day | Done |
| S3-T2 | Integrate the K1 hash trigger, LCD short digest and serial full digest (US6, US7) | Developer | 0.5 day | Done |
| S3-T3 | Run the host SHA-256 check and the UART parser tests (US8) | Developer | 0.25 day | Done |
| S3-T4 | Document limitations, privacy notes and update the README | Scrum Master | 0.25 day | Done |

**Sprint Review:** The LCD showed `ID 1 SHA-256 ...` and the serial console printed the
full digest. The PC check printed `True` for both determinism tests. The increment was
merged to `main` on Day 7 and tagged `v1.0.0`.

## Burndown

The daily data is in `burndown_data.csv` and the chart is in `burndown_chart.xlsx`.

| Day | Planned remaining tasks | Actual remaining tasks |
| ---: | ---: | ---: |
| 0 | 15 | 15 |
| 1 | 13 | 14 |
| 2 | 10 | 10 |
| 3 | 8 | 9 |
| 4 | 6 | 7 |
| 5 | 4 | 4 |
| 6 | 2 | 3 |
| 7 | 0 | 0 |

One task slipped on Day 1 and was recovered on Day 2; one slipped on Day 3 and was
recovered on Day 5; one slipped on Day 6 and was recovered on Day 7. All 15 tasks were
complete by Day 7.
