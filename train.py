
import os
import pickle
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout

# Load preprocessed musical notes
with open("model/notes.pkl", "rb") as file:
    notes = pickle.load(file)

# Prepare note mapping
unique_notes = sorted(set(notes))
note_to_int = {note: i for i, note in enumerate(unique_notes)}

sequence_length = 50
X = []
y = []

# Create training sequences
for i in range(len(notes) - sequence_length):
    sequence = notes[i:i + sequence_length]
    target = notes[i + sequence_length]

    X.append([note_to_int[note] for note in sequence])
    y.append(note_to_int[target])

X = np.array(X)
y = np.array(y)

# Build LSTM model
model = Sequential([
    Embedding(len(unique_notes), 64, input_length=sequence_length),
    LSTM(128, return_sequences=True),
    Dropout(0.2),
    LSTM(128),
    Dense(128, activation="relu"),
    Dropout(0.2),
    Dense(len(unique_notes), activation="softmax")
])

model.compile(
    loss="sparse_categorical_crossentropy",
    optimizer="adam"
)

# Train model
model.fit(
    X, y,
    epochs=10,
    batch_size=128,
    validation_split=0.1
)

# Save trained model
os.makedirs("model", exist_ok=True)
model.save("model/music_generator.keras")

print("Music generation model trained and saved!")
