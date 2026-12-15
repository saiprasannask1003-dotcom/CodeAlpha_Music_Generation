# AI Music Generation using LSTM

## Project Overview
This project uses Artificial Intelligence and Deep Learning to generate musical note sequences using an LSTM (Long Short-Term Memory) neural network.

The generated musical sequences are converted into MIDI files that can be downloaded and played using MIDI-compatible software.

## Technologies Used
- Python
- TensorFlow
- LSTM Neural Network
- Music21
- NumPy
- Flask
- HTML
- CSS
- Google Colab

## Project Workflow
1. Collect classical music MIDI datasets.
2. Extract musical notes using Music21.
3. Prepare note sequences for model training.
4. Train an LSTM model using Google Colab.
5. Generate new musical note sequences.
6. Convert generated notes into MIDI format.
7. Download the generated MIDI file through the Flask web application.

## Project Structure
- `app.py` – Flask web application
- `preprocess.py` – MIDI preprocessing
- `train.py` – Model training
- `generate.py` – Music generation
- `model/` – Trained model and note data
- `generated_music/` – Generated MIDI files
- `templates/` – HTML files
- `static/` – CSS files

## How to Run
1. Install the required packages:
   `pip install -r requirements.txt`
2. Run the Flask application:
   `python app.py`
3. Open `http://127.0.0.1:5001` in your browser.
4. Download the generated MIDI file.

## Internship
**CodeAlpha – Artificial Intelligence Internship**

Project 3: Music Generation with AI
