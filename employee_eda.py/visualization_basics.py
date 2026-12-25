import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import seaborn as sns
salary = [20000, 25000, 30000, 28000, 35000, 40000]
plt.plot(salary)
plt.title("Employee Salary ")
plt.ylabel("Employee Number")
plt.xlabel("Salary ")
plt.show(   )


ages = [20, 22, 23, 24, 25, 25, 26, 28, 30, 45]
plt.hist(ages)
plt.xlabel("Student Ages")
plt.ylabel("Student Number")
plt.show()

"""return the lower , upper bound and identifies outliers """
ages = [20, 22, 23, 24, 25, 26, 27, 28, 30, 45]
plt.boxplot(ages)
plt.title("Employee Age Distribution")
plt.ylabel("Age")
plt.show()

""" bar chart -  how many people from each column or value """
city=["Bangalore","Hyderabad","Delhi"]
bar=[5,3,2]
plt.bar(city,bar)
plt.title("Customers by city ")
plt.xlabel("Cities")
plt.ylabel("Customers")
plt.show()

""" now we are going to handle graph of the messy dataset """
df=pd.read_csv("datasets/messy_dataset.csv")
df["City"]=df["City"].str.strip().str.title()
count=df["City"].value_counts()
plt.bar(count.index,count.values)
plt.title("Customer by City")
plt.xlabel("City")
plt.ylabel("Number of customers")   
plt.show()


""" Scatter Plot Graph -  shows the relationship between two numerical columns"""
"""we can see that purchase amount increases as age increases """
experience = [1, 2, 3, 5, 8]
salary = [20000, 25000, 30000, 40000, 55000]
plt.scatter(experience,salary)
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.show()


""" Scatter Plot Graph - with our messy dataset """
df["Purchase_Amount"]=pd.to_numeric(
    df["Purchase_Amount"],
    errors="coerce"   #replace unknown with null value 
)

plt.scatter(df["Age"],df["Purchase_Amount"])
plt.xlabel("Age")
plt.ylabel("Purchase_Amount")
plt.show()


""" Correlation Graph - how 2 values are related to each other """
data = {
    "Experience": [1, 2, 3, 4, 5],
    "Salary": [20000, 22000, 30000, 35000, 40000]
}

df_sample=pd.DataFrame(data)
cor=df_sample["Experience"].corr(
    df_sample["Salary"] 
)
print(cor)


""" Relating Correlation with our messy dataset"""
df["Purchase_Amount"]=pd.to_numeric(
    df["Purchase_Amount"],
    errors="coerce"
)
corr=df[["Age","Purchase_Amount"]].corr()
print(corr)


"""Heatmap producing """

# Calculate correlation table
cor = df[["Age", "Purchase_Amount"]].corr()

print("Correlation Table:")
print(cor)

# Create heatmap
sns.heatmap(cor, annot=True, cmap="coolwarm")

plt.title("Customer Correlation Heatmap")
plt.show()
