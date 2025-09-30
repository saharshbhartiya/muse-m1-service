import pandas as pd
import markovify
import json

print("Reading dataset from CSV...")

try:
  df = pd.read_csv("chordonomicon.csv" , on_bad_lines='skip')
except FileNotFoundError:
  print("Enter the corrext name of file")
  exit()

progressions = df['chords'].dropna()
corpus = "\n".join(progressions)

print("Training Markov Model on New Data...")
text_model = markovify.NewlineText(corpus, state_size=2)
text_model.compile(inplace=True)
model_json = text_model.to_json()

with open("chord_model.json" , "w") as f:
  json.dump(model_json , f)

print("Model training complete. Saved to chord_model.json!")