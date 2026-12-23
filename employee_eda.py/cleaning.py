import numpy as np
import pandas as pd

df=pd.read_csv("datasets/employee.csv")
print(df)



# First insert some missing values to find out errors and clean the dataset 

df.loc[2,"Salary"]=np.nan #this will add a null value of salaray's 2nd index
df.loc[4,"Salary"]=np.nan

# Now we are going to insert a duplicate record to create a messy dataset 
df=pd.concat([df,df.iloc[[0]]],ignore_index=True)

# Now we are adding a inconsistent department name 
df.loc[5,"Department"]="hr"

# We have now created a messy dataset 
print("\nMessy Dataset")
print(df)


# Now we will find the missing values
print("\nMissing Values")
print(df.isnull().sum()) # returns the total number of missing values at each column 

# duplicated() - this returns the index of the duplicated value
# duplicated().sum() - this returns the number of duplicated values 

print("\n",df.duplicated().sum())

# we are now just seeing through department column 
print("\n",df["Department"].value_counts()) # here we find that there is a seperate "hr" column being counted 

# now we clean and correct the above code 
df["Department"]=df["Department"].str.upper() # this changes all the value to Upper Case so that "hr" will now be converted to "HR"
print("\n",df["Department"].value_counts()) # printing the corrected dataset 



#                                               NOW WE ARE GOING TO HANDLE TO MISSING VALUES AND FILL IT 
#dataset before removing null values
print 
print(df.shape)

df_without_null=df.dropna()

#removing all null value rows
print(df_without_null)

#shape of the dataset after removing null values 
print("\n",df_without_null.shape)


# now we are going to fill or replace null values with the mean value of that column
df_filled=df.copy() # copied the entire dataset fom sample

df_filled["Age"]=df_filled["Age"].fillna(
    df_filled["Age"].mean()
)  # we have now replaced the null values with the mean value

print("\nAges after filling null values with mean")
print("\n",df_filled["Age"])


#     Now we are going to handle duplicate values
df_clean=df.copy()

print("\nPrinting the number of duplicated data before removing duplicates")
print(df_clean.duplicated().sum())

df_clean=df_clean.drop_duplicates()   # drop_duplicated - removes the duplicated values in the column 
print(df_clean.duplicated().sum())
print(df_clean.shape)