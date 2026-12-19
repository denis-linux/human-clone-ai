import tempfile
import unittest
from storage import Store


def pair(q, a):
    return dict(question=q, answer=a, pages=[1])


class StorageTest(unittest.TestCase):
    def test_accumulation(self):
        with tempfile.TemporaryDirectory() as d:
            s = Store(d)
            self.assertEqual(s.append('a'*64, 'A.pdf', [pair('Q1', 'A1')]), 1)
            self.assertEqual(s.append('b'*64, 'B.pdf', [pair('Q2', 'A2')]), 1)
            self.assertEqual(s.append('a'*64, 'A.pdf', [pair('Q1', 'A1')]), 0)
            self.assertEqual([r['answer'] for r in s.records()], ['A1', 'A2'])
            s.export.unlink()
            text = Store(d).snapshot()
            self.assertLess(text.index('Ответ: A1'), text.index('Ответ: A2'))
            self.assertEqual(s.export.read_text(encoding='utf-8'), text)

    def test_invalid_batch(self):
        with tempfile.TemporaryDirectory() as d:
            s = Store(d)
            s.append('a'*64, 'A.pdf', [pair('Q1', 'A1')])
            with self.assertRaises(ValueError):
                s.append('b'*64, 'B.pdf', [pair('Q2', 'A2'), pair('', 'bad')])
            self.assertEqual(len(s.records()), 1)


if __name__ == '__main__':
    unittest.main()
