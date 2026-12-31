"""Package-foundation tests for UniStatLab."""

from importlib.metadata import version
from pathlib import Path
import tomllib
import unittest

import unistatlab


ROOT_DIR = Path(__file__).resolve().parents[1]
PACKAGE_SOURCE_DIR = ROOT_DIR / "src" / "unistatlab"

EXPECTED_VERSION = "0.1.0.dev0"
EXPECTED_REPOSITORY_URL = "https://github.com/soufyanemouissi/UniStatLab"


class TestPackageFoundation(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Load project metadata once for the test suite."""
        pyproject_path = ROOT_DIR / "pyproject.toml"

        with pyproject_path.open("rb") as stream:
            cls.project_metadata = tomllib.load(stream)["project"]

    def test_package_imports_from_source_tree(self):
        """Verify that the package imports from the expected source directory."""
        expected_init = (
            PACKAGE_SOURCE_DIR / "__init__.py"
        ).resolve()

        actual_init = Path(unistatlab.__file__).resolve()

        self.assertEqual(actual_init, expected_init)

        self.assertEqual(
            unistatlab.__doc__,
            "Core Python package for UniStatLab."
        )

    def test_installed_distribution_version(self):
        """Verify the installed distribution version."""
        self.assertEqual(
            version("unistatlab"),
            EXPECTED_VERSION
        )

        self.assertEqual(
            self.project_metadata["version"],
            EXPECTED_VERSION
        )

    def test_core_project_metadata(self):
        """Verify essential package metadata."""
        metadata = self.project_metadata

        self.assertEqual(metadata["name"], "unistatlab")

        self.assertEqual(
            metadata["requires-python"],
            ">=3.11"
        )

        self.assertEqual(
            metadata["license"],
            "Apache-2.0"
        )

        self.assertIn(
            "LICENSE",
            metadata["license-files"]
        )

        self.assertEqual(
            metadata["readme"],
            "README.md"
        )

        author_names = [
            author["name"]
            for author in metadata["authors"]
        ]

        self.assertIn(
            "Soufyane Mouissi",
            author_names
        )

    def test_project_urls(self):
        """Verify public project URLs."""
        urls = self.project_metadata["urls"]

        self.assertEqual(
            urls["Homepage"],
            EXPECTED_REPOSITORY_URL
        )

        self.assertEqual(
            urls["Repository"],
            EXPECTED_REPOSITORY_URL
        )

        self.assertEqual(
            urls["Issues"],
            f"{EXPECTED_REPOSITORY_URL}/issues"
        )

    def test_required_project_files_exist(self):
        """Verify that essential project files exist."""
        required_files = (
            "README.md",
            "LICENSE",
            "CITATION.cff",
        )

        for filename in required_files:
            with self.subTest(filename=filename):
                self.assertTrue(
                    (ROOT_DIR / filename).is_file(),
                    msg=f"Required file is missing: {filename}"
                )

    def test_apache_license_file(self):
        """Verify the Apache License 2.0 identification."""
        license_text = (
            ROOT_DIR / "LICENSE"
        ).read_text(encoding="utf-8")

        self.assertIn(
            "Apache License",
            license_text
        )

        self.assertIn(
            "Version 2.0",
            license_text
        )


if __name__ == "__main__":
    unittest.main()
