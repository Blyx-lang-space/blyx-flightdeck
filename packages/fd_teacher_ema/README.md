# teacher-ema

![Whale-headed stork chick](assets/logo.png)

Advance an exponential-moving-average teacher and track the mean squared gap from the current student. Decay lies in [0,1].

Inputs in order: teacher, student, decay. Outputs in order: updated, gap.

Import this module into a Blyx program and call fd_teacher_ema(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
