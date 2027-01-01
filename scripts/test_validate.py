#!/usr/bin/env python3
"""Check that validate.py refuses unsafe examples. No CLI, vault or account is used."""

import shlex
import unittest

from validate import assert_allowed, documented_commands, explicit_profile, main


class ValidateTests(unittest.TestCase):
    def test_repository_passes(self):
        main()

    def test_allowed_commands(self):
        for command in (
            "c6s version", "c6s help item", "c6s attachment upload --help",
            "c6s profile list --json", "c6s doctor --json",
            "c6s --profile PROFILE item list --remote --vault VAULT --json",
            "c6s --profile PROFILE otp get REQUEST_ID --json",
        ):
            with self.subTest(command=command):
                assert_allowed(shlex.split(command))

    def test_refused_commands(self):
        for command in (
            "c6s item list --remote --json",
            "c6s --profile OTHER item list --remote --json",
            "c6s request create -- echo --help",
            "c6s request create -- echo --profile PROFILE",
            "c6s profile default set work",
            "c6s --profile PROFILE item reveal ITEM_ID",
            "c6s --profile PROFILE device approve DEVICE_ID",
            "c6s --profile PROFILE otp policy ITEM_ID",
            "c6s --profile PROFILE otp get ITEM_ID --field FIELD_ID --json",
            "c6s --profile", "c6s --profile= item list",
            "c6s --profile PROFILE item list --profile=PROFILE",
        ):
            with self.subTest(command=command), self.assertRaises(AssertionError):
                assert_allowed(shlex.split(command))

    def test_selector_stops_at_the_child_command(self):
        arguments = shlex.split("c6s --profile work request create -- /bin/echo --profile other")
        self.assertEqual(explicit_profile(arguments), "work")

    def test_commands_are_found_in_blocks_and_prose(self):
        text = "Run `c6s version`.\n\n  ```sh\n   c6s --profile PROFILE whoami\n  ```\n"
        self.assertEqual(len(documented_commands(text)), 2)


if __name__ == "__main__":
    unittest.main()
