from collections import Counter
def analyze_text(text):
    lines = text.strip().split('\n')
    words = text.split()
    characters = len(text)
    word_freq = Counter(word.strip(".,!?;:\"'").lower() for word in words)

    print("\n--- Text Analysis Result ---")
    print(f"Total Lines      : {len(lines)}")
    print(f"Total Words      : {len(words)}")
    print(f"Total Characters : {characters}")
    print("\nWord Frequency:")
    for word, freq in word_freq.items():
        print(f"{word}: {freq}")
if __name__ == "__main__":
    print("Enter/paste your paragraph (press Enter twice to finish):")
    input_text = ""
    while True:
        line = input()
        if line == "":
            break
        input_text += line + "\n"

    analyze_text(input_text)
