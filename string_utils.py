class StringUtils:
    """Utility functions for string operations."""
    
    @staticmethod
    def reverse(text):
        """Reverse a string."""
        return text[::-1]
    
    @staticmethod
    def is_palindrome(text):
        """Check if a string is a palindrome."""
        text = text.replace(" ", "").lower()
        return text == text[::-1]
    
    @staticmethod
    def count_vowels(text):
        """Count vowels in a string."""
        vowels = "aeiouAEIOU"
        return sum(1 for char in text if char in vowels)
    
    @staticmethod
    def capitalize_words(text):
        """Capitalize each word in a string."""
        return " ".join(word.capitalize() for word in text.split())


if __name__ == "__main__":
    utils = StringUtils()
    test_string = "hello world"
    print(f"Original: {test_string}")
    print(f"Reversed: {utils.reverse(test_string)}")
    print(f"Is Palindrome: {utils.is_palindrome('racecar')}")
    print(f"Vowel Count: {utils.count_vowels(test_string)}")
    print(f"Capitalized: {utils.capitalize_words(test_string)}")
