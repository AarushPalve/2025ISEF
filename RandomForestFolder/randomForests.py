# Data Processing
import pandas as pd
import numpy as np

# Modelling
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score, ConfusionMatrixDisplay
from sklearn.model_selection import RandomizedSearchCV, train_test_split
from scipy.stats import randint

# Tree Visualisation - allows for us to see what the model looks like
from sklearn.tree import export_graphviz
from IPython.display import Image
import graphviz

#loading data
weather_data = pd.read_csv("Data_Proscessing/merged data.csv", low_memory=False)
print(sum(weather_data['fire status']))
#preprosessing - gets rid of strings
weather_data['station'] = weather_data['station'].map({'unknown':0})
weather_data['name'] = weather_data['name'].map({'unknown':0})
weather_data['tavg_attributes'] = weather_data['tavg_attributes'].map({'unknown':3})
weather_data['tmax_attributes'] = weather_data['tmax_attributes'].map({'unknown':2})
weather_data['tmin_attributes'] = weather_data['tmin_attributes'].map({'unknown':2})

# Selects specific columns that I can use for the model
selected_columns = ['latitude', 'longitude', 'elevation', 'tavg', 'tmax', 'tmin', 'year', 'month', 'day']

# Splits the data into features (X) and target (y)
X = weather_data[selected_columns]
y = weather_data['fire status']
print(X)
#print(sum(y))
# Splits the data into training and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.2)

rf = RandomForestClassifier()
rf.fit(X_train, y_train)

y_pred = rf.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

# Export the first three decision trees from the forest

for i in range(3):
    tree = rf.estimators_[i]
    dot_data = export_graphviz(tree, feature_names=X_train.columns, filled=True, max_depth=2, impurity=False, proportion=True)
#define the graph and display it
graph = graphviz.Source(dot_data)
from IPython.display import display #doesn't auto import :(
display(graph)