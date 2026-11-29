import csv
import tempfile
import unittest
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import extract_source_parts as extractor


def record(archive, path, body):
    return (
        "\n" + "=" * 90 + "\n"
        + f"FILE: {archive} :: {path}\n"
        + "=" * 90 + "\n"
        + body
    )


class SourcePartExtractorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.index = self.root / "FILE_INDEX.csv"
        self.source = self.root / "SOURCE_PART_01.txt"
        self.output = self.root / "out"
        self.archive = "Pirate's_Breath_BP.zip"
        self.path = "Pirate's_Breath_BP/scripts/example.js"
        with self.index.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["archive", "internal_path", "extension", "size_bytes", "text_exported"])
            writer.writerow([self.archive, self.path, ".js", "12", "true"])

    def tearDown(self):
        self.temp.cleanup()

    def test_extracts_indexed_text_file(self):
        body = 'export const answer = 42;\n'
        self.source.write_text(record(self.archive, self.path, body), encoding="utf-8")
        report = extractor.extract(self.root, self.index, self.output)
        target = self.output / "behavior_packs" / "Pirate's_Breath_BP" / "scripts" / "example.js"
        self.assertEqual(target.read_text(encoding="utf-8"), body)
        self.assertEqual(report["extracted_files"], 1)
        self.assertFalse(report["binary_assets_included"])

    def test_rejects_duplicate_entries(self):
        one = record(self.archive, self.path, "first")
        two = record(self.archive, self.path, "second")
        self.source.write_text(one + two, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            extractor.extract(self.root, self.index, self.output)

    def test_rejects_unindexed_entries(self):
        other = "Pirate's_Breath_BP/scripts/not-in-index.js"
        self.source.write_text(record(self.archive, other, "code"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "not marked text_exported"):
            extractor.extract(self.root, self.index, self.output)

    def test_refuses_to_overwrite_existing_output_by_default(self):
        self.source.write_text(record(self.archive, self.path, "code"), encoding="utf-8")
        target = self.output / "behavior_packs" / "Pirate's_Breath_BP" / "scripts" / "example.js"
        target.parent.mkdir(parents=True)
        target.write_text("existing", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            extractor.extract(self.root, self.index, self.output)


if __name__ == "__main__":
    unittest.main()
