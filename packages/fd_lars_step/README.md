# lars-step

![Red-necked avocet](assets/logo.png)

Scale each parameter row by a LARS trust ratio before an SGD step. Zero norms fall back to unit scaling.

Inputs in order: weight, grad, lr, decay. Outputs in order: updated, trust.

Import this module into a Blyx program and call fd_lars_step(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
