# accuracy=Correct_prediction/total_prediction
# sklearn.metrics
# model accuracy
# the og result is used to be 100 but our model guess 95 
# so 5 points difference is error 

# what is sk metrics?
# basically we consider it as a tool box "isko hum bata sakte hai mere model kuya guess kiya "
# "aur actual mai kya hua hai "
# aur phir ye wapas say nikal k dega
# accuracy we uded to check how much our model is often right or wrong
# it is not used for training and prediction purpoe
# it just used to scoring the result
# if we are using this we don't need to manually calculate python dos hard maths behind the process

from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score

#true answers(hat actually happened)
y_true=[1,0,1,1,0,1,0]

#Model's prediction (What it guessed)
y_pred=[1,0,1,0,1,0,0]

#evaluation
print("Accuracy:",accuracy_score(y_true,y_pred))
print("Precision:",precision_score(y_true,y_pred))
print("Recall:",recall_score(y_true,y_pred))
print("F1 Score:",f1_score(y_true,y_pred))
