# # KNN Defintion :-Apne Nearest Data Point ko Dekh Kar Apna Dcision Create Karta Hai
 
# How Does KNN Works?

# Step1:-Chosse Number of NEighbors to Consider 
# Eg: K=3 means K has 3 Neighbors

# Step2:- K 
# Find the Closest Data Point to get input

# Step 3:- How Many are there in each class 

# Step4:-Predict those class which Forward in majority

# tip:
# Every time use Odd Number
# this is not Efficient Large set cos it check or compare each data 

from sklearn.neighbors import KNeighborsClassifier

X=[
    [180,7],
    [200,7.5],
    [250,8],
    [300,8.5],
    [330,9],
    [360,9.5]
]

#0=Apple, 1=Orange
Y=[0,0,0,1,1,1]

model=KNeighborsClassifier(n_neighbors=3)

model.fit(X,Y)

weight=float(input("Enter the Weight in grams: "))
size=float(input("Enter the size in cm: "))

prediction=model.predict([[weight,size]])[0]# Reason of Using this BEcuse without[0] it will return Raw list we put this[0] to get the Output Original Output Without List

if prediction==0:
    print("This is an Apple")
else:
    print("This is an Orange")