# cauchy-fit

![Cape petrel](assets/logo.png)

Downweight large regression residuals using a unit-scale Cauchy objective.

Inputs in order: x, target. Outputs in order: loss, grad.

Import this module into a Blyx program and call fd_cauchy_fit(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
