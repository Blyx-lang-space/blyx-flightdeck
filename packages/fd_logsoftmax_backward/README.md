# logsoftmax-backward

![Spangled drongo](assets/logo.png)

Compute stable log probabilities and propagate an upstream derivative through row log-softmax.

Inputs in order: x, upstream. Outputs in order: logp, dx.

Import this module into a Blyx program and call fd_logsoftmax_backward(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
