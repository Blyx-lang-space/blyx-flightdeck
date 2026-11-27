# log-cosh

![Elegant crested tinamou](assets/logo.png)

Measure robust regression error in log space and compute its bounded tanh derivative.

Inputs in order: x, target. Outputs in order: loss, grad.

Import this module into a Blyx program and call fd_log_cosh(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
