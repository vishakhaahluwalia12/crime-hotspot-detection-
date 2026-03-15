
import pandas as pd
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler

# Load dataset
df = pd.read_csv("../dataset/NYPD_Arrest_Data_2024.csv")

# Select useful columns
df = df[['PERP_RACE','PERP_SEX','AGE_GROUP','ARREST_BORO','Latitude','Longitude','LAW_CAT_CD']]
df = df.dropna()

# Encode categorical columns
le = LabelEncoder()
for col in ['PERP_RACE','PERP_SEX','AGE_GROUP','ARREST_BORO','LAW_CAT_CD']:
    df[col] = le.fit_transform(df[col])

# Features and target
X = df[['PERP_RACE','PERP_SEX','AGE_GROUP','ARREST_BORO','Latitude','Longitude']]
y = df['LAW_CAT_CD']

# Train test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Feature scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Deep Learning Model
model = Sequential()
model.add(Dense(64, activation='relu', input_shape=(X_train.shape[1],)))
model.add(Dropout(0.3))
model.add(Dense(32, activation='relu'))
model.add(Dropout(0.3))
model.add(Dense(16, activation='relu'))
model.add(Dense(len(np.unique(y)), activation='softmax'))

model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])

# Train model
history = model.fit(X_train, y_train, epochs=20, batch_size=32, validation_split=0.2)

# Evaluate
loss, accuracy = model.evaluate(X_test, y_test)
print("Test Accuracy:", accuracy)
