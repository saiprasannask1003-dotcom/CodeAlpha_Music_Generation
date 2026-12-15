
import os
import glob
import pickle
from music21 import converter, note, chord

DATASET_PATH = "dataset"
OUTPUT_PATH = "model/notes.pkl"

def extract_notes():
    notes = []

    midi_files = glob.glob(
        os.path.join(DATASET_PATH, "**", "*.mid"),
        recursive=True
    )

    print(f"Found {len(midi_files)} MIDI files.")

    for file in midi_files:
        try:
            midi = converter.parse(file)

            for element in midi.flatten().notes:
                if isinstance(element, note.Note):
                    notes.append(str(element.pitch))
                elif isinstance(element, chord.Chord):
                    notes.append(".".join(
                        str(n) for n in element.normalOrder
                    ))

        except Exception as error:
            print(f"Skipping {file}: {error}")

    os.makedirs("model", exist_ok=True)

    with open(OUTPUT_PATH, "wb") as file:
        pickle.dump(notes, file)

    print(f"Extracted {len(notes)} musical notes.")
    print(f"Saved notes to {OUTPUT_PATH}")

if __name__ == "__main__":
    extract_notes()
