import numpy as np
import pandas as pd
import os

df = pd.read_csv('https://raw.githubusercontent.com/araj2/customer-database/master/Ecommerce%20Customers.csv')
# print(df.iloc[:,3:].head())
df = df.iloc[:,3:]
# print(df[df["Length of Membership"] > 3])
df = df[df["Length of Membership"] > 1]
df = df.drop(columns=["Avg. Session Length"])
df.to_csv(os.path.join('data', 'customer_data.csv'), index=False)
# print(df.head())