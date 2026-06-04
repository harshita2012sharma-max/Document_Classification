import pickle
from pathlib import Path
 
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.calibration import CalibratedClassifierCV
 
from config import TFIDF_PARAMS, NB_ALPHA
 
 
def train(texts: list[str], labels: list[str]) -> Pipeline:
    
    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(**TFIDF_PARAMS)),
        ("nb",CalibratedClassifierCV(estimator=MultinomialNB(alpha=NB_ALPHA),cv=3)),
    ])
    pipeline.fit(texts, labels)
    return pipeline
 
 
def predict(pipeline: Pipeline, clean_text: str) -> tuple[str, float, dict]:
    
    proba   = pipeline.predict_proba([clean_text])[0]
    classes = pipeline.classes_
 
    scores  = {cls: round(prob * 100, 1) for cls, prob in zip(classes, proba)}
    ranked  = sorted(scores.items(), key=lambda x: x[1], reverse=True)
 
    best_subject = ranked[0][0]
    best_conf    = ranked[0][1]
 
    return best_subject, best_conf, scores
 
 
def save(pipeline: Pipeline, path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as f:
        pickle.dump(pipeline, f)
 
 
def load(path) -> Pipeline:
    with open(path, "rb") as f:
        return pickle.load(f)
 