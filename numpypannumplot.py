import pandas as pd
from matplotlib import pyplot as plt
import numpy as np

df=pd.read_csv("data.csv")
#print(df)

allpokemontype=df["Type1"].value_counts()
print(allpokemontype)

#plt.pie(allpokemontype.values,labels=allpokemontype.index,autopct="%1.1f%%",shadow=True, startangle=90)
#plt.show()

plt.bar(allpokemontype.index,allpokemontype.values,color=np.random.rand(len(allpokemontype),3),edgecolor='black',linewidth=1.2)

plt.title("Pokemon Type Distribution")
plt.xlabel("Pokemon Type")
plt.ylabel("Count of Pokemon")
plt.tight_layout()
plt.xticks(rotation=45)
plt.grid(axis="y",linestyle="--",alpha=0.7)
plt.savefig("pokemon_type_distribution.png",dpi=300)
plt.gcf().set_facecolor("lightgray")
plt.gca().set_facecolor("lightyellow")
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)
plt.savefig("pokemon_type_distribution.png",dpi=300)
plt.show()