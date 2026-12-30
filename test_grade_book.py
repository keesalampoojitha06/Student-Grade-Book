
import unittest
from grade_book import Student, Course

class TestStudent(unittest.TestCase):

    def test_student_name(self):
        s = Student("Poojitha")
        self.assertEqual(s.name, "Poojitha")

    def test_add_marks(self):
        s = Student("Poojitha")
        s.add_marks("Python", 90)
        self.assertEqual(s.marks["Python"], 90)

    def test_average(self):
        s = Student("Poojitha")
        s.add_marks("Python", 80)
        s.add_marks("Java", 100)
        self.assertEqual(s.average(), 90)

    def test_grade(self):
        s = Student("Poojitha")
        s.add_marks("Python", 95)
        self.assertEqual(s.grade(), "A")

    def test_invalid_marks(self):
        s = Student("Poojitha")
        with self.assertRaises(ValueError):
            s.add_marks("Python", 120)


if __name__ == "__main__":
    unittest.main()
