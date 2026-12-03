import unittest
from datetime import datetime

from demo import ReviewNotebook


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.book = ReviewNotebook()
        self.start = datetime.fromisoformat("2030-05-10T10:00:00+09:00")
        self.first = self.book.propose("a", "전시 모형 반납", self.start)

    def test_proposal_needs_confirmation(self):
        self.assertEqual(self.book.agenda, {})
        self.book.confirm("a", self.first.revision)
        self.assertEqual(self.book.agenda["a"], self.first)

    def test_old_confirmation_cannot_restore_old_time(self):
        self.book.confirm("a", self.first.revision)
        second = self.book.propose("a", self.first.title, self.start.replace(hour=14))
        with self.assertRaises(ValueError):
            self.book.confirm("a", self.first.revision)
        self.assertEqual(self.book.agenda, {})
        self.book.confirm("a", second.revision)
        self.assertEqual(self.book.agenda["a"].when.hour, 14)

    def test_repeat_confirmation_keeps_one_entry(self):
        self.book.confirm("a", self.first.revision)
        self.book.confirm("a", self.first.revision)
        self.assertEqual(list(self.book.agenda.values()), [self.first])

    def test_edit_only_affects_that_exhibit(self):
        other = self.book.propose("b", "포스터 회수", self.start)
        self.book.confirm("b", other.revision)
        self.book.propose("a", self.first.title, self.start.replace(hour=14))
        self.assertEqual(self.book.agenda, {"b": other})


if __name__ == "__main__":
    unittest.main()
