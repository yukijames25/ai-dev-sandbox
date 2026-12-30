import unittest


class TemporaryFailure(unittest.TestCase):
    def test_always_fails(self):
        self.fail("失敗時の動作確認用。確認後に削除する")
