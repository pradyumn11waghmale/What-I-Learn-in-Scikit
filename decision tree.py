# defination of decentry classifier ek aisa model hai jisse 
# aap prediction banaoge by asking the series of Yes No Question bse on data Features
# decentry means in decision tree that final leaf of the tree will give you output

# Example:-
# is fever >100
#    yes>then ask cough?
#       yes>then it is a Flu 
# if No>then maybe 
# No-then No Flu

from sklearn.tree import  DecisionTreeClassifier

X=[
    [7,2], #Apple
    [8,3],#Apple
    [9,8],#Orange
    [10,9],#Orange
]

Y=[0,0,1,1] #0=Apple, 1=Orange

model=DecisionTreeClassifier()

model.fit(X,Y)

size=float(input("Enter the size in cm: "))
shade=float(input("Enter the color shade in (1-10) Range: "))

result=model.predict([[size,shade]])[0]

if result==0:
    print("This is likely an Apple")
else:
    print("This is Likely an Orange")

# Tree Golden Rule for Decision making tree 

# 1.jitne machine ko acche say machine ko rule Doge utne acche say kaam karegi 
# ecintry tab accha kam karega tab jab ddecision clearly step by step logic follo karange

# 2.Trees can be too smart jitna  jyada traing data dete jaoge utna jaldi khu memorize krte jate hai
#  an this situation is called overfitting and this consider bad

# 3. this is very easy to Explain in the Interview or Your Boss


# Overfiting:- Bassically "Rattebazzi" Study So hrd That oneout of Syllabus Quetion can Fuck you

# underfitting: You Provide Less Data point hile training that Machine Does'nt Defferentiate

# Perfect Fitting: in the Name That we Provide Model With right Amount of data and Full data
