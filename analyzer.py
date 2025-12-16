# analyzer.py
import pandas as pd
import matplotlib.pyplot as plt
from checker_class import PalindromeChecker

# Decorator to print start/end messages
def analysis_logger(func):
    def wrapper(*args, **kwargs):
        print("--- Analysis Started ---")
        result = func(*args, **kwargs)
        print("--- Analysis Ended ---")
        return result
    return wrapper

class StatisticsCalculator:
    # Separate class for calculating metrics
    def get_stats(self, words, palindromes):
        total_w = len(words)
        total_p = len(palindromes)
        if total_w == 0:
            percent = 0.0
        else:
            percent = (total_p / total_w) * 100
        return total_w, total_p, percent

class TextAnalyzer:
    def __init__(self, text):
        self.checker = PalindromeChecker()
        self.stats_calc = StatisticsCalculator()
        # Parse and clean all words from text
        self.words = [self.checker.clean_word(w) for w in text.split()]
        # Remove empty strings
        self.words = [w for w in self.words if w]
        self.palindromes = []

    @analysis_logger
    def run_analysis(self):
        # Find all palindromes
        self.palindromes = [{"word": w, "length": len(w)} for w in self.words if self.checker.is_palindrome(w)]
        # Use calculator to get stats
        return self.stats_calc.get_stats(self.words, self.palindromes)

    def generate_reports(self):
        if not self.palindromes:
            return None
        
        # Use Pandas for organization
        df = pd.DataFrame(self.palindromes)
        
        # Save CSV file
        df.to_csv("analysis_results.csv", index=False)
        
        # Save text list file
        with open("palindrome_list.txt", "w") as f:
            for p in self.palindromes:
                f.write(f"{p['word']}\n")

        # Create Matplotlib Chart
        count_data = df['length'].value_counts().sort_index()
        count_data.plot(kind='bar', title="Palindrome Lengths")
        plt.xlabel("Length")
        plt.ylabel("Count")
        plt.savefig("stats_chart.png")
        plt.close()

        # Return frequency counts
        return df['word'].value_counts()

