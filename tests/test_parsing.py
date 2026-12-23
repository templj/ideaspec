"""Tests for loading IDEAspec data files."""

import json
import tempfile
import unittest
from pathlib import Path

import ideaspec as idea


class LoadJsonToDfTests(unittest.TestCase):
    def setUp(self):
        temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(temporary_directory.cleanup)
        self.folder = Path(temporary_directory.name)

    def write(self, name, content, encoding="utf-8"):
        path = self.folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(content, ensure_ascii=False), encoding=encoding)

    def test_keeps_dots_in_filename(self):
        self.write("2026.12.20_wt.json", {"start_time": 1})
        self.write("2026.12.20_mut.json", {"start_time": 2})
        df = idea.load_JSON_to_df(self.folder)
        self.assertEqual(df["filename"].tolist(), ["2026.12.20_mut", "2026.12.20_wt"])

    def test_sample_name_is_text_before_first_dot(self):
        self.write("wt_1.light.rep2.json", {"start_time": 1})
        self.write("wt_2.json", {"start_time": 1})
        df = idea.load_JSON_to_df(self.folder)
        self.assertEqual(df["filename"].tolist(), ["wt_1.light.rep2", "wt_2"])
        self.assertEqual(df["sample_name"].tolist(), ["wt_1", "wt_2"])

    def test_reads_utf8_with_or_without_byte_order_mark(self):
        self.write("a.json", {"start_time": 1, "unit": "µmol"})
        self.write("b.json", {"start_time": 1, "unit": "µmol"}, encoding="utf-8-sig")
        df = idea.load_JSON_to_df(self.folder)
        self.assertEqual(df["unit"].tolist(), ["µmol", "µmol"])

    def test_filepath_separates_files_with_the_same_name(self):
        self.write("day1/leaf.json", {"start_time": 2})
        self.write("day2/leaf.json", {"start_time": 1})
        df = idea.load_JSON_to_df(str(self.folder))
        self.assertEqual(df["filename"].tolist(), ["leaf", "leaf"])
        self.assertEqual(df["filepath"].tolist(), ["day2/leaf.json", "day1/leaf.json"])

    def test_sorts_and_renumbers_rows(self):
        self.write("b.json", {"start_time": 1})
        self.write("a.json", [{"start_time": 3}, {"x": 0}, {"start_time": 2}])
        df = idea.load_JSON_to_df(self.folder)
        self.assertEqual(df.index.tolist(), [0, 1, 2, 3])
        self.assertEqual(df["filename"].tolist(), ["a", "a", "a", "b"])
        self.assertEqual(df["start_time"].fillna(-1).tolist(), [2, 3, -1, 1])

    def test_no_start_time_in_any_file(self):
        self.write("b.json", {"x": 1})
        self.write("a.json", {"x": 2})
        df = idea.load_JSON_to_df(self.folder)
        self.assertEqual(df["x"].tolist(), [2, 1])

    def test_uppercase_extension(self):
        self.write("a.JSON", {"start_time": 1})
        self.assertEqual(idea.load_JSON_to_df(self.folder)["filename"].tolist(), ["a"])

    def test_flattens_nested_objects(self):
        self.write("a.json", {"start_time": 1, "leaf": {"id": 7}})
        self.assertEqual(idea.load_JSON_to_df(self.folder)["leaf.id"].tolist(), [7])

    def test_no_json_files(self):
        with self.assertRaisesRegex(FileNotFoundError, "no JSON files found"):
            idea.load_JSON_to_df(self.folder)

    def test_missing_folder(self):
        with self.assertRaises(FileNotFoundError):
            idea.load_JSON_to_df(self.folder / "missing")

    def test_files_without_objects(self):
        self.write("a.json", [])
        with self.assertRaisesRegex(ValueError, "contain no objects"):
            idea.load_JSON_to_df(self.folder)

    def test_unsupported_content_names_the_file(self):
        for content in (5, [1, 2]):
            with self.subTest(content=content):
                self.write("bad.json", content)
                with self.assertRaisesRegex(ValueError, "bad.json"):
                    idea.load_JSON_to_df(self.folder)

    def test_invalid_json_names_the_file(self):
        (self.folder / "bad.json").write_text("{", encoding="utf-8")
        with self.assertRaises(json.JSONDecodeError) as caught:
            idea.load_JSON_to_df(self.folder)
        self.assertIn("bad.json", caught.exception.__notes__[0])


if __name__ == "__main__":
    unittest.main()
