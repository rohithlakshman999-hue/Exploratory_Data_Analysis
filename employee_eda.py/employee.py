import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


data = {
    "Employee_ID": [101, 102, 103, 104, 105,
                    106, 107, 108, 109, 110],

    "Department": ["IT", "HR", "Sales", "IT", "Finance",
                   "HR", "Sales", "IT", "Finance", "Sales"],

    "Age": [25, 30, 28, 35, 40, 27, 32, 29, 45, 31],

    "Salary": [30000, 25000, 35000, 50000, 60000,
               28000, 40000, 45000, 70000, 38000],

    "Experience": [2, 5, 3, 10, 15, 2, 7, 4, 18, 6],

    "Performance": [75, 80, 85, 90, 95,
                    70, 88, 92, 96, 82]
}

df=pd.DataFrame(data)
#SAVING THE DATA VARIABLE TO A CSV NAMED EMPLOYEE.CSV
df.to_csv("datasets/emplyee.csv",index=False)

#prints the entire dataset 
print(df)

#head - first 5 lines /  data of the dataset 
print(df.head())

#tail - last 5 line of the dataset 
print(df.tail())

#shape - shows the number of rows and column on the dataset
print(df.shape)

#column - return all the colums present in the dataset 
print(df.columns)

#info - returns all the details of the table
print("\n Data Information")
print(df.info())


#describe -  returns all the numerical / mathematics in the data
print("\nStatistical Summary ")
print(df.describe())


#value_count() - returns the total count of that particular column like count of each dept
print("\nCount in each department")
print(df["Department"].value_counts())

#unique - returns all the unique values of each department 
print("\nUnique Dept of that column")
print(df["Department"].unique())

#nunique - return the unique count 
print("\nUnique count ")
print(df["Department"].nunique())

#mean - average of the column values
print("\nMean Value of salary")
print("Average Salary : ",df["Salary"].mean())


#max - max value of that column
print("\n")
print("Maximum Salary :",df["Salary"].max())

#min - minimum value of that column 
print("\n")
print("Minimum Value :",df["Salary"].min())

#sum - returns the total added value of that column
print("\n")
print("Total Salary :",df["Salary"].sum())

#groupby - segregate the value according to each column type 
print("\nEach Department Average Salary :")
print(df.groupby("Department")["Salary"].mean())