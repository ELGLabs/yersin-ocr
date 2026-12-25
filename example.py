"""Demonstrate ONNX with synthetic pixels or check a local model file."""

import argparse
import sys
from pathlib import Path

import numpy as np
from onnx import TensorProto, helper
from onnx.reference import ReferenceEvaluator

from yersin_ocr_lab import inspect_model


def demo_brightness() -> float:
    """Run a tiny ONNX model that averages four synthetic grayscale pixels."""
    graph = helper.make_graph(
        [helper.make_node("ReduceMean", ["pixels"], ["mean"], keepdims=0)],
        "brightness",
        [helper.make_tensor_value_info("pixels", TensorProto.FLOAT, [2, 2])],
        [helper.make_tensor_value_info("mean", TensorProto.FLOAT, [])],
    )
    model = helper.make_model(graph, opset_imports=[helper.make_opsetid("", 18)])
    pixels = np.array([[0, 64], [128, 192]], dtype=np.float32)
    (mean,) = ReferenceEvaluator(model).run(None, {"pixels": pixels})
    return mean.item()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Chạy ví dụ độ sáng trên ảnh giả lập hoặc kiểm tra tệp ONNX."
    )
    parser.add_argument(
        "--check", type=Path, metavar="FILE", help="Chỉ kiểm tra cấu trúc tệp ONNX."
    )
    args = parser.parse_args()
    if args.check is None:
        print(f"Độ sáng trung bình của 4 điểm ảnh: {demo_brightness():.1f}")
        return 0

    try:
        info = inspect_model(args.check)
    except (OSError, ValueError) as exc:
        print(f"Không thể kiểm tra mô hình: {exc}", file=sys.stderr)
        return 1
    print(f"{args.check} — cấu trúc ONNX hợp lệ (IR {info.ir_version})")
    print(f"{info.nodes} nút, {info.inputs} đầu vào, {info.outputs} đầu ra")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
