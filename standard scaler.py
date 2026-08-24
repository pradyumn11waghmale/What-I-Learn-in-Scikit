# from sklearn.preprocessing import StandardScaler , MinMaxScaler#(to not bring value in 0 to 1 not negative)
# scaler=StandardScaler()#(it mean=0 an standard devition=1)
# x_scaled=scaler.fit_transform()

# scaler=MinMaxScaler() 
# x_scaled=scaler.fit_transform()


# what is splitting?
# spliting is used to divide the data in two differebt parts
# and other uses to trin the machine

# What is testing data?
# training data is a data where Machine learns from 

import pandas as pd
from sklearn.preprocessing import StandardScaler,MinMaxScaler
from sklearn.model_selection import train_test_split 

data={
'StudyHours':[1,2,3,4,5],
'TestScore':[40,50,60,70,80]
}

df=pd.DataFrame(data)

# StandardScaler
standard_scaler=StandardScaler()
standard_scaled=standard_scaler.fit_transform(df)

print("Standard Scaler Output:")
print(pd.DataFrame(standard_scaled,columns=['StudyHours','TestScore']))

# formula for standard scaler?
#   z= x-μ/σ
# x=actual Value 
# μ=mean of the column
# σ=stndard deviation of the column 

minmax_scaler=MinMaxScaler()
minmax_scaled=minmax_scaler.fit_transform(df)

print("\nMinMax Scaled Output")
print(pd.DataFrame(minmax_scaled,columns=['StudyHours','TestScore']))
 
# MinMaxScaler formula

#           X-Xmin
# Scaled= -----------
#           Xmax-Xmin

# x=actual Value 
# Xmin=Smallest Value in column(Eg:-5 Hours) 
# Xmax=Largest value in Columns(Eg:-1 Hour)

X=df[['StudyHours']]
Y=df[['TestScore']]

X_train, X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.2,random_state=42)

print('Tranining Data')
print(X_train)

print("Test Data")
print(X_test)

print('Tranining Data')
print(Y_train)

print("Test Data")
print(Y_test)

# in train_test_split 
# data split in 80-20 format
# in which 80% data goes for training the model 
# and remaining 20% data used to test the model  
