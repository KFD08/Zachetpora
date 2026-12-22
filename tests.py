import os
import sys
import unittest

# Добавляем папку с этим файлом в путь поиска модулей, чтобы найти zachet.py
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from zachet import CaesarCipher


# ТЕСТЫ
class TestCaesar(unittest.TestCase):

    def test_encrypt(self):
        c = CaesarCipher(3)
        self.assertEqual(c.encrypt("Hello, world!"), "Khoor, zruog!")

    def test_decrypt(self):
        c = CaesarCipher(3)
        self.assertEqual(c.decrypt("Khoor, zruog!"), "Hello, world!")

    def test_negative_shift(self):
        c = CaesarCipher(-3)
        self.assertEqual(c.encrypt("Hello, world!"), "Ebiil, tloia!")

    def test_only_letters(self):
        c = CaesarCipher(5)
        self.assertEqual(c.encrypt("123 !?"), "123 !?")


# ЗАПУСК ТЕСТОВ
if __name__ == '__main__':
    unittest.main()
