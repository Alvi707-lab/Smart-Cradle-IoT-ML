# feature_extraction.py
# Example MFCC extraction (for demonstration). Use in interviews to explain pipeline.
import librosa
import numpy as np

def extract_mfcc(path, n_mfcc=13, sr=None):
    """
    Load an audio file and return mean MFCC vector (n_mfcc,)
    """
    y, sr = librosa.load(path, sr=sr)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=n_mfcc)
    return np.mean(mfcc.T, axis=0)

if __name__ == '__main__':
    sample_path = 'Datasets/sample.wav'  # optional small sample
    try:
        feat = extract_mfcc(sample_path)
        print('MFCC shape:', feat.shape)
    except Exception as e:
        print('Sample file not found or error:', e)
