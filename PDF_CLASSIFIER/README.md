# PDF Subject Classifier

A machine learning project that automatically classifies PDF documents into academic subjects based on their textual content.

The idea behind this project was to build a simple yet practical NLP pipeline that can process multiple PDF files, extract text, and predict the most relevant subject category along with a confidence score.

## Subjects Supported

* Chemistry
* Physics
* Mathematics
* Biology
* History
* Computer Science
* Economics

## How It Works

1. Extract text from PDF files using PyMuPDF.
2. Clean and preprocess the extracted text using NLTK.
3. Convert text into numerical features using TF-IDF Vectorization.
4. Classify documents using a Multinomial Naive Bayes model.
5. Generate a CSV report containing:

   * Predicted subject
   * Confidence score
   * Alternative prediction
   * Extraction details

## Tech Stack

* Python
* Scikit-learn
* Pandas
* NLTK
* PyMuPDF

## Project Structure

text
PDF_CLASSIFIER
│
├── pdfs/                 
├── output/              
├── model/                
└── src/
    ├── main.py
    ├── extractor.py
    ├── preprocessor.py
    ├── model.py
    ├── reporter.py
    ├── training_data.py
    └── config.py


## Running the Project

Install dependencies:

'''bash
pip install -r requirements.txt


Run:

'''bash
python src/main.py
'''

The generated report will be saved as:

'''text
output/classification_report.csv
'''

## Sample Results

| PDF                   | Predicted Subject |Confidence  |
| --------------------- | ----------------- | ---------- |
| biology_genetics.pdf  | Biology           | 68.2%      |
| chemistry_organic.pdf | Chemistry         | 65.9%      |
| cs_algorithms.pdf     | Computer Science  | 62.2%      |
| economics_macro.pdf   | Economics         | 75.1%      |

## Challenges Faced

One interesting challenge was obtaining realistic confidence scores. Initial models produced overly confident predictions (95–100%). By tuning TF-IDF parameters and Naive Bayes smoothing, the model now produces more realistic confidence estimates while maintaining correct classifications.

## Future Improvements

* OCR support for scanned PDFs
* Larger training corpus
* BERT-based document classification
* REST API deployment
* Web interface for document uploads

## About Me

I have done my graduation in Mathematics in 2025,currently working as an intern in regex software where i am building projects in Data Science, Machine Learning, DL and NLP. This project was created to strengthen my understanding of text preprocessing, feature engineering, and document classification workflows.
