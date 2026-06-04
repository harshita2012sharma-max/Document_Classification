import fitz   
from dataclasses import dataclass
  
@dataclass
class ExtractionResult:
    filename : str
    text     : str
    status   : str          
    pages    : int = 0
    message  : str = ""     
 
def extract(pdf_path: str) -> ExtractionResult:
    import os
    filename = os.path.basename(pdf_path)
 
    if not os.path.exists(pdf_path):
        return ExtractionResult(filename, "", "error",
                                message="File not found on disk")
 
    try:
        doc = fitz.open(pdf_path)
    except fitz.FileDataError:
        return ExtractionResult(filename, "", "corrupted",
                                message="File is damaged or not a valid PDF")
    except Exception as e:
        return ExtractionResult(filename, "", "error", message=str(e))
 
    if doc.is_encrypted:
        doc.close()
        return ExtractionResult(filename, "", "encrypted",
                                message="PDF is password-protected; cannot read text")
 
    #  Extract text page by page 
    total_pages = len(doc)
    raw_text = ""
    for page in doc:
        raw_text += page.get_text()
    doc.close()
 
    clean = raw_text.strip()

    # Special case
 
    if total_pages == 0 or len(clean) == 0:
        return ExtractionResult(filename, "", "empty", total_pages,
                                message="PDF has no pages or all pages are blank")
 
    #  Scanned image PDF 
    if len(clean) < 50:
        return ExtractionResult(filename, clean, "scanned", total_pages,
                                message="PDF appears to be a scanned image — very little text found")
 
    return ExtractionResult(filename, clean, "ok", total_pages,
                            message=f"Extracted {len(clean):,} characters from {total_pages} page(s)")
 