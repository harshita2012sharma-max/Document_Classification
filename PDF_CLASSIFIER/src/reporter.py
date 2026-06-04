 
import json
import pandas as pd
from pathlib import Path
from datetime import datetime
 
from config import OUTPUT_CSV, CONF_HIGH, CONF_MEDIUM
 
 
def _confidence_label(conf: float) -> str:
    if conf >= CONF_HIGH:
        return "High Confidence"
    if conf >= CONF_MEDIUM:
        return "Medium Confidence"
    if conf > 0:
        return "Low Confidence"
    return "N/A"
 
 
def build(records: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(records)
 
    ordered_cols = [
        "filename",
        "pages",
        "predicted_subject",
        "confidence_pct",
        "confidence_label",
        "2nd_subject",
        "2nd_conf_pct",
        "all_scores",
        "extraction_status",
        "extraction_detail",
        "characters_found",
    ]
    df = df.reindex(columns=ordered_cols)
    return df
 
 
def save(df: pd.DataFrame) -> Path:
    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
 
    
    with open(OUTPUT_CSV, "w", encoding="utf-8") as f:
        f.write(f"# PDF Subject Classification Report\n")
        f.write(f"# Generated   : {datetime.now().strftime('%Y-%m-%d  %H:%M:%S')}\n")
        f.write(f"# Model       : TF-IDF (trigrams, 20k features) + Multinomial Naive Bayes\n")
        f.write(f"# Total PDFs  : {len(df)}\n")
        classified = df[df["extraction_status"] == "ok"]
        f.write(f"# Classified  : {len(classified)}\n")
        if len(classified):
            f.write(f"# Avg Conf    : {classified['confidence_pct'].mean():.1f}%\n")
        f.write(f"#\n")
 
    df.to_csv(OUTPUT_CSV, mode="a", index=False, encoding="utf-8")
    return OUTPUT_CSV
 
 
def make_record(
    filename       : str,
    pages          : int,
    subject        : str,
    confidence_pct : float,
    all_scores     : dict,
    status         : str,
    detail         : str,
    characters     : int,
) -> dict:
    ranked = sorted(all_scores.items(), key=lambda x: x[1], reverse=True)
    second_subject = ranked[1][0] if len(ranked) > 1 else ""
    second_conf    = ranked[1][1] if len(ranked) > 1 else 0.0
 
    return {
        "filename"          : filename,
        "pages"             : pages,
        "predicted_subject" : subject,
        "confidence_pct"    : confidence_pct,
        "confidence_label"  : _confidence_label(confidence_pct),
        "2nd_subject"       : second_subject,
        "2nd_conf_pct"      : second_conf,
        "all_scores"        : json.dumps(all_scores, separators=(",", ":")),
        "extraction_status" : status,
        "extraction_detail" : detail,
        "characters_found"  : characters,
    }
 
 
def make_error_record(filename: str, pages: int, status: str, detail: str) -> dict:
    label_map = {
        "empty"    : "Empty PDF — no text content",
        "scanned"  : "Scanned Image PDF — no text layer (OCR needed)",
        "encrypted": "Encrypted PDF — password required",
        "corrupted": "Corrupted File — not a valid PDF",
        "error"    : "Processing Error",
    }
    return {
        "filename"          : filename,
        "pages"             : pages,
        "predicted_subject" : label_map.get(status, "Unknown"),
        "confidence_pct"    : 0.0,
        "confidence_label"  : "N/A",
        "2nd_subject"       : "",
        "2nd_conf_pct"      : 0.0,
        "all_scores"        : "{}",
        "extraction_status" : status,
        "extraction_detail" : detail,
        "characters_found"  : 0,
    }