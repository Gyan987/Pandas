import pandas as pd
from matplotlib import pyplot as plt
import numpy as np

df=pd.read_csv("data.csv")
print(df)

plt.plot(df['Height'], df['Weight'])
#plt.show()

plt.scatter(df['Height'], df['Weight'])
#plt.show()

plt