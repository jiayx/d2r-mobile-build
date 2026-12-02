"""The joint refresh must keep intermediate prepared inputs private."""
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/maintenance/refresh_apple.py'
spec = importlib.util.spec_from_file_location('refresh_apple', SCRIPT)
joint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(joint)


class JointRefreshTests(unittest.TestCase):
    def test_programs_then_shaders_with_private_stage(self):
        with patch.object(joint, 'refresh_programs') as programs, \
                patch.object(joint, 'refresh_shaders') as shaders:
            joint.refresh()
        programs.assert_called_once_with(defer_final_validation=True)
        shaders.assert_called_once_with(reuse_staged_programs=True)


if __name__ == '__main__':
    unittest.main()
