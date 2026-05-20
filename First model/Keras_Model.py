# Setup plotting
import matplotlib.pyplot as plt
from matplotlib import style
#basics
import pandas as pd
import numpy as np
#Keras
from tensorflow import keras
from tensorflow.keras import layers
import tensorflow as tf
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import make_column_transformer, make_column_selector
from sklearn.model_selection import train_test_split
#print(plt.style.available)

plt.style.use('seaborn-v0_8-dark-palette')
# Set Matplotlib defaults
plt.rc('figure', autolayout=True)
plt.rc('axes', labelweight='bold', labelsize='large',
       titleweight='bold', titlesize=18, titlepad=10)
plt.rc('animation', html='html5')

#loads the data
weather_data = pd.read_csv("RandomForestFolder/data.csv", low_memory=False)

# Selects specific columns that I can use for the model
selected_columns = ['latitude', 'longitude', 'elevation', 'tavg', 'tmax', 'tmin', 'year', 'month', 'day']

# Splits the data into features (X) and target (y)
X = weather_data[selected_columns]
y = weather_data['fire status']

preprocessor = make_column_transformer(
    (StandardScaler(),
     make_column_selector(dtype_include=np.number)),
    (OneHotEncoder(sparse_output=False),
     make_column_selector(dtype_include=object)),
)

X = preprocessor.fit_transform(X)
y = np.log(y) # log transform target instead of standardizing

input_shape = [X.shape[1]]
print("Input shape: {}".format(input_shape))
      
pd.DataFrame(X[:10,:]).head()

model = keras.Sequential([
    layers.Dense(128, activation='relu', input_shape=input_shape),
    layers.Dense(128, activation='relu'),    
    layers.Dense(64, activation='relu'),
    layers.Dense(1),
])

model.compile(
    optimizer="adam",
    loss="mae",
)

history = model.fit(
    X, y,
    batch_size=128,
    epochs=200,
)

history_df = pd.DataFrame(history.history)
# Starts the plot at epoch 5
history_df.loc[5:, ['loss']].plot();

learning_rate = 0.1
batch_size = 32
num_examples = 256
