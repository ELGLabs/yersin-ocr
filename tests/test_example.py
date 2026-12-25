import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import onnx
from onnx import TensorProto, helper

from yersin_ocr_lab import ModelInfo, inspect_model

EXAMPLE = Path(__file__).resolve().parents[1] / "example.py"


class ExampleTests(unittest.TestCase):
    def setUp(self):
        workdir = TemporaryDirectory()
        self.addCleanup(workdir.cleanup)
        self.directory = Path(workdir.name)
        self.path = self.directory / "model.onnx"

    def cli(self, *args):
        return subprocess.run(
            [sys.executable, str(EXAMPLE), *args],
            cwd=self.directory,
            capture_output=True,
            text=True,
        )

    def test_standalone_demo(self):
        result = self.cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("96.0", result.stdout)
        self.assertFalse(list(self.directory.iterdir()))

    def test_inspection(self):
        graph = helper.make_graph(
            [helper.make_node("Identity", ["x"], ["y"])],
            "identity",
            [helper.make_tensor_value_info("x", TensorProto.FLOAT, [1])],
            [helper.make_tensor_value_info("y", TensorProto.FLOAT, [1])],
        )
        model = helper.make_model(graph)
        onnx.save(model, self.path)
        self.assertEqual(inspect_model(self.path), ModelInfo(model.ir_version, 1, 1, 1))
        result = self.cli("--check", self.path.name)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("1 nút, 1 đầu vào, 1 đầu ra", result.stdout)

    def test_invalid_inputs(self):
        for content in (None, b"broken", b""):
            with self.subTest(content=content):
                if content is not None:
                    self.path.write_bytes(content)
                result = self.cli("--check", self.path.name)
                self.assertEqual(result.returncode, 1)
                self.assertIn(self.path.name, result.stderr)
                self.assertNotIn("Traceback", result.stderr)
                self.assertFalse(result.stdout)
