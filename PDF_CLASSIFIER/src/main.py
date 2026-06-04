 
import sys
from pathlib import Path 
sys.path.insert(0, str(Path(__file__).parent))
 
import config
import extractor
import preprocessor
import model as model_module
import reporter
from training_data import TRAINING_CORPUS
 
 

def train_model():
    texts  = [preprocessor.clean(text) for text, _ in TRAINING_CORPUS]
    labels = [label for _, label in TRAINING_CORPUS]
    pipeline = model_module.train(texts, labels)
    model_module.save(pipeline, config.MODEL_FILE)
    return pipeline
 
 
def run():
    print("=" * 62)
    print("  PDF Subject Classifier — Multinomial Naive Bayes")
    print("=" * 62)
 
    
    if config.MODEL_FILE.exists():
        print("\n[1/4] Loading saved model ...")
        pipeline = model_module.load(config.MODEL_FILE)
    else:
        print("\n[1/4] Training Multinomial Naive Bayes model ...")
        pipeline = train_model()
        print(f"      Model trained on {len(TRAINING_CORPUS)} documents "
              f"across {len(config.SUBJECTS)} subjects.")
    print("      ✓ Model ready")
 
    
    pdf_files = sorted(config.PATHS["pdfs"].glob("*.pdf"))
    print(f"\n[2/4] Found {len(pdf_files)} PDF(s) in '{config.PATHS['pdfs'].name}/'")
    if not pdf_files:
        print("      ⚠  No PDFs found. Add files to the pdfs/ folder and re-run.")
        return
 
    
    print(f"\n[3/4] Processing PDFs ...\n")
    print(f"  {'FILE':<42} {'SUBJECT':<22} {'CONF':>6}  STATUS")
    print(f"  {'─'*42} {'─'*22} {'─'*6}  {'─'*14}")
 
    records = []
 
    for pdf_path in pdf_files:
        
        result = extractor.extract(str(pdf_path))
 
        if result.status == "ok":
            # Preprocess
            clean_text = preprocessor.clean(result.text)
 
            # Classify
            subject, conf, all_scores = model_module.predict(pipeline, clean_text)
 
            # Console output
            conf_str = f"{conf:.1f}%"
            print(f"  ✓ {result.filename:<40} {subject:<22} {conf_str:>6}  {result.status}")
 
            # Build record
            records.append(reporter.make_record(
                filename       = result.filename,
                pages          = result.pages,
                subject        = subject,
                confidence_pct = conf,
                all_scores     = all_scores,
                status         = result.status,
                detail         = result.message,
                characters     = len(result.text),
            ))
 
        else:
            # Special case — cannot classify
            label_map = {
                "empty"    : "Empty PDF",
                "scanned"  : "Scanned (No Text)",
                "encrypted": "Encrypted",
                "corrupted": "Corrupted File",
                "error"    : "Error",
            }
            display = label_map.get(result.status, result.status)
            print(f"  ⚠ {result.filename:<40} {'—':<22} {'—':>6}  {display}")
 
            records.append(reporter.make_error_record(
                filename = result.filename,
                pages    = result.pages,
                status   = result.status,
                detail   = result.message,
            ))
 
    # Save CSV report 
    print(f"\n[4/4] Saving report ...")
    df      = reporter.build(records)
    csv_path = reporter.save(df)
 
    ok_df   = df[df["extraction_status"] == "ok"]
    print(f"\n{'─'*62}")
    print(f"  SUMMARY")
    print(f"{'─'*62}")
    print(f"  Total PDFs          : {len(records)}")
    print(f"  Successfully classified : {len(ok_df)}")
    if len(ok_df):
        print(f"  Average confidence  : {ok_df['confidence_pct'].mean():.1f}%")
        print(f"\n  Subject breakdown:")
        for subj, cnt in ok_df["predicted_subject"].value_counts().items():
            bar = "█" * cnt
            print(f"    {subj:<22} {bar} ({cnt})")
    print(f"\n  Report saved → {csv_path}")
    print(f"{'─'*62}\n")
 
 
if __name__ == "__main__":
    run()