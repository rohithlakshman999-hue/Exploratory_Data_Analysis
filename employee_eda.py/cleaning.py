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




