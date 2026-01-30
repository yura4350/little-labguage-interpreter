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
        self.assertEqual(
            darwin.read_source(f"testing/{marcher}")[1], (darwin.Token.MOVE, 10)
        )
        self.assertEqual(
            darwin.read_source(f"testing/{marcher}")[2], (darwin.Token.GO, 1)
        )
        self.assertEqual(len(darwin.read_source(f"testing/{marcher}")), 2)
        self.assertEqual(len(darwin.read_source(f"testing/{complete}")), 10)
        self.assertEqual(
            darwin.read_source(f"testing/{complete}")[4], (darwin.Token.INFECT, 0)
        )


class TestCreatureMethods(unittest.TestCase):
    creature1 = darwin.Creature("marcher", 2, darwin.Cartesian(400, 400))
    creature2 = darwin.Creature("complete", 10, darwin.Cartesian(398, 398))

    def test_move(self):
        self.creature1.move(darwin.Cartesian(10, 15))
        self.assertEqual(self.creature1.get_x(), 410)
        self.assertEqual(self.creature1.get_y(), 415)
        self.creature1.move(darwin.Cartesian(-10, -15))
        self.assertEqual(self.creature1.get_x(), 400)
        self.assertEqual(self.creature1.get_y(), 400)

    def test_rotate(self):
        self.creature1.rotate(15)
        self.assertEqual(self.creature1.get_theta(), 15)
        self.creature1.rotate(-15)
        self.assertEqual(self.creature1.get_theta(), 0)

    def test_dist_squared(self):
        self.assertEqual(self.creature1.dist_squared(self.creature2), 8)
        self.assertEqual(
            self.creature2.dist_squared(self.creature1),
            self.creature1.dist_squared(self.creature2),
        )

    def test_max_range(self):
        max_range = self.creature1.max_range()
        self.assertEqual(max_range.x, 404)
        self.assertEqual(max_range.y, 400)
        self.creature1.rotate(90)
        max_range = self.creature1.max_range()
        self.assertEqual(max_range.x, 400)
        self.assertEqual(max_range.y, 396)
        self.creature1.rotate(-90)

    def test_infect(self):
        self.creature1.infect(self.creature2)
        self.assertEqual(self.creature2.get_species(), "marcher")
        self.creature2.set_species("complete")

    def test_is_same(self):
        self.assertFalse(self.creature1.is_same(self.creature2))
        self.creature1.set_species("complete")
        self.assertTrue(self.creature1.is_same(self.creature2))
        self.creature1.set_species("marcher")

    def test_sees(self):
        self.creature2.rotate(-45)
        self.assertTrue(
            self.creature2.sees(self.creature1),
            f"{self.creature2.max_range()}, {self.creature1.get_coords()}",
        )
        self.assertFalse(self.creature1.sees(self.creature2))
        self.creature2.rotate(45)

    def test_sees_wall(self):
        self.assertFalse(
            self.creature1.sees_wall(darwin.WORLD_WIDTH, darwin.WORLD_HEIGHT)
        )
        self.creature2.move(darwin.Cartesian(400, 0))
        self.assertTrue(
            self.creature2.sees_wall(darwin.WORLD_WIDTH, darwin.WORLD_HEIGHT)
        )
        self.creature1.rotate(135)
        self.creature1.move(darwin.Cartesian(-400, -400))
        self.assertTrue(
            self.creature1.sees_wall(darwin.WORLD_WIDTH, darwin.WORLD_HEIGHT)
        )
        self.creature1.move(darwin.Cartesian(799, 799))
        self.assertFalse(
            self.creature1.sees_wall(darwin.WORLD_WIDTH, darwin.WORLD_HEIGHT)
        )


if __name__ == "__main__":
    unittest.main()
