from collections import Counter
import numpy as np
from matplotlib import pyplot as plt
import csv
import pandas as pd


plt.style.use("fivethirtyeight")

data = pd.read_csv('data.csv')
ids = data['Responder_id']
lang_responses = data['LanguagesWorkedWith']

language_counter = Counter()

for response in lang_responses:
    language_counter.update(response.split(';'))

# separating the the lists in two
languages = []
popularity = []

for item in language_counter.most_common(15):
    languages.append(item[0])
    popularity.append(item[1])

print(languages)
print(popularity)

languages.reverse()
popularity.reverse()
plt.barh(languages, popularity)

plt.title("Most Popular Lamguages")
# plt.xlabel("Programming languages")
plt.xlabel("Number of people who used it")
plt.tight_layout()
plt.show()
