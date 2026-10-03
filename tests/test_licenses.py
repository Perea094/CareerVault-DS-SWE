import unittest
from pathlib import Path

class TestThirdPartyLicenses(unittest.TestCase):
    def test_third_party_licenses_structure_and_sections(self):
        lic_file = Path("THIRD_PARTY_LICENSES.md")
        self.assertTrue(lic_file.exists(), "THIRD_PARTY_LICENSES.md must exist at root")
        content = lic_file.read_text(encoding="utf-8")

        # 1. Assert full Apache License 2.0 sections are present
        self.assertIn("Apache License", content)
        self.assertIn("1. Definitions.", content)
        self.assertIn("2. Grant of Copyright License.", content)
        self.assertIn("3. Grant of Patent License.", content)
        self.assertIn("4. Redistribution.", content)
        self.assertIn("5. Submission of Contributions.", content)
        self.assertIn("6. Trademarks.", content)
        self.assertIn("7. Disclaimer of Warranty.", content)
        self.assertIn("8. Limitation of Liability.", content)
        self.assertIn("9. Accepting Warranty or Additional Liability.", content)
        self.assertIn("APPENDIX: How to apply the Apache License to your work.", content)

        # 2. Assert MIT license entries and verified copyright lines
        self.assertIn("Copyright (c) 2026 Santiago Fernández de Valderrama", content)
        self.assertIn("Copyright (c) 2026 Mads Lorentzen", content)

        # 3. Assert verified commit SHAs are recorded
        self.assertIn("9c05e423", content)
        self.assertIn("4354acfb", content)
        self.assertIn("52f84e0f", content)

if __name__ == "__main__":
    unittest.main()
