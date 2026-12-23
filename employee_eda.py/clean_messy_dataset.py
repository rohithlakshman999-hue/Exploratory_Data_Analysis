import pandas as pd
import numpy as np

df=pd.read_csv("datasets/messy_dataset.csv")

print(df.duplicated().sum())
print(df.isnull().sum())
