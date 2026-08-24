# "Machine kuch example Learn karti hai to Clasify new things into Groups"
# Example:-
# Problem=Email filter
# Predict=is mail is Spam or not
# Clssification=This Problem Hve Two labels 

# in Linear Regression the Output is not Constant the Value is ill Change According to Input and Prediction of The Machine
# But in logistic Regression the output is fixed or constant i.e Yes or No
# Ouput in logistic Regression is in binary its 0(Negative) or 1(Positive)

# Defination of Logistic Regression:- Logistic Regression is a type of Classifiction Model iska Use hum Karege Binary Outcome Ko Predict karne may

from sklearn.linear_model import LogisticRegression

X=[[1],[2],[3],[4],[5]] # This Is Feature 
Y=[0,0,1,1,1] # result 0=f,1=p , This is label Variable Value 

model=LogisticRegression()

model.fit(X,Y)

hours=float(input("Enter How Many Hours did you Stuied = "))

result=model.predict([[hours]])[0]

if result==1:
    print(f"Based on hours{hours},you likely To PASS")
else:
    print(f"Based on hours{hours},you likely to Fail")
