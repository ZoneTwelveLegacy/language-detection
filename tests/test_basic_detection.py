import unittest
from langdetect import detect

class TestLanguageDetection(unittest.TestCase):

    def test_traditional_chinese_and_english(self):
        """Test a string with mostly traditional characters."""
        text = "這是一個 sentence"
        expected = {'zh-Hant': 4, 'en': 8}
        self.assertEqual(detect(text), expected)

    def test_mixed_chinese_dominant_hant(self):
        """Test mixed Chinese where Hant is dominant."""
        text = "龙的傳說"  # 龙(Hans), 的(Common), 傳(Hant), 說(Hant)
        expected = {'zh-Hans': 1, 'zh-Hant': 3}
        self.assertEqual(detect(text), expected)

    def test_mixed_chinese_dominant_hant_2(self):
        """Test another mixed case where Hant is dominant."""
        text = "体愛馬 fish" # 体(Hans), 愛(Hant), 馬(Hant)
        expected = {'zh-Hans': 1, 'zh-Hant': 2, 'en': 4}
        self.assertEqual(detect(text), expected)

    def test_simplified_chinese(self):
        """Test a string with only simplified characters."""
        text = "一个汉字项目"
        expected = {'zh-Hans': 5}
        self.assertEqual(detect(text), expected)

    def test_multilingual_basic(self):
        """Test a mix of English, Arabic, and numbers."""
        text = "Hello 123 مرحبا"
        expected = {'en': 5, 'num': 3, 'ar': 5}
        self.assertEqual(detect(text), expected)

    def test_japanese_and_english(self):
        """Test a mix of Japanese (Hiragana/Katakana) and English."""
        text = "コンニチハ world こんにちは"
        expected = {'ja': 10, 'en': 5}
        self.assertEqual(detect(text), expected)

    def test_hebrew_and_english(self):
        """Test a mix of Hebrew, English, and numbers."""
        text = "שלום123 hello"
        expected = {'he': 4, 'num': 3, 'en': 5}
        self.assertEqual(detect(text), expected)

    def test_empty_string(self):
        """Test an empty string input."""
        self.assertEqual(detect(""), {})

    def test_no_detectable_scripts(self):
        """Test a string with only spaces and punctuation."""
        text = "  ,.-!@#$ "
        expected = {'symbol': 8}
        self.assertEqual(detect(text), expected)

    def test_input_type_error(self):
        """Test non-string input raises TypeError."""
        with self.assertRaises(TypeError):
            detect(12345)

if __name__ == '__main__':
    unittest.main()
ßß