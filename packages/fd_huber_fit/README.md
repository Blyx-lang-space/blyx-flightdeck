# huber-fit

![Andean condor](assets/logo.png)

Fit continuous targets with unit-transition Huber loss. Clip the residual influence of large errors.

Inputs in order: x, target. Outputs in order: loss, grad.

Import this module into a Blyx program and call fd_huber_fit(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
