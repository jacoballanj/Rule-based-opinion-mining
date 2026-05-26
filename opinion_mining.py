import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.tag import pos_tag

nltk.download("punkt")
nltk.download("averaged_perceptron_tagger")

positive_words = [
    "good", "great", "nice", "delicious", "tasty", "friendly",
    "amazing", "excellent", "lovely", "pleasant", "creative",
    "enjoyable", "polite", "attentive", "beautiful", "fresh",
    "decent", "fair", "perfect", "perfekt", "popular", "high"
]

negative_words = [
    "bad", "slow", "expensive", "pricey", "pricy", "empty",
    "poor", "terrible", "dirty", "cold", "rude", "heavy", "soft"
]

negation_words = ["not", "no", "never"]

aspects = [
    "food", "burger", "burgers", "tomatoes", "cocktail", "menu",
    "service", "staff", "waiter", "waiters",
    "restaurant", "place", "atmosphere", "ambience", "ambiance",
    "price", "quality", "portion", "drinks", "music", "experience",
    "night", "evening", "dishes", "vegetables"
]


def get_polarity(words):
    words = [w.lower() for w in words]
    has_negation = any(w in negation_words for w in words)

    for word in words:
        if word in positive_words:
            return "-" if has_negation else "+"
        if word in negative_words:
            return "+" if has_negation else "-"

    return "unknown"


with open("reviews.txt", "r", encoding="utf-8") as file:
    text = file.read()

sentences = sent_tokenize(text)
results = []

for sentence in sentences:
    words = word_tokenize(sentence)
    tagged = pos_tag(words)

    # Rule 1: adjective + noun
    for i in range(len(tagged) - 1):
        word1, tag1 = tagged[i]
        word2, tag2 = tagged[i + 1]

        if tag1 == "JJ" and tag2.startswith("NN"):
            if word2.lower() not in aspects:
                continue

            results.append({
                "sentence": sentence,
                "rule": "adjective noun",
                "opinion": word1 + " " + word2,
                "polarity": get_polarity([word1, word2])
            })

    # Rule 2: adverb + adjective + noun
    for i in range(len(tagged) - 2):
        word1, tag1 = tagged[i]
        word2, tag2 = tagged[i + 1]
        word3, tag3 = tagged[i + 2]

        if tag1 == "RB" and tag2 == "JJ" and tag3.startswith("NN"):
            if word3.lower() not in aspects:
                continue

            results.append({
                "sentence": sentence,
                "rule": "adverb adjective noun",
                "opinion": word1 + " " + word2 + " " + word3,
                "polarity": get_polarity([word1, word2, word3])
            })

    # Rule 3: noun + verb + adjective
    for i in range(len(tagged) - 2):
        word1, tag1 = tagged[i]
        word2, tag2 = tagged[i + 1]
        word3, tag3 = tagged[i + 2]

        if tag1.startswith("NN") and tag2.startswith("VB") and tag3 == "JJ":
            if word1.lower() not in aspects:
                continue

            results.append({
                "sentence": sentence,
                "rule": "noun verb adjective",
                "opinion": word1 + " " + word2 + " " + word3,
                "polarity": get_polarity([word1, word3])
            })

    # Rule 4: noun + verb + adverb + adjective
    for i in range(len(tagged) - 3):
        word1, tag1 = tagged[i]
        word2, tag2 = tagged[i + 1]
        word3, tag3 = tagged[i + 2]
        word4, tag4 = tagged[i + 3]

        if tag1.startswith("NN") and tag2.startswith("VB") and tag3 == "RB" and tag4 == "JJ":
            if word1.lower() not in aspects:
                continue

            results.append({
                "sentence": sentence,
                "rule": "noun verb adverb adjective",
                "opinion": word1 + " " + word2 + " " + word3 + " " + word4,
                "polarity": get_polarity([word1, word3, word4])
            })

    # Rule 5: negation + adjective
    for i in range(len(tagged) - 1):
        word1, tag1 = tagged[i]
        word2, tag2 = tagged[i + 1]

        if word1.lower() in negation_words and tag2 == "JJ":
            results.append({
                "sentence": sentence,
                "rule": "negation adjective",
                "opinion": word1 + " " + word2,
                "polarity": get_polarity([word1, word2])
            })


print("\nEXTRACTED OPINIONS\n")

for result in results:
    print("Sentence:", result["sentence"])
    print("Rule:", result["rule"])
    print("Opinion:", result["opinion"])
    print("Polarity:", result["polarity"])
    print("-" * 60)

print("\nTOTAL OPINIONS FOUND:", len(results))

with open("results.txt", "w", encoding="utf-8") as file:
    file.write("EXTRACTED OPINIONS\n\n")

    for result in results:
        file.write("Sentence: " + result["sentence"] + "\n")
        file.write("Rule: " + result["rule"] + "\n")
        file.write("Opinion: " + result["opinion"] + "\n")
        file.write("Polarity: " + result["polarity"] + "\n")
        file.write("-" * 60 + "\n")

    file.write("\nTOTAL OPINIONS FOUND: " + str(len(results)))