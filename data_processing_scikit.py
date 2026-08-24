import pandas as pd

data={
    'Name':['Praveen','Om','Sahil','Rohit','Umesh'],
    'Age':[25,None,44,23,None],
    'Salary':[50000,60000,70000,None,None]
}

df=pd.DataFrame(data)
print("Original DataFrame")
print(df)

print(df.isnull().sum())
df_dropna=df.dropna()
print(df_dropna)

df['Age'].fillna(df['Age'].mean(),inplace=True)
df['Salary'].fillna(df['Salary'].mean(),inplace=True)
print(df)

print(df.isnull().mean()*100)

# to get the percentage of missing data from table


# practice

# import pandas as pd

# data={
#     'Name':['Nehal','Omkar','Sonali','Rahul','Kartik'],
#     'Age':[25,None,None,23,17],
#     'Salary':[50000,None,70000,80000,None]
# }

# df=pd.DataFrame(data)
# print("Original Value")
# print(df)

# print(df.isnull().mean()*100)
# drop_na=df.dropna()
# print(drop_na)

# df['Age'].fillna(df['Age'].mean(),inplace=True)
# df['Salary'].fillna(df['Salary'].mean(),inplace=True)
# print(df)



