# teacher-fit

![Cuban trogon](assets/logo.png)

Distil a teacher into student logits with temperature two and the temperature-squared loss convention.

Inputs in order: student, teacher. Outputs in order: loss, grad.

Import this module into a Blyx program and call fd_teacher_fit(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
