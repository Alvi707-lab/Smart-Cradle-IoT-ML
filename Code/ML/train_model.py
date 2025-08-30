# train_model.py
# Demo scaffold: shows how models were trained in thesis (no dataset included).
import os
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import numpy as np

def load_features(features_dir):
    # Placeholder: In real work you'd load processed MFCC arrays.
    # For demonstration, keep small sample arrays (X_sample.npy, y_sample.npy) if you want to run.
    X = np.load(os.path.join(features_dir, 'X_sample.npy'))
    y = np.load(os.path.join(features_dir, 'y_sample.npy'))
    return X, y

def main():
    features_dir = 'Datasets/processed'
    if not os.path.exists(features_dir):
        print('Processed features not found. This repo is for demonstration.')
        return
    X, y = load_features(features_dir)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    clf = RandomForestClassifier(n_estimators=100)
    clf.fit(X_train, y_train)
    preds = clf.predict(X_test)
    print('Accuracy:', accuracy_score(y_test, preds))
    joblib.dump(clf, 'Results/cry_model_rf.pkl')
    print('Model saved to Results/cry_model_rf.pkl')

if __name__ == '__main__':
    main()
