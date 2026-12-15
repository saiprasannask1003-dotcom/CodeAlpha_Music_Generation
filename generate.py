import pickle
import numpy as np
from tensorflow.keras.models import load_model
from music21 import stream, note, chord

# Load trained model
model = load_model("model/music_generator.keras")

# Load musical notes
with open("model/notes.pkl", "rb") as file:
    notes = pickle.load(file)

# Prepare note mapping
unique_notes = sorted(set(notes))
note_to_int = {n: i for i, n in enumerate(unique_notes)}
int_to_note = {i: n for n, i in note_to_int.items()}

sequence_length = 50

# Prepare starting sequence
start = np.random.randint(0, len(notes) - sequence_length)
pattern = [note_to_int[n] for n in notes[start:start + sequence_length]]

# Generate music
prediction_output = []

for _ in range(100):
    prediction_input = np.reshape(pattern, (1, sequence_length))
    prediction = model.predict(prediction_input, verbose=0)
    index = np.argmax(prediction)
    result = int_to_note[index]

    prediction_output.append(result)
    pattern.append(index)
    pattern = pattern[1:]

# Convert notes into MIDI
output = stream.Stream()

for item in prediction_output:
    if "." in item:
        pitches = item.split(".")
        chord_notes = [note.Note(p) for p in pitches]
        output.append(chord.Chord(chord_notes))
    else:
        output.append(note.Note(item))

output.write("midi", fp="generated_music/ai_generated_music.mid")

print("AI Music Generated Successfully!")