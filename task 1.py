def analyze_text(text):
    words = text.split()

    word_count = {}

    for word in words:
        word = word.lower().strip('.,!?;:')
        word_count[word] = word_count.get(word, 0) + 1

    print("Словник частот слів:")
    for word, count in word_count.items():
        print(f"{word}: {count}")

    frequent_words = [word for word, count in word_count.items() if count > 3]

    print("\nСлова, що зустрічаються більше 3 разів:")
    print(frequent_words)

    return word_count, frequent_words


text_input = "Python — це чудова мова програмування. Python дуже популярний. Python використовується у веб, штучному інтелекті, науці про дані. Python, Python, Python!"
analyze_text(text_input)