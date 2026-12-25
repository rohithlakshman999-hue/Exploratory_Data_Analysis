import pandas as pd
import numpy as np

df=pd.read_csv("datasets/messy_dataset.csv")

#Here we are going to convert the unknown values to nan , so that it can be counted to numeric value , or else numeric conversions cannot be done 

df["Purchase_Amount"]=pd.to_numeric(
    df["Purchase_Amount"],
    errors="coerce"
)


#after converting unknown values to numeric conversions 

print(df["Purchase_Amount"])
print(df["Purchase_Amount"].dtype)
df_mean=df["Purchase_Amount"].mean()
print(round(df_mean,2))


"""before  replacing  the null values with mean or median , null values =0"""
print(df.isnull().sum())

"""replacing the null values with median value """
df["Purchase_Amount"]=df["Purchase_Amount"].fillna(
    df["Purchase_Amount"].median()
)

"""after replacing null values with median """
print(df.isnull().sum())
print(df["Purchase_Amount"])

""" now replacing null values of ages with median """
print(round(df["Age"].mean()))

df["Age"]=df["Age"].fillna(
    df["Age"].mean()
)

""" now returning all the values of ages after replacing null with mean value """
print(round(df["Age"]))


""" now we are going to see about the outliers """
""" values generally very higher or very lower than the values of that column """

q1=df["Age"].quantile(0.25) # first half , 25% of the data 
q3=df["Age"].quantile(0.75) # second half , 75% of the data 

iqr=q3-q1
lower=q1-(1.5*iqr)
upper=q3+(1.5*iqr)

outliers=df[(df["Age"]<lower)|(df["Age"]>upper)] #Values generally higher than the upper bound or lower than the lower bound. 
print(outliers)
print(len(outliers))


"""remove the outliers from the dataset """
print(df.shape)
"""df_cleaned=df[
    (df["Age"]>=lower )&
     (df["Age"]<=upper)
]
print(df_cleaned["Age"])
print(df_cleaned.shape)
"""


""" another method , is to replace the value with either lower or upper """
df["Age"]=df["Age"].clip(lower,upper)
print(round(df["Age"]))