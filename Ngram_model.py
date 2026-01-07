import os
import re
import random
from collections import defaultdict, Counter

GRAM_SIZE = 5


def read_texts(directory_path):
    combined = ""
    for file in os.listdir(directory_path):
        if file.endswith(".txt"):
            path = os.path.join(directory_path, file)
            with open(path, "r", encoding="utf-8") as fh:
                content = fh.read()
                begin = content.find("* START")
                finish = content.find("* END")
                if begin != -1 and finish != -1:
                    content = content[begin:finish]
                combined += content
    return combined.lower()


def clean_and_split(raw_text):
    cleaned = re.sub(r"[^a-zA-Z\s]", "", raw_text)
    return cleaned.split()


def create_ngram_model(words, size):
    table = defaultdict(Counter)
    for idx in range(len(words) - size + 1):
        key = tuple(words[idx:idx + size - 1])
        value = words[idx + size - 1]
        table[key][value] += 1
    return table


def sample_text(ngram_model, start_phrase, max_words=50):
    output = start_phrase.split()
    for _ in range(max_words):
        key = tuple(output[-(GRAM_SIZE - 1):])
        if key not in ngram_model:
            break
        choices = list(ngram_model[key].elements())
        output.append(random.choice(choices))
    return " ".join(output)


# ---- main execution ----
text_data = read_texts("/content/corpus") # used books of the author Edgar Allan Poe
word_list = clean_and_split(text_data)
ngram_table = create_ngram_model(word_list, GRAM_SIZE)

prompts = [
    "Is it fair to",
    "I came to the",
    "A man will strive"
]

for prompt in prompts:
    print("\nInput:", prompt)
    print("Output:", sample_text(ngram_table, prompt.lower(), 10))
