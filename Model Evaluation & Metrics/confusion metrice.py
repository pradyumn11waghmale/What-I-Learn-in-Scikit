# what is confusion metrics
# Eg:we build a machine who only ans in yes or nonlocal
# if the person is covid positive machine says:yes
# and its actually positive

# if the person the person is corona negative and machine says its 
# it that person is corona negative 

# if the the machine says the person is corona negative but in actual the person the is corona positive

# so basically we decide on basis of 4 outcomes this is called confusion metrics

# so basically in this type of metrics
# there are four types of outcomes

# 1.True Positive(TP):                        2. True Negative(TN):
# Eg:machine says student Will pass           Eg:machine says Student will Fail 
# Student Actually pass                       Student Actully gets Fail
# Correct Guess                               Correct Guess

# 3.False Positive(FP):                       4.False Negative:
# Eg:Machine says Student will pass           Eg:Machine says Student gets Failed 
# but Student Actually gets Failed            But Actually its Gets passed
# Wrong Guess                                 Wrong Guess

# -------Pass-------------|------Fail----------
# |_____________|_Actual__|______Actual_______|
# |_Pred_pass___|__TP_____|_FP(Machine Wrong}_|
# |__Pred_fail__|__FN_____|__TN_______________|

from sklearn.metrics import confusion_matrix

y_true=[1,0,1,0,0,1,0,1,1,0]

y_pred=[0,1,0,1,1,0,1,0,0,1]

cm=confusion_matrix(y_true,y_pred)

print("Confusion Matrix")
print(cm)


# this very important
# it is used in forensic detection crime detection in medical Field 
