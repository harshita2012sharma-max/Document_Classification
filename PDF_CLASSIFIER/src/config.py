from pathlib import Path
 
ROOT = Path(__file__).resolve().parent.parent
 

PATHS = {
    "pdfs"  : ROOT / "pdfs",           
    "output": ROOT / "output",         
    "model" : ROOT / "model",        
}
 

OUTPUT_CSV   = PATHS["output"] / "classification_report.csv"
MODEL_FILE   = PATHS["model"]  / "nb_pipeline.pkl"
 
#  Subject that model is classifying
SUBJECTS = [
    "Chemistry",
    "Physics",
    "Mathematics",
    "Biology",
    "History",
    "Computer Science",
    "Economics",
]
 
# TF-IDF hyperparameters
TFIDF_PARAMS = {
    "ngram_range" : (1, 2),    
    "max_features": 3000,    
    "sublinear_tf": True, 
    "max_df"      : 0.9,
    "min_df"      : 2,
    "analyzer"    : "word",
}
 
# Model hyperparameter
NB_ALPHA = 3.0   
# low smoothing → sharper, higher confidence scores
 
# Confidence thresholds 
CONF_HIGH   = 70.0   
CONF_MEDIUM = 40.0  