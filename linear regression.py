# Linear regression 
# 1.Finds a Pattern in old Data 
# 2.Straight Line 
# 3.Line 

# [[value]] 2d list
# eg:-[[6]]

# How our model Sees Data 
# x=[[1],[2],[3],[5]]

# Why 2d why not we represent data in 1d like x=6 or x=[6]
# Our Model Treat the Rows as Example and Column as Features 
# if use only[6] will consider that this [6] Row has  hve many features now from this example[[6]] it will consider that this row has one feature and this the correct way 

# Syntax for programm of linear regression

# We are creating our Object by uing Linear regression model

# from sklearn.linear_model import LinearRegression this is class  
# This is varible name inshort Our machine name--> model=LinearRegression()-->(This is our Class Constructor)
# model.fit(X,Y) --->in this stage we are training our object i.e our model using[x,y] on this stage our model start to learn pattern(.)and(=)<-- Symbol in syntaxx is used to call object k ander ka function
# .fit-->is inbuilt function used to train the data,[x]=This variable is the input data,[Y]=This variable is targeted/Output data
# model.predict([[Value]]---> now we tell our model that "Abhi jo ModelMila tha uske basis Pay Output Predict karo....",predict is a "MethodType"i.e inbuilt Function make sure your input is in 2d list reason is above

from sklearn.linear_model import LinearRegression
X=[[1],[2],[3],[4],[5]]
Y=[40,50,65,75,90]

Model=LinearRegression()

Model.fit(X,Y)

hours=float(input("Enter How many hours You studied ="))

predicted_marks=Model.predict([[hours]])

print(f"Based on your hours{hours}you may Score around{predicted_marks}")

# Unspoken Rules of Ml Engineering

# 1.Its not about the line,its about the story behind every dataset
# 2.Start with small Dataset Not Big bigExcel sheets Use 5 rows Dataset
# 3.Accuracy is not always the goal 
