import pandas as pd
import numpy as np

df=pd.read_csv("datasets/messy_dataset.csv")

#COMMENTS - QUESTIONS OF THE FIRST 5 QUESTIONS
"""1. How many rows and columns are present?
2. What are the column names?
3. What are the data types of each column?
4. Display the first 5 and last 5 records.
5. Get the statistical summary of numerical columns."""

print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.head())
print(df.tail())
print(df.describe())


"""1. Which columns contain missing values?
2. How many missing values are in each column?
3. Which column has the highest number of missing values?
4. What percentage of the dataset is missing in each affected column?"""


print(df.isnull().sum())
print(df.isnull().sum())
print(df.isnull().sum().max())
print((df.isnull().sum()/len(df)) *100)


"""1. Find the total number of duplicate rows.
2. Display only the duplicate records.
3. Identify which customer record is duplicated.
4. Find how many rows would remain after removing duplicates (without modifying your original DataFrame)."""

print(df.duplicated().sum())
print(df.duplicated())
print(df.shape)
df=df.drop_duplicates()
print(df.shape)


"""1. How many unique cities are present?
2. Display all unique city names.
3. How many customers belong to each city?
4. Are there differently formatted city names? Identify them.
5. How many unique membership categories are present?
6. Display all unique membership values.
7. Are there differently formatted membership names? Identify them."""

print(df["City"].unique())
print(df["City"].nunique())
print(df["Membership"].unique())
print(df["Membership"].nunique())
print(df["City"].value_counts())
print(df["Membership"].value_counts())



"""1. Find the average customer age.
2. Find the median customer age.
3. Find the minimum and maximum age.
4. Find the total of all customer ages.
5. Find the average Purchase Amount.
6. Find the minimum and maximum Purchase Amount.
7. Identify whether Age = 150 is an unusual value.
8. Explain why calculating Purchase Amount statistics may produce an error."""

"""print(df["Age"].mean())
print(df["Age"].median())
print(df["Age"].min())
print(df["Age"].max())
print(df["Age"].sum())
print(df["Purchase_Amount"].min())
print(df["Purchase_Amount"].max())
print(df["Age"])
print(df["Age"].sort_values())
print(df.describe())
"""
"""1. Create a copy of the original DataFrame so the original data remains unchanged.
2. Remove duplicate records.
3. Handle the missing values in the Age column.
4. Handle the missing values in Purchase_Amount wherever possible.
5. Standardise the City column.
6. Standardise the Membership column.
7. Investigate the unusual age value 150 and decide how to handle it.
8. Check the missing values again after cleaning.
9. Check duplicates again after cleaning.
10. Display the cleaned DataFrame."""

df_copy=df.copy()
print(df_copy.duplicated().sum())

df_copy=df_copy.drop_duplicates()
df_copy["Age"]=df_copy["Age"].fillna(
    df_copy["Age"].median()
)

print(df_copy.duplicated().sum())
df_copy["City"]=df_copy["City"].str.strip().str.title()
df_copy["Membership"]=df_copy["Membership"].str.strip().str.title()

print(df_copy["Membership"].unique())
print(df_copy["City"].unique())
print(df_copy.duplicated().sum())
print(df_copy)