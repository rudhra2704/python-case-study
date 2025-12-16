# checker_class.py
class PalindromeChecker:
    def __init__(self):
        # Uses a lambda to check for valid characters
        self.is_valid = lambda w: w.isalnum()

    def clean_word(self, word):
        # Cleans word: lowercase and keeps only letters/numbers
        return "".join(ch.lower() for ch in word if self.is_valid(ch))

    def is_palindrome(self, word):
        cleaned = self.clean_word(word)
        # Check if it is valid and reads same forwards/backwards
        return cleaned != "" and cleaned == cleaned[::-1]




