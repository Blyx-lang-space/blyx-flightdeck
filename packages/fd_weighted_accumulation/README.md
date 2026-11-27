# weighted-accumulation

![American bittern](assets/logo.png)

Merge two per-example mean gradients using their counts, then emit the merged mean and new count. Nonnegative counts are row constants.

Inputs in order: first, second, count1, count2. Outputs in order: merged, count.

Import this module into a Blyx program and call fd_weighted_accumulation(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
