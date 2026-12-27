# GT-OMNI AI, CUDA GPU & NPU Framework

## Core Principle (Optional Hardware, Skills-First Default)
**GT-OMNI does NOT require a GPU or NPU.**
- When **CUDA GPU** and/or **NPU** hardware is detected, GT-OMNI switches to `CUDA_GPU`, `NPU`, or `CUDA_AND_NPU` execution profile and activates professional hardware-specific optimization guidance.
- When neither GPU nor NPU is present, GT-OMNI seamlessly uses **`SKILLS_ONLY_CPU`** mode—running the command registry, parser, orchestrator, CLI, verification engine, and reusable agent skills purely on CPU.

## Optional NPU Acceleration Support
When an NPU runtime is present (`OpenVINO NPU`, `ONNX Runtime QNN/DirectML/VitisAI`, or `intel_npu_acceleration_library`):
- Prefer static-shape `INT8` or `FP16` quantized ONNX / OpenVINO IR graphs suited for low-power inference.
- Keep orchestration, verification, and text workflows on CPU via GT-OMNI skills.

## Optional Kaggle Dual-T4 Workload Guidelines
When planning or running optional PyTorch/CUDA workloads on Kaggle:
- **Hardware Reality:** `2 x NVIDIA Tesla T4` provides **two separate ~16 GB VRAM devices (`cuda:0` and `cuda:1`)**, **NOT one contiguous 32 GB memory pool**.
- **Usable Headroom:** Reserve ~1.5–2.0 GB per GPU for CUDA context and allocator fragmentation (~14.0–14.5 GB practical usable target per device).
- **Precision (`/FP16-MIXED`):** Tesla T4 (Turing, SM 7.5) accelerates `FP16` via Tensor Cores using `torch.amp.autocast('cuda', dtype=torch.float16)` + `GradScaler`. Do not assume native `BF16` hardware acceleration.
- **Quantization (`/QUANT-PROFILE`):** Evaluate INT8 or NF4 4-bit quantization compatibility on SM 7.5 before deployment.
- **Placement (`/DUAL-T4`, `/DATA-PARALLEL`):** Use DDP if a single model replica + activations + optimizer fit cleanly inside one 16 GB T4; otherwise shard layers across devices with `device_map`.
- **Stability & Benchmarking (`/CUDA-PREFLIGHT`, `/VRAM-BUDGET`, `/GPU-BENCHMARK`, `/OOM-RECOVERY`, `/CKPT-RESUME`):** Always warm up before timing with `torch.cuda.synchronize()`, log per-GPU `max_memory_allocated`, implement micro-batch backoff on OOM, and write checkpoints atomically.
