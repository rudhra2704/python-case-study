# finder_main.py
from analyzer import TextAnalyzer

def main():
    # Input text to analyze
    text = input("Enter a sentence to check for palindromes: ")

    
    analyzer = TextAnalyzer(text)
    
    # Run analysis (decorator will print start/end)
    total_w, total_p, percent = analyzer.run_analysis()
    
    # Print Text Summary
    print("\nPALINDROME WORD FINDER")
    print("TEXT SUMMARY:")
    print(f"Total Words: {total_w}")
    print(f"Total Palindromes: {total_p}")
    print(f"Percentage: {percent:.1f}%")

    # Print List
    print("\nPALINDROMES FOUND:")
    for i, p in enumerate(analyzer.palindromes, 1):
        print(f"{i}. {p['word']} - Length: {p['length']}")

    # Generate files and charts
    freq_counts = analyzer.generate_reports()
    
    # Print Top Palindromes
    print("\nSTATISTICS:")
    print("Chart saved as 'stats_chart.png'")
    if freq_counts is not None:
        print("Top Palindromes:")
        print(freq_counts.head(3))

if __name__ == "__main__":
    main()
