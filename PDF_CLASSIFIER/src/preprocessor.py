
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
 
for pkg in ("stopwords", "punkt", "punkt_tab"):
    nltk.download(pkg, quiet=True)
 
_STOP_WORDS = set(stopwords.words("english"))
 
 
def clean(text: str) -> str:
    
    # lowercase
    text = text.lower()
 
    # remove digits, punctuation, symbols
    text = re.sub(r"[^a-z\s]", " ", text)
 
    # collapse multiple whitespace into one space
    text = re.sub(r"\s+", " ", text).strip()
 
    # tokenise
    tokens = word_tokenize(text)
 
    # remove stopwords and very short tokens
    tokens = [t for t in tokens if t not in _STOP_WORDS and len(t) > 2]
 
    return " ".join(tokens)