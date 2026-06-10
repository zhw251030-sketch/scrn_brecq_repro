import re
import subprocess
from pathlib import Path
import unittest


REPO_ROOT = Path(__file__).resolve().parents[2]
INDEX_PATH = REPO_ROOT / "docs" / "FILE_ROLE_INDEX.md"


class RepositoryFileRoleIndexTest(unittest.TestCase):
    def test_index_covers_every_tracked_file(self) -> None:
        result = subprocess.run(
            ["git", "ls-files"],
            cwd=REPO_ROOT,
            check=True,
            text=True,
            capture_output=True,
        )
        tracked = set(result.stdout.splitlines())
        indexed = set(re.findall(r"`([^`]+)`", INDEX_PATH.read_text(encoding="utf-8")))

        missing = sorted(path for path in tracked if path not in indexed)
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
