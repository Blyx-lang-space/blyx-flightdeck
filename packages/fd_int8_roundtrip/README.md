# int8-roundtrip

![Red-throated caracara](assets/logo.png)

Simulate symmetric per-row INT8 weight quantization with nearest-even rounding. Return FP32 codes, reconstruction and scale for error analysis.

Inputs in order: x. Outputs in order: code, decoded, scale.

Import this module into a Blyx program and call fd_int8_roundtrip(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
