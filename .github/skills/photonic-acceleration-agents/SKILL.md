---
name: photonic-acceleration-agents
description: Use when changing or reviewing this repository’s Python HTTP agent-event adapter for a configurable Mesh endpoint, its mock contract tests, timeout/configuration handling, or preserved upstream snapshot.
---

# Photonic acceleration agents

## Repository context

The npm package associated with this repository is `@alexandrepedrosaai/photonic-acceleration-agents`. The README describes the consumer as a Python HTTP adapter for agent events to a configurable Mesh endpoint. It also describes a preserved upstream snapshot and a consumer copy with handler, timeout, and configuration changes. The name does not indicate real photonic acceleration: the repository does not claim photonic or quantum execution. The upstream files are a versioned snapshot, not a demonstrated GitHub dependency.

## Workflow

1. Read `README.md` and `SOURCE.md` for the documented purpose, provenance, and limits. Check `LICENSE.md` before changing or relocating upstream-derived material.
2. Locate the task’s relevant adapter, configuration, or test files. Trace only the path needed for the requested change; do not treat the preserved upstream snapshot as the maintained consumer implementation.
3. Make the smallest change that addresses the request. Keep adapter behavior, mocked HTTP contract tests, and upstream snapshot provenance distinct. Do not invent endpoint details, configuration names, or undocumented behavior.
4. Verify at the level the task needs. For syntax-only work, use syntax or static checks on changed files only; do not imply runtime, external-service, photonic, quantum, or hardware validation. For behavior changes, use the repository’s documented mocked tests when dependencies are available and the task warrants them: `python -m unittest discover -s tests -v`. The README says these tests do not access external services.
5. Avoid benchmarks, load tests, and other expensive or hardware-affecting workloads unless the user explicitly asks. Do not claim performance or acceleration from source changes or mocked tests.

## Report

State the files changed, checks actually run and their outcomes. Distinguish syntax/static checks from mocked runtime tests. Call out unrun checks or external, hardware, and performance validation limits when relevant; never report a check as passing unless it was run.

## Zenith Training and Brainwave Inference Context

- Perform model training locally in the configured Zenith environment. Project Brainwave is an FPGA target for inference with an already-trained model; it is not a training accelerator.
- Keep training, model conversion/compatibility, and inference/deployment as separate stages. Treat Brainwave as a possible inference destination only after training has produced an identified artifact.
- Do not assume a Zenith runner, hardware details, commands, data or artifact paths, resource limits, Brainwave model format, compiler/runtime, endpoint, service, or credentials. Follow only configuration documented in the project or explicitly supplied by the user; identify missing requirements instead of guessing.
- Do not start or resume training, consume compute, incur costs, deploy, or invoke inference unless explicitly requested and the relevant authorized configuration is available. Do not claim target compatibility or successful execution without validation evidence.
- Protect datasets, checkpoints, model artifacts, and credentials; keep them in authorized locations, preserve existing outputs, and respect applicable data/model licenses and approvals.
