# inference.py
import os
import joblib
from feature_extraction import extract_mfcc

def predict(audio_path, model_path='Results/cry_model_rf.pkl'):
    if not os.path.exists(model_path):
        print('Model not found. Repo prepared as showcase.')
        return
    model = joblib.load(model_path)
    feat = extract_mfcc(audio_path)
    feat = feat.reshape(1, -1)
    pred = model.predict(feat)
    print('Prediction:', pred)

if __name__ == '__main__':
    sample_audio = 'Datasets/sample.wav'
    predict(sample_audio)
