import tensorflow as tf
from tensorflow.keras.datasets import cifar10
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.models import Dense, Dropout, Activation, Flatten, Conv2D, MaxPooling2D

X = pickle.load(open("X.pickle", "rb"))
y = pick.load(open("y.pickle", "rb))

X = x/255.0

model = Sequential()
model.add(
  Conv2D( 
    64,
    (3,3),
    input_shape = X.shpae[1:]))
model.add(Activation("relu"))
model.add(MaxPooling2D(pool_size=(2,2)))

model.add(Flatten())
model.add(Dense(64))

model.add(Dense(1))
model.add(Activation('sigmoid'))

model.compile(
  loss="binary_crossentropy",
  optimizer="adam",
  metrics=["accuracy"])

model.fit(X, y, batch_size=32, validation_split=0.1)
