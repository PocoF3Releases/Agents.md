"""Verify fork audit exit statuses without fetching remotes."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import unittest
from unittest.mock import patch

import check_fork_bases as forks


class ForkBaseTests(unittest.TestCase):
    def run_checker(self, *paths):
        with redirect_stdout(StringIO()) as output:
            status = forks.main(["--only", *paths])
        return status, output.getvalue()

    def test_unknown_path_fails_before_comparison(self):
        with patch.object(forks, "manifest_projects") as manifest, redirect_stderr(StringIO()):
            with self.assertRaises(SystemExit) as error:
                self.run_checker("device/xiaomi/typo")
            self.assertEqual(error.exception.code, 2)
            manifest.assert_not_called()

    def test_missing_manifest_route_is_incomplete(self):
        with patch.object(forks, "manifest_projects", return_value={}):
            status, output = self.run_checker("frameworks/base")
        self.assertEqual(status, 2)
        self.assertIn("1 incomplete", output)

    def test_primary_and_secondary_branch_outcomes(self):
        path = "device/xiaomi/alioth"
        for primary, expected in [
            ((0, 22, "base"), 0),
            ((7, 22, "base"), 1),
            ("fetch failed", 2),
            ("shared ancestry unavailable", 2),
        ]:
            with self.subTest(primary=primary), patch.object(
                forks, "check", return_value={"lineage-24.0": primary, "lineage-23.2": "fetch failed"}
            ):
                status, output = self.run_checker(path)
                self.assertEqual(status, expected)
                self.assertIn("lineage-23.2: fetch failed", output)

    def test_unavailable_primary_takes_precedence_over_known_behind(self):
        with patch.object(forks, "check", side_effect=[
            {"lineage-24.0": (7, 22, "base")}, {"lineage-20": "fetch failed"}
        ]):
            status, output = self.run_checker("device/xiaomi/alioth", "kernel/xiaomi/sm8250")
        self.assertEqual(status, 2)
        self.assertIn("1 behind, 1 incomplete", output)

    def test_subdirectory_is_not_a_component_checkout(self):
        with patch.object(forks, "git", return_value="/android") as git:
            result = forks.check("/android", "frameworks/base", "upstream", ["cnb"], "fork")
        self.assertEqual(result, {"cnb": "path is not an independent checkout"})
        git.assert_called_once()
