# poisson-fit

![New Zealand kaka](assets/logo.png)

Fit nonnegative counts using a log-rate prediction. Returns Poisson NLL without the target-only factorial term and the log-rate gradient.

Inputs in order: x, target. Outputs in order: loss, grad.

Import this module into a Blyx program and call fd_poisson_fit(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
