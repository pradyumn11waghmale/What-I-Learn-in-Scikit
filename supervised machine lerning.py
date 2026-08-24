# supervised machine learning cycle

# Collect Labeled Data--->Train Model---> Make Predictions 
#   |                                                |
#   ^-------------Refine Model <---Evluate Performance 
# 
#                Machine Learning Algorithms and
#                      Traning Process
    
                    #       Regression
                    #     ______|________
                    #     |             |
                    #   Linear       Classification
                    #  Regression  ________|_________
                    #     |         |       |         |
                    #     |   Logestic     K-Nernest Decision
                    #     |  Regression     Neighbors   Tree
                    #     |                  (KNN)   Classifier
                    #     |_______|____________|__________|
                    #                  |
                    #                 Model 
                    #                 Training
                    #                 ___|___
                    #                 |     |
                    #              .fit() .predict()



# Regression:-This Represent the Graphical Representation of Data Element
# Linear Regression:As in name Linear regression This show the Linear Representation of Data Elements on Graph
# Classification:- in this our model train to predict the output either this or that(Eg:-this email will go in the pmm or emai is actully important)
# Logistic Regression:-Even though their their is regression in the name but this will give you only 0 or 1 no or yes thi classifies the output bassically
# K-Nearest Neighbors(KNN):-Due to this Method Model will make decision on basis of other nearest Data Point
# Decision Tree Classifier:-This Method train model using if-else statement
# Model Training:-in this we haave to trin the model using twwo different aspects
# .fit():this uses data to train the model 
# .predict():this uses train model uses train model to predict the output