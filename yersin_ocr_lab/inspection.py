"""Read model metadata and validate the graph without running it."""

from dataclasses import dataclass
from pathlib import Path

import onnx
from google.protobuf.message import DecodeError


@dataclass(frozen=True)
class ModelInfo:
    ir_version: int
    nodes: int
    inputs: int
    outputs: int


def inspect_model(path: Path) -> ModelInfo:
    """Validate a self-contained ONNX file. Leave external weights unloaded."""
    try:
        model = onnx.load(path, format="protobuf", load_external_data=False)
        onnx.checker.check_model(model)
    except (DecodeError, onnx.checker.ValidationError) as exc:
        raise ValueError(f"Tệp ONNX không hợp lệ: {path} ({exc})") from exc

    graph = model.graph
    return ModelInfo(
        ir_version=model.ir_version,
        nodes=len(graph.node),
        inputs=len(graph.input),
        outputs=len(graph.output),
    )
