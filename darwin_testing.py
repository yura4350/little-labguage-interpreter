import darwin
import unittest

class TestHelperFunctions(unittest.TestCase):
	def test_is_comment(self):
		self.assertTrue(darwin.is_comment("#.     "))
		self.assertFalse(darwin.is_comment("///"))
		self.assertFalse(darwin.is_comment(" # thehishisfihd"))

	def test_match(self):
		self.assertEqual(darwin.match("go"), darwin.Token.GO)
		self.assertEqual(darwin.match("gO"), darwin.Token.GO)
		self.assertEqual(darwin.match("THIS IS A TOKEN LOL"), darwin.Token.ERROR)
		self.assertEqual(darwin.match("LEFT TOKEN"), darwin.Token.ERROR)
		self.assertEqual(darwin.match("LEFT"), darwin.Token.LEFT)
		
	def test_string_to_num(self):
		self.assertIsInstance(darwin.string_to_num("4"), int)
		self.assertIsInstance(darwin.string_to_num("4.0"), float)
		self.assertEqual(darwin.string_to_num("4.0"), 4.0)
		self.assertNotEqual(darwin.string_to_num("1.0"), 0.999)

	def test_read_source(self):
		marcher = "marcher.darwin"
		complete = "complete.darwin"
		self.assertEqual(darwin.read_source(f"testing/{marcher}")[1], (darwin.Token.MOVE, 10))
		self.assertEqual(darwin.read_source(f"testing/{marcher}")[2], (darwin.Token.GO, 1))
		self.assertEqual(len(darwin.read_source(f"testing/{marcher}")), 2)
		self.assertEqual(len(darwin.read_source(f"testing/{complete}")), 10)
		self.assertEqual(darwin.read_source(f"testing/{complete}")[4], (darwin.Token.INFECT, 0))


if __name__ == "__main__":
	unittest.main()