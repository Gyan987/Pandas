import pandas as pd

#df=pd.read_csv('data.csv',index_col="Name")
#print(df.loc["Pikachu"])

#print(df.loc["Mewtwo",["Height","Weight","Type1","Type2"]])

#print(df.iloc[0:11:2,0:3])

df=pd.read_csv("data.csv")

#Wdf=df.drop(columns=["Legendary"])
#print(df)

#print(df["Name"].to_string())

#legendary_pokemon=df[df["Legendary"]==True]

#print(legendary_pokemon)

#@heavy_pokemon=df[df["Weight"]>100]
#print(heavy_pokemon)

#flying_pokemon=df[(df["Type1"]=="Fire") &
#                  (df["Type2"]=="Flying")]
#print(flying_pokemon)

rock_pok=df[(df["Type1"]=="Rock") &
             (df["Type2"]=="Flying")]

print(rock_pok)