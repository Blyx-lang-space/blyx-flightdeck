<img src="assets/flightdeck.png" alt="Flightdeck swift" width="100">

# Blyx Flightdeck

Flightdeck contains 50 composable FP32 tensor workflows written in Blyx. Export a graph for a specific batch and feature width, compile it with IREE, and invoke it on a CPU or Vulkan GPU. Each kernel exposes its state explicitly so you can reuse it in a larger training graph. The supported operations and parameters are listed below.

<!-- blyx-repository-traffic -->
[![GitHub views, clones, stars and forks for blyx-flightdeck](https://raw.githubusercontent.com/Rahulchaube1/blyxxxx/refs/heads/codex/github-traffic/cards/blyx-flightdeck.svg)](https://github.com/Rahulchaube1/blyxxxx/blob/codex/github-traffic/README.md#blyx-flightdeck)

## Run a workflow

Flightdeck 0.3.0 reports the input and output byte counts for a graph, exports one shape, or bundles several shapes into a StableHLO module. Download the executable for your platform and verify its SHA-256. [Windows x64](https://github.com/Blyx-lang-space/blyx-flightdeck/releases/download/v0.3.0/flightdeck-windows-x64.exe) · [Linux x64](https://github.com/Blyx-lang-space/blyx-flightdeck/releases/download/v0.3.0/flightdeck-linux-x64.tar.gz) · [macOS Arm64](https://github.com/Blyx-lang-space/blyx-flightdeck/releases/download/v0.3.0/flightdeck-macos-arm64.tar.gz) · [Checksums](https://github.com/Blyx-lang-space/blyx-flightdeck/releases/download/v0.3.0/SHA256SUMS)

With Homebrew on Apple Silicon macOS or x86-64 Linux, run `brew install rahulchaube1/blyx/flightdeck`. On Windows x64, add the Blyx bucket to Scoop once and install the same `flightdeck` command.

```powershell
scoop bucket add blyx https://github.com/Rahulchaube1/scoop-blyx
scoop install blyx/flightdeck
```

Run `flightdeck --version` to check your installation and `flightdeck list` to see the 50 workflow names. To build the exporter yourself, run `blyxc build main.blyx -o flightdeck` with the Blyx 0.2.3 numerical toolchain, Rust and a linker. The standalone exporter writes StableHLO without a compiler installed. To execute the exported graph, install IREE with `python -m pip install iree-base-compiler==3.14.0 iree-base-runtime==3.14.0`. Ensure the IREE tools are on PATH. GPU execution requires a Vulkan-capable driver.

```sh
flightdeck logistic-loss 1 4 > loss.mlir
iree-compile loss.mlir --iree-hal-target-backends=vulkan-spirv -o loss.vmfb
iree-run-module --device=vulkan --module=loss.vmfb --function=main --input="1x4xf32=0 0 0 0" --input="1x4xf32=0 1 0 1"
```

On Windows rename the downloaded executable to `flightdeck.exe`. The Linux and macOS archives contain an executable named `flightdeck`. Use `./flightdeck` on Unix or `.\flightdeck.exe` in PowerShell for a local executable. The redirection above assumes a UTF-8 shell (PowerShell 7.4+ or cmd on Windows). For CPU use `--iree-hal-target-backends=llvm-cpu` and `--device=local-task`. With zero logits the first output is 0.693147 at each coordinate. The second is [0.5, -0.5, 0.5, -0.5].

Every argument and output has shape [rows, width]. Reductions apply to the width axis and repeat their result across the row. Supply scalar hyperparameters as filled tensors. Width and row count must be positive, each at most 1,048,576, with at most 16,777,216 elements in a tensor. Finite inputs and valid task-specific ranges are the caller’s responsibility. Large exponents or accumulated squared norms can overflow FP32. Quantization workflows simulate rounding and reconstruction in FP32 storage.

## Install one workflow

Nest can install an individual module and its reviewed example. From a clean directory, run the following commands to export the example graph.

```sh
nest demo fd_masked_attention@0.3.0
blyxc native-run fd_masked_attention-demo/main.blyx
```

Use `nest add fd_masked_attention@0.3.0` in an existing Blyx project to import the module. The editor bundles the workflow sources and adds **Blyx Flightdeck: Open Training Workflow** to the Command Palette. [Nest package](https://nest.blyx-lang.space/packages/fd_masked_attention.html) · [Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=RahulChaube.blyx-flightdeck) · [Open VSX](https://open-vsx.org/extension/RahulChaube/blyx-flightdeck)

## Validation

The 0.2.1 Windows download exported every workflow at shapes `2x3`, `1x4`, `2x3`. Each of the 50 modules kept one function per distinct shape. We ran all 100 functions with two input sets on an Intel Core i5-12450H CPU and Intel UHD Vulkan GPU. Each device produced 472 output tensors containing 2,360 FP32 values. The largest absolute difference from the float64 reference was 0.000007475 on either device. [Numerical results and binary checksum](results/bundles-0.2.1.json) · [Run the same comparisons](verification/README.md)

All 50 workflows ran at shapes 1×1, 2×7 and 3×64 with two deterministic input sets per shape on an Intel UHD Vulkan GPU and on the IREE CPU backend. The NumPy references evaluate the specified formulas in float64. Tests allow 4e-5 absolute and relative error. A separate synthetic classifier trained 80 full-batch steps on 32 examples and classified 230 of 256 held-out examples correctly on each backend. No throughput or cross-device speedup is claimed.

[Measurements](results/) · [Reproduction scripts](verification/) · [Walkthrough](https://www.blyx-lang.space/articles/flightdeck) · [Workflow directory](https://www.blyx-lang.space/frameworks/flightdeck)

## Workflows


### Training objectives

| Workflow | Inputs in order | Outputs in order | Purpose |
| --- | --- | --- | --- |
| [logistic-loss](logistic_loss.blyx) | x, target | loss, grad | Compute stable binary cross entropy from logits and its derivative. Supply binary or soft targets in [0,1]. |
| [huber-fit](huber_fit.blyx) | x, target | loss, grad | Fit continuous targets with unit-transition Huber loss. Clip the residual influence of large errors. |
| [pseudo-huber](pseudo_huber.blyx) | x, target | loss, grad | Use a smooth robust regression objective and its bounded influence function with scale one. |
| [quantile-fit](quantile_fit.blyx) | x, target, tau | loss, grad | Train conditional quantiles with pinball loss. Supply a quantile between zero and one. Use zero subgradient at a tie. |
| [log-cosh](log_cosh.blyx) | x, target | loss, grad | Measure robust regression error in log space and compute its bounded tanh derivative. |
| [squared-hinge](squared_hinge.blyx) | x, label | loss, grad | Train a margin classifier with labels minus one or plus one and a squared margin deficit. |
| [poisson-fit](poisson_fit.blyx) | x, target | loss, grad | Fit nonnegative counts using a log-rate prediction. Returns Poisson NLL without the target-only factorial term and the log-rate gradient. |
| [cauchy-fit](cauchy_fit.blyx) | x, target | loss, grad | Downweight large regression residuals using a unit-scale Cauchy objective. |
| [pairwise-rank](pairwise_rank.blyx) | winner, loser | loss, preferred_grad, rejected_grad | Train a pairwise ranker on preferred and rejected scores and return both gradients. |
| [listwise-fit](listwise_fit.blyx) | x, target | loss, grad | Train a row of logits against a normalized nonnegative target distribution. Return row cross entropy and its logit gradient. |
| [teacher-fit](teacher_fit.blyx) | student, teacher | loss, grad | Distil a teacher into student logits with temperature two and the temperature-squared loss convention. |
| [brier-fit](brier_fit.blyx) | x, target | loss, grad | Score binary probability calibration from logits with the Brier loss and its chain-rule gradient. |
| [dice-fit](dice_fit.blyx) | prediction, target | loss, grad | Compute smoothed soft Dice loss over a row and its probability-space gradient. Use targets and predictions in [0,1]. |
| [cosine-fit](cosine_fit.blyx) | x, target | loss, grad | Train an embedding direction against a target row. A squared-norm epsilon stabilizes empty signal. |

### Optimizer steps

| Workflow | Inputs in order | Outputs in order | Purpose |
| --- | --- | --- | --- |
| [momentum-step](momentum_step.blyx) | weight, grad, velocity, lr | updated, next_velocity | Advance weights and their velocity with classical momentum 0.9. Supply the learning rate as an input. |
| [nesterov-step](nesterov_step.blyx) | weight, grad, velocity, lr | updated, next_velocity | Advance a momentum buffer and apply the look-ahead gradient used by Nesterov SGD. Momentum is 0.9. |
| [adagrad-step](adagrad_step.blyx) | weight, grad, accumulator, lr | updated, next_sum | Accumulate squared gradients and normalize each parameter update by its own history. |
| [rmsprop-step](rmsprop_step.blyx) | weight, grad, variance, lr | updated, next_var | Smooth squared gradients with decay 0.99 and update parameters with a scale-adjusted step. |
| [adamw-step](adamw_step.blyx) | weight, grad, moment, variance, lr, decay, correction1, correction2 | updated, m, v | Apply AdamW with decoupled decay, beta1=0.9 and beta2=0.999. Pass bias denominators 1-beta^step and nonnegative second moments. |
| [lion-step](lion_step.blyx) | weight, grad, moment, lr, decay | updated, m | Use a signed interpolated momentum update and decoupled weight decay. The persistent buffer uses beta2=0.99. |
| [amsgrad-step](amsgrad_step.blyx) | weight, grad, moment, variance, previous_max, lr, correction1, correction2 | updated, m, v, vmax | Track the maximum uncorrected second moment for AMSGrad and apply the bias-corrected step. |
| [adadelta-step](adadelta_step.blyx) | weight, grad, variance, update_energy, lr | updated, v, u | Track gradient and update energies for AdaDelta with decay 0.95. Return both histories for the next batch. |
| [lars-step](lars_step.blyx) | weight, grad, lr, decay | updated, trust | Scale each parameter row by a LARS trust ratio before an SGD step. Zero norms fall back to unit scaling. |
| [lookahead-sync](lookahead_sync.blyx) | fast, slow, alpha | next_slow, correction | Synchronize fast and slow weights at a caller-selected Lookahead boundary and measure the correction. |

### Transformer activations and backward passes

| Workflow | Inputs in order | Outputs in order | Purpose |
| --- | --- | --- | --- |
| [rmsnorm-backward](rmsnorm_backward.blyx) | x, gain, upstream | y, dx, dg | Apply row RMS normalization with per-feature gain and return the input gradient and per-row gain contribution. |
| [layernorm-backward](layernorm_backward.blyx) | x, gain, bias, upstream | y, dx, dg | Normalize each embedding row, add affine gain and bias, and propagate an upstream derivative. Sum gain contributions across rows externally. |
| [swiglu-backward](swiglu_backward.blyx) | x, gate, upstream | y, dx, dg | Run a SwiGLU gate and return gradients to both halves of a transformer feed-forward projection. |
| [geglu-backward](geglu_backward.blyx) | x, gate, upstream | y, dx, dg | Use a tanh-approximate GELU gate and propagate both value and gate derivatives. |
| [reglu-backward](reglu_backward.blyx) | x, gate, upstream | y, dx, dg | Route feed-forward activations through a ReLU gate. At a zero gate choose the zero subgradient. |
| [rope-pairs](rope_pairs.blyx) | even, odd, cosine, sine, grad_even, grad_odd | out_even, out_odd, dx_even, dx_odd | Rotate even and odd feature pairs with supplied sine and cosine tables and backpropagate to the input pair. |
| [softmax-backward](softmax_backward.blyx) | x, upstream | p, dx | Normalize attention scores along each row and compute the softmax vector-Jacobian product. |
| [logsoftmax-backward](logsoftmax_backward.blyx) | x, upstream | logp, dx | Compute stable log probabilities and propagate an upstream derivative through row log-softmax. |
| [masked-attention](masked_attention.blyx) | x, mask, upstream | p, dx | Normalize only unmasked attention scores and propagate through allowed positions. Fully masked rows return zeros. Use a binary mask. |
| [residual-rms](residual_rms.blyx) | x, residual, gain | stream, normalized | Fuse a residual addition with pre-normalization and return the combined residual stream and scaled output. |
| [unit-embeddings](unit_embeddings.blyx) | x, upstream | unit, dx | Normalize retrieval embeddings to near-unit length and differentiate a row objective through the normalization. |
| [glu-backward](glu_backward.blyx) | x, gate, upstream | y, dx, dg | Apply a sigmoid gate and return both activation and gate gradients for a gated linear unit. |

### Training stability and compression

| Workflow | Inputs in order | Outputs in order | Purpose |
| --- | --- | --- | --- |
| [clip-row-grad](clip_row_grad.blyx) | grad, bound | clipped, norm | Clip each gradient row to a supplied positive L2 bound. Repeat the same bound across features in a row. |
| [centralize-grad](centralize_grad.blyx) | grad | centered, rms | Subtract each filter row’s mean gradient and measure its remaining RMS magnitude. |
| [adaptive-clip](adaptive_clip.blyx) | weight, grad, factor | clipped, scale | Clip a gradient relative to the parameter-row norm. Supply a positive clipping factor fixed within the row. |
| [gradient-conflict](gradient_conflict.blyx) | first, second | projected, dot | Project one task gradient away from a conflicting task gradient. Output the projected gradient and original row dot product. |
| [weighted-accumulation](weighted_accumulation.blyx) | first, second, count1, count2 | merged, count | Merge two per-example mean gradients using their counts, then emit the merged mean and new count. Nonnegative counts are row constants. |
| [teacher-ema](teacher_ema.blyx) | teacher, student, decay | updated, gap | Advance an exponential-moving-average teacher and track the mean squared gap from the current student. Decay lies in [0,1]. |
| [int8-roundtrip](int8_roundtrip.blyx) | x | code, decoded, scale | Simulate symmetric per-row INT8 weight quantization with nearest-even rounding. Return FP32 codes, reconstruction and scale for error analysis. |
| [affine-quantize](affine_quantize.blyx) | x | code, decoded, zero, scale | Simulate 8-bit asymmetric activation quantization with zero included in the range and integer zero point. Outputs use FP32 storage. |
| [error-feedback](error_feedback.blyx) | grad, residual | sent, carry, scale | Compress a gradient to one sign and one row scale and carry the untransmitted residual to the next step. |
| [ternary-compress](ternary_compress.blyx) | grad, threshold | code, decoded, scale | Threshold small gradient coordinates and reconstruct retained signs with their mean absolute magnitude. Supply a nonnegative per-row threshold. |

### Inference and model diagnostics

| Workflow | Inputs in order | Outputs in order | Purpose |
| --- | --- | --- | --- |
| [logit-ensemble](logit_ensemble.blyx) | first, second, alpha | mixture, entropy | Ensemble two model distributions by a probability-space mixture. Supply a row-constant mixing weight in [0,1]. |
| [guidance-mix](guidance_mix.blyx) | conditional, unconditional, strength | guided, rms | Apply classifier-free guidance and report the RMS size of the conditional correction relative to the unconditional prediction. |
| [policy-ratio](policy_ratio.blyx) | new_logp, old_logp, advantage, radius | loss, fraction | Compute the clipped PPO surrogate and clipping fraction using sampled-token log probabilities. Supply a fixed positive clip radius in each row. |
| [preference-dpo](preference_dpo.blyx) | policy_win, policy_lose, ref_win, ref_lose, beta | loss, grad | Score a preferred/rejected response pair against a reference policy. Return the DPO loss and gradient to the policy log-ratio. |

## Maintainer

Rahul Chaube · [GitHub](https://github.com/Rahulchaube1) · [LinkedIn](https://www.linkedin.com/in/rahulchaube1) · [Blyx](https://www.blyx-lang.space) · [GitHub Sponsors](https://github.com/sponsors/Rahulchaube1) · [Buy Me a Coffee](https://buymeacoffee.com/rahulchaube)

<!-- flightdeck-installed-graph-checks -->
## Verify an installed graph

The 50 Flightdeck packages each include a native Blyx verification command. After extracting, for example, the AdamW step archive from Nest, run the following in its top-level directory.

```sh
blyxc native-run vendor/fd_adamw_step/verify_install.blyx
```

The command checks the declared tensor signature, emitted operation, return values and dimension boundaries. Exit status 0 means every assertion passed. On failure it writes the numbered case and its description to standard error and exits with status 1. Each package README gives its own import path.

A program can also call `fd_adamw_step_graph(rows, width)` to receive the entire StableHLO module as a string, including its final newline. Every graph package exports its corresponding `_graph` function. The existing `fd_adamw_step(rows, width)` API streams the same valid module to standard output.

<!-- blyx-batch-api -->
## Multi-shape modules

The 0.2.1 aggregate exporter accepts the same workflow names as the single-shape command. This command writes one module containing `@main_2x3` and `@main_1x4`. Repeating a shape preserves the original order and emits that function only once.

```sh
flightdeck bundle adamw-step 2x3 1x4 2x3 > optimizer.mlir
iree-compile optimizer.mlir --iree-hal-target-backends=llvm-cpu -o optimizer.vmfb
```

Use positive decimal dimensions without leading zeroes in shape names. The aggregate exporter applies its 16,777,216-element limit to each tensor. Invalid requests exit with status 2 and leave standard output empty. The Windows, Linux and macOS builds each compare all 50 aggregate exports with the corresponding package's output for the same shapes.

Each of the 50 packages under `packages/fd_*` includes a `batch.blyx` module. Its `*_shape_bundle` function accepts an argument list of canonical `ROWSxWIDTH` values and returns a single StableHLO module with one function per distinct shape. Every package also has a `batch_cli.blyx` entry that emits the module or exits with code 2 for incorrect dimensions.

For example, run `blyxc native-run packages/fd_adamw_step/batch_cli.blyx -- 2x3 1x4 2x3 > optimizer.mlir` to export AdamW at two shapes. The entry points are `@main_2x3` and `@main_1x4`.

<!-- blyx-window-api -->
## Plan the logical I/O for one export

Run `flightdeck plan adamw-step 2 3`. The command prints a TSV header and a row containing 192 input bytes, 72 output bytes and 264 bytes in total. These counts follow the exported FP32 signature. Intermediates, aliasing and runtime workspaces can change device peak memory.

Each package also exports `*_io_bytes` and `*_budget_bundle` from its `window.blyx` module. The latter checks each requested shape independently against one supplied byte ceiling and validates the whole request before emission. An accepted request produces the same multi-shape module as the ordinary export.

## Choose a shape within a memory budget

Run `flightdeck peak-io adamw-step 2x3 3x4 2x3` to get `528` bytes. AdamW declares eight inputs and three results for each shape. The largest shape has twelve FP32 elements in each tensor, so the calculation is 11 × 12 × 4. The command validates all shapes before printing. The estimate covers the declared tensors for one call. Runtime allocations and intermediate storage can change device memory use.
