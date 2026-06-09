import importlib.util
from pathlib import Path
import unittest


SCRIPT_PATH = (
    Path(__file__).resolve().parents[1]
    / "paper_artifacts"
    / "experiments"
    / "ch4_common_exp03_shots0001_full_shot_recovery"
    / "scripts"
    / "make_full_shot_recovery.py"
)


def load_script_module():
    spec = importlib.util.spec_from_file_location("make_full_shot_recovery", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class FullShotRecoveryScriptTest(unittest.TestCase):
    def test_cpu_and_auto_do_not_forward_cuda_device_index(self) -> None:
        module = load_script_module()

        self.assertIsNone(module.cuda_device_index_for_eval("cpu", 1))
        self.assertIsNone(module.cuda_device_index_for_eval("auto", 1))

    def test_cuda_keeps_requested_device_index(self) -> None:
        module = load_script_module()

        self.assertEqual(module.cuda_device_index_for_eval("cuda", 1), 1)


if __name__ == "__main__":
    unittest.main()
