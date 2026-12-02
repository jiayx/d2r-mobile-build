"""A program refresh must not bless incompatible shader/resource inputs."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
import zipfile
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/maintenance/refresh_programs.py'
spec = importlib.util.spec_from_file_location('refresh_programs', SCRIPT)
refresh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(refresh)


class ProgramRefreshGuardTests(unittest.TestCase):
    def check_change(self, name):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            target = root / name
            target.parent.mkdir(parents=True)
            target.write_text('changed asset')
            with patch.object(refresh.compatibility, 'generation_paths', return_value={name}), \
                    patch.object(refresh.compatibility, 'git', side_effect=[name + '\n', 'original asset']):
                refresh.verify_reusable(root, 'a' * 40)

    def test_program_generator_is_regenerated(self):
        self.check_change('dm/tools/patch_nso.py')

    def test_shader_changes_require_full_preparation(self):
        with self.assertRaisesRegex(ValueError, 'asset dependency changed'):
            self.check_change('dm/gfx/nvn/shader.cpp')

    def test_product_changes_require_full_preparation(self):
        with self.assertRaisesRegex(ValueError, 'asset dependency changed'):
            self.check_change('dm/PRODUCT')

    def test_same_game_product_revision_can_be_regenerated(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'dm').mkdir()
            (root / 'dm/PRODUCT').write_text('3.3.94012-r45\n')
            with patch.object(refresh.compatibility, 'generation_paths', return_value={'dm/PRODUCT'}), \
                    patch.object(refresh.compatibility, 'git', side_effect=['dm/PRODUCT\n', '3.3.94012-r44\n']):
                refresh.verify_reusable(root, 'a' * 40)
            with patch.object(refresh.compatibility, 'generation_paths', return_value={'dm/PRODUCT'}), \
                    patch.object(refresh.compatibility, 'git', side_effect=['dm/PRODUCT\n', '3.3.99999-r44\n']):
                with self.assertRaisesRegex(ValueError, 'asset dependency changed'):
                    refresh.verify_reusable(root, 'a' * 40)

    def test_unknown_change_to_reviewed_generator_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'asset dependency changed'):
            self.check_change('dm/gfx/tools/msl_retarget.sh')

    def test_reused_table_generator_changes_require_preparation(self):
        with self.assertRaisesRegex(ValueError, 'asset dependency changed'):
            self.check_change('dm/ios/tools/gen_vault_table.py')


class PreparedArchiveTests(unittest.TestCase):
    def test_mac_shader_members_are_accepted_without_relaxing_ios(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            archive = root / 'input.zip'
            with zipfile.ZipFile(archive, 'w') as output:
                for i in range(40):
                    output.writestr(f'msl/{i}.metallib', b'fixture')
            refresh.extract_package(archive, root / 'mac', 'macos')
            self.assertEqual(len(list((root / 'mac/msl').iterdir())), 40)
            with self.assertRaisesRegex(ValueError, 'too many files'):
                refresh.extract_package(archive, root / 'ios', 'ios')


class DeferredPublicationTests(unittest.TestCase):
    def test_joint_refresh_defers_both_exports(self):
        source = SCRIPT.read_text()
        self.assertIn('if not defer_final_validation:', source)
        self.assertIn('prepare_ios.export()', source)
        self.assertIn('macos.export_prepared()', source)
