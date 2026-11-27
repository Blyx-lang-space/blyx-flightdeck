# listwise-fit

![Amazonian motmot](assets/logo.png)

Train a row of logits against a normalized nonnegative target distribution. Return row cross entropy and its logit gradient.

Inputs in order: x, target. Outputs in order: loss, grad.

Import this module into a Blyx program and call fd_listwise_fit(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
