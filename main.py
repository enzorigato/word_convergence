from num2words import *
import random
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
import numpy as np

max = 50
overflow = 20
n_walks = 20

language = 'eng'

colors = plt.cm.viridis(np.linspace(0, 1, n_walks))

plt.figure(figsize=(10, 6))

for i in range(n_walks):

    card = random.randint(0, max)
    walk = []

    while len(walk) < overflow:

        walk.append(card)
        str = num2words(card, lang=language)
        card = len(str) # check last cardinality

    
    # viz sequence
    plt.plot(walk, color=colors[i], alpha=0.3, linewidth=1)

plt.title(f'simulazione di convergenza con {n_walks} cammini')
plt.axhline(y=4, color = 'r', linestyle = '--')
plt.show()