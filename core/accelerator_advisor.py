"""Optional hardware accelerator detection (CUDA GPU & NPU) with skills-only CPU fallback."""

from __future__ import annotations

import importlib.util
from dataclasses import dataclass, field


@dataclass(frozen=True)
class AcceleratorProfile:
    """Detected optional compute accelerators and active GT-OMNI execution profile."""

    cuda_available: bool = False
    cuda_device_count: int = 0
    cuda_devices: tuple[str, ...] = field(default_factory=tuple)
    npu_available: bool = False
    npu_backends: tuple[str, ...] = field(default_factory=tuple)
    execution_profile: str = "SKILLS_ONLY_CPU"
    notes: tuple[str, ...] = field(default_factory=tuple)

    def to_dict(self) -> dict[str, object]:
        return {
            "cuda_available": self.cuda_available,
            "cuda_device_count": self.cuda_device_count,
            "cuda_devices": list(self.cuda_devices),
            "npu_available": self.npu_available,
            "npu_backends": list(self.npu_backends),
            "execution_profile": self.execution_profile,
            "notes": list(self.notes),
        }


def _detect_cuda() -> tuple[bool, int, tuple[str, ...]]:
    """Safely probe PyTorch CUDA availability without failing on CPU-only systems."""
    if importlib.util.find_spec("torch") is None:
        return False, 0, ()
    try:
        import torch  # type: ignore

        if not torch.cuda.is_available():
            return False, 0, ()
        count = int(torch.cuda.device_count())
        names = tuple(str(torch.cuda.get_device_name(idx)) for idx in range(count))
        return count > 0, count, names
    except Exception:
        return False, 0, ()


def _detect_npu() -> tuple[bool, tuple[str, ...]]:
    """Safely probe NPU-capable runtimes (OpenVINO NPU, ONNX Runtime DirectML/QNN, Intel NPU)."""
    backends: list[str] = []

    if importlib.util.find_spec("openvino") is not None:
        try:
            import openvino as ov  # type: ignore

            core = ov.Core()
            devices = [str(d).upper() for d in core.available_devices]
            if any("NPU" in d for d in devices):
                backends.append("openvino:NPU")
        except Exception:
            pass

    if importlib.util.find_spec("onnxruntime") is not None:
        try:
            import onnxruntime as ort  # type: ignore

            providers = set(ort.get_available_providers())
            for provider_name, label in (
                ("QNNExecutionProvider", "onnxruntime:QNN-NPU"),
                ("OpenVINOExecutionProvider", "onnxruntime:OpenVINO"),
                ("VitisAIExecutionProvider", "onnxruntime:VitisAI-NPU"),
                ("DmlExecutionProvider", "onnxruntime:DirectML"),
            ):
                if provider_name in providers:
                    backends.append(label)
        except Exception:
            pass

    if importlib.util.find_spec("intel_npu_acceleration_library") is not None:
        backends.append("intel_npu_acceleration_library")

    if importlib.util.find_spec("torch_directml") is not None:
        backends.append("torch_directml")

    return len(backends) > 0, tuple(backends)


def resolve_execution_profile(cuda_available: bool, npu_available: bool) -> str:
    """Return canonical execution profile name from accelerator flags."""
    if cuda_available and npu_available:
        return "CUDA_AND_NPU"
    if cuda_available:
        return "CUDA_GPU"
    if npu_available:
        return "NPU"
    return "SKILLS_ONLY_CPU"


def detect_accelerators(
    force_cuda: bool | None = None,
    force_npu: bool | None = None,
) -> AcceleratorProfile:
    """Detect optional CUDA GPUs and NPUs, defaulting cleanly to SKILLS_ONLY_CPU."""
    cuda_ok, cuda_count, cuda_names = _detect_cuda()
    if force_cuda is not None:
        cuda_ok = force_cuda
        cuda_count = cuda_count if (force_cuda and cuda_count > 0) else (1 if force_cuda else 0)
        cuda_names = cuda_names if (force_cuda and cuda_names) else (("Simulated CUDA Device",) if force_cuda else ())

    npu_ok, npu_backends = _detect_npu()
    if force_npu is not None:
        npu_ok = force_npu
        npu_backends = npu_backends if (force_npu and npu_backends) else (("Simulated NPU Backend",) if force_npu else ())

    profile = resolve_execution_profile(cuda_ok, npu_ok)
    notes: list[str] = []

    if cuda_ok:
        if cuda_count >= 2:
            notes.append(
                f"Detected {cuda_count} CUDA GPU(s) ({', '.join(cuda_names)}): treat each GPU's VRAM as an independent pool (e.g., 2x16 GB T4 != 32 GB contiguous)."
            )
        else:
            notes.append(f"Detected CUDA GPU ({', '.join(cuda_names)}): FP16/AMP and GPU-accelerated workflows enabled.")
    if npu_ok:
        notes.append(
            f"Detected NPU runtime backend(s) ({', '.join(npu_backends)}): INT8/FP16 quantized inference acceleration available."
        )
    if not cuda_ok and not npu_ok:
        notes.append(
            "No CUDA GPU or NPU detected: running GT-OMNI in SKILLS_ONLY_CPU mode (full command orchestration, planning, verification, and skills require no hardware accelerator)."
        )

    return AcceleratorProfile(
        cuda_available=cuda_ok,
        cuda_device_count=cuda_count,
        cuda_devices=cuda_names,
        npu_available=npu_ok,
        npu_backends=npu_backends,
        execution_profile=profile,
        notes=tuple(notes),
    )


def recommend_workload_strategy(profile: AcceleratorProfile) -> dict[str, str]:
    """Provide professional backend & precision recommendations for the active profile."""
    if profile.execution_profile == "CUDA_AND_NPU":
        return {
            "execution_profile": profile.execution_profile,
            "primary_compute": "CUDA GPU for training/heavy batch inference; NPU for low-power always-on quantized inference",
            "recommended_precision": "FP16 AMP on CUDA (Turing+); INT8/FP16 on NPU",
            "fallback": "GT-OMNI skills and orchestration run purely on CPU",
        }
    if profile.execution_profile == "CUDA_GPU":
        return {
            "execution_profile": profile.execution_profile,
            "primary_compute": "CUDA GPU (DDP or per-device device_map when multi-GPU)",
            "recommended_precision": "FP16 AMP + GradScaler (or INT8/NF4 quantization within per-GPU VRAM cap)",
            "fallback": "GT-OMNI skills and orchestration run purely on CPU",
        }
    if profile.execution_profile == "NPU":
        return {
            "execution_profile": profile.execution_profile,
            "primary_compute": f"NPU via {', '.join(profile.npu_backends)}",
            "recommended_precision": "INT8 / FP16 static-shape ONNX or OpenVINO IR models",
            "fallback": "GT-OMNI skills and orchestration run purely on CPU",
        }
    return {
        "execution_profile": "SKILLS_ONLY_CPU",
        "primary_compute": "CPU + GT-OMNI Reusable Skills (zero GPU/NPU dependency)",
        "recommended_precision": "N/A (orchestration, research, coding, cyber, and verification run on CPU)",
        "fallback": "Portable GPU/NPU plans generated as templates for future accelerated hosts",
    }
