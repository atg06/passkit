import unittest

from passkit.core import check, entropy_bits, generate


class T(unittest.TestCase):
    def test_common_is_weak(self):
        r = check("password")
        self.assertEqual(r["rating"], "weak")
        self.assertIn("is a very common password", r["issues"])

    def test_common_with_small_change_is_weak(self):
        # 12+ chars and all four classes, so entropy alone rated these "strong"
        for pw in ("Password123!", "P@ssw0rd2024", "Welcome2024!!", "!Iloveyou#99"):
            r = check(pw)
            self.assertEqual(r["rating"], "weak", pw)
            self.assertIn("is a common password with a few characters added or swapped", r["issues"], pw)

    def test_passphrase_with_common_word_not_flagged(self):
        r = check("purple-Dragon-Lamp-river-58")
        self.assertEqual(r["issues"], [])
        self.assertEqual(r["rating"], "strong")

    def test_sequence(self):
        self.assertIn("contains a keyboard/alphabet/number sequence", check("Xk9!abcdQm2#")["issues"])

    def test_strong(self):
        self.assertEqual(check("t7#Vq9!mZp2$Lw8@Rn4")["rating"], "strong")

    def test_empty(self):
        self.assertEqual(entropy_bits(""), 0.0)
        self.assertEqual(check("")["rating"], "weak")

    def test_generate(self):
        for _ in range(50):
            pw = generate(16)
            self.assertEqual(len(pw), 16)
            self.assertTrue(any(c.isdigit() for c in pw) and any(c.isupper() for c in pw))
        self.assertTrue(generate(12, symbols=False).isalnum())
        with self.assertRaises(ValueError):
            generate(4)

    def test_generated_not_weak(self):
        self.assertNotEqual(check(generate(20))["rating"], "weak")


if __name__ == "__main__":
    unittest.main()
