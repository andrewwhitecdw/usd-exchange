# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

import os
import re
import subprocess
import tempfile
import unittest


class TestGettingStartedCopyCommand(unittest.TestCase):
    def test_documented_linux_copy_preserves_symlinks_and_layout(self):
        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        path = os.path.join(repo_root, ".agents", "skills", "getting-started", "SKILL.md")
        with open(path) as f:
            content = f.read()
        match = re.search(r"Linux: `(.+?)`", content)
        self.assertIsNotNone(match)
        command = match.group(1)

        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "_install")
            sub = os.path.join(src, "target-deps", "foo")
            os.makedirs(sub)
            with open(os.path.join(sub, "lib.so"), "w") as f:
                f.write("data")
            link = os.path.join(src, "target-deps", "liblink.so")
            os.symlink(os.path.join("foo", "lib.so"), link)

            project_root = os.path.join(tmp, "project")
            dst = os.path.join(project_root, "usdex")
            cmd = command.replace("$project_root", project_root).replace("_install", src)
            subprocess.run(cmd, shell=True, check=True)

            self.assertFalse(
                os.path.exists(os.path.join(dst, "_install")),
                "Copy command placed the _install wrapper directory inside usdex/",
            )
            copied_link = os.path.join(dst, "target-deps", "liblink.so")
            self.assertTrue(
                os.path.islink(copied_link),
                f"Documented copy command did not preserve symlinks: {command}",
            )


if __name__ == "__main__":
    unittest.main()
