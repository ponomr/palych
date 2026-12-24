"""Generated host packages follow the standalone skill and stay in sync with it."""

import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
spec = importlib.util.spec_from_file_location('packages', ROOT / 'scripts/build_packages.py')
packages = importlib.util.module_from_spec(spec)
spec.loader.exec_module(packages)


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.files = packages.render(ROOT)

    def content(self, path):
        return self.files[path].decode('utf-8')

    def test_always_on_hosts_get_the_same_core(self):
        core = packages.load('rules').payload(ROOT)
        rule = self.content('packages/cursor/rules/palych.mdc')
        self.assertTrue(rule.startswith('---\ndescription: '))
        self.assertIn('\nalwaysApply: true\n---\n\n', rule)
        self.assertTrue(rule.endswith(core))

    def test_catalogs_point_at_generated_packages(self):
        claude = json.loads(self.content('.claude-plugin/marketplace.json'))
        codex = json.loads(self.content('.agents/plugins/marketplace.json'))
        cursor = json.loads(self.content('.cursor-plugin/marketplace.json'))
        sources = [
            claude['plugins'][0]['source'],
            codex['plugins'][0]['source']['path'],
            cursor['plugins'][0]['source'],
        ]
        for source in sources:
            relative = source.removeprefix('./')
            self.assertNotIn('..', relative)
            self.assertTrue(
                any(path == relative or path.startswith(relative + '/') for path in self.files),
                source,
            )

    def test_claude_catalog_lists_the_band_mod(self):
        claude = json.loads(self.content('.claude-plugin/marketplace.json'))
        mod = next(p for p in claude['plugins'] if p['name'] == 'palych-toggle')
        manifest = json.loads(
            (ROOT / mod['source'] / '.claude-plugin/plugin.json').read_text(encoding='utf-8')
        )
        self.assertEqual(
            (mod['version'], mod['description']), (manifest['version'], manifest['description'])
        )

    def test_skill_folder_is_self_contained(self):
        skill = (ROOT / 'skills/palych/SKILL.md').read_text(encoding='utf-8')
        self.assertNotIn('](adapters/', skill)
        self.assertNotIn('](../', skill)
        self.assertIn('skills/palych/LICENSE', self.files)
        self.assertFalse(any(path.startswith('packages/hermes/') for path in self.files))

    def test_drift_reports_changed_extra_and_missing_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name in ('skills', 'LICENSE', 'adapters', 'assets', 'scripts', 'mods'):
                source = ROOT / name
                (shutil.copytree if source.is_dir() else shutil.copy2)(source, root / name)
            module_spec = importlib.util.spec_from_file_location(
                'copy', root / 'scripts/build_packages.py'
            )
            copy = importlib.util.module_from_spec(module_spec)
            module_spec.loader.exec_module(copy)
            copy.write(root)
            self.assertEqual(copy.drift(root), [])
            (root / 'packages/cursor/rules/palych.mdc').write_text('edited\n', encoding='utf-8')
            (root / 'packages/extra.txt').write_text('stale\n', encoding='utf-8')
            (root / '.cursor-plugin/marketplace.json').unlink()
            problems = '\n'.join(copy.drift(root))
            self.assertIn('packages/cursor/rules/palych.mdc: differs', problems)
            self.assertIn('packages/extra.txt: not produced', problems)
            self.assertIn('.cursor-plugin/marketplace.json: missing', problems)

    def test_the_check_commands_fail_on_an_edited_generated_file(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            listed = ['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard']
            for name in subprocess.check_output(listed, cwd=ROOT, text=True).split('\0'):
                if name:
                    (root / name).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(ROOT / name, root / name)
            subprocess.run(['git', 'init', '-q'], cwd=root, check=True)
            commands = (['scripts/check_package.py'], ['scripts/build_packages.py', '--check'])

            def codes():
                return [
                    subprocess.run([sys.executable, *c], cwd=root, capture_output=True).returncode
                    for c in commands
                ]

            self.assertEqual(codes(), [0, 0])
            (root / 'packages/cursor/rules/palych.mdc').write_text('edited\n', encoding='utf-8')
            self.assertEqual(codes(), [1, 1])

    def test_both_plugins_keep_the_canonical_skill_location(self):
        builder = packages.load('build_plugin')
        for host in ('codex', 'claude-code'):
            path = f'packages/{host}/{builder.SKILL.as_posix()}/SKILL.md'
            self.assertIn('(../../README.md)', self.content(path))

    def test_copy_only_markdown_references_with_their_original_bytes(self):
        references = ROOT / 'skills/palych/references'
        expected = {p.name: p.read_bytes() for p in references.glob('*.md')}
        for host in ('codex', 'claude-code'):
            prefix = f'packages/{host}/skills/palych/references/'
            actual = {
                key.removeprefix(prefix): data
                for key, data in self.files.items()
                if key.startswith(prefix)
            }
            self.assertEqual(actual, expected)

    def test_bundled_hooks_target_their_own_host(self):
        for host in ('claude-code', 'codex'):
            hooks = json.loads(self.content(f'packages/{host}/hooks/hooks.json'))['hooks']
            for event in ('SessionStart', 'UserPromptSubmit'):
                command = hooks[event][0]['hooks'][0]['command']
                self.assertTrue(command.endswith(f'--host {host}'))

    def test_marketplace_metadata_tracks_the_plugin_manifest(self):
        plugin = json.loads(self.content('packages/codex/.codex-plugin/plugin.json'))
        expected = {key: plugin[key] for key in ('description', 'version')}
        for host in ('claude', 'cursor'):
            catalog = json.loads(self.content(f'.{host}-plugin/marketplace.json'))
            self.assertEqual(catalog['metadata'], expected)

    def test_status_log_keeps_early_and_recent_evidence_in_order(self):
        folder = ROOT / 'docs/history'
        log = (folder / 'STATUS-LOG.md').read_text(encoding='utf-8')
        for name in ('october-29', 'october-15', 'october-12'):
            path = f'STATUS-{name}.md'
            if f']({path})' in log:
                log += (folder / path).read_text(encoding='utf-8')
        headings = [
            '## Release 0.11.0:',
            '## Quality run on the current core',
            '## Prompt-cache share',
            '## No-reassurance candidate',
            '## 0.5.0 installation',
        ]
        offsets = [log.index(heading) for heading in headings]
        self.assertEqual(offsets, sorted(offsets))


if __name__ == '__main__':
    unittest.main()
