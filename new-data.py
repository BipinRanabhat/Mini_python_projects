from collections import Counter
import numpy as np
from matplotlib import pyplot as plt
import csv




plt.style.use("fivethirtyeight")

with open('data.csv') as csv_file:
    csv_reader = csv.DictReader(csv_file)
    language_counter = Counter()
    for row in csv_reader:
        language_counter.update(row['LanguagesWorkedWith'].split(';'))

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
