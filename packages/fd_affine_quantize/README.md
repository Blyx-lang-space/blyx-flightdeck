# affine-quantize

![Cream-colored courser](assets/logo.png)

Simulate 8-bit asymmetric activation quantization with zero included in the range and integer zero point. Outputs use FP32 storage.

Inputs in order: x. Outputs in order: code, decoded, zero, scale.

Import this module into a Blyx program and call fd_affine_quantize(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
