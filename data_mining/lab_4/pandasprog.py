import pandas as pd

df = pd.DataFrame({
    "Names": ['Aayushka', 'Aries', 'Arpan', 'Manju'],
    "Age": [22, 22, 22, 23],
    "salary": [100000, 200000, 300000, 400000],
    "rating" : [9,8,10,9.5],
    "budget" : [20,15,67,80]
})
df.head(2)
df.tail(2)
df.shape
df.describe()
df['Names']
df['Names'][0]
df[df['Names']== 'Aries']
df[df['Age']>22]
df.iloc[0,0]
df.iloc[:2, :1] 
df[df['budget'] >= 19]['Names']
df[df["rating"]==9][['Names','rating']]
