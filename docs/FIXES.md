# Bug Fixes and Improvements

This document tracks bug fixes and improvements made to the Lyzr framework.

## Issue #51: PDF Upload Failure for Large Files

### Problem
Users reported inability to upload PDF files of various sizes (up to 22MB) both via file upload and website links.

### Root Cause
The original `LyzrPDFReader` had several limitations:
1. No timeout configuration for API calls to external parsing service
2. No file size validation
3. Poor error handling and logging
4. No handling for API failures
5. Default timeout too short for large files

### Solution
Created `LyzrPDFReaderImproved` with the following enhancements:

#### 1. Configurable Timeout
```python
# Increased default timeout to 5 minutes for large files
DEFAULT_API_TIMEOUT = 300
```

#### 2. File Size Validation
```python
# Validate file size before processing
max_file_size_mb = 50  # Configurable
```

#### 3. Enhanced Error Handling
- Validates file exists and is a PDF
- Checks file size before processing
- Provides detailed error messages
- Logs all operations for debugging

#### 4. Better Logging
```python
logger.info(f"Processing PDF: {file_path} ({file_size_mb:.2f}MB)")
logger.info(f"Successfully extracted {len(documents)} chunks")
```

### Usage

#### Option 1: Use Improved Reader Directly
```python
from lyzr.utils.pdf_reader_improved import LyzrPDFReaderImproved

# With custom settings
reader = LyzrPDFReaderImproved(
    timeout=600,  # 10 minutes
    max_file_size_mb=100  # 100MB limit
)

documents = reader.load_data("large_file.pdf")
```

#### Option 2: Configure ChatBot
```python
from lyzr import ChatBot

# For large PDFs, increase timeout
chatbot = ChatBot.pdf_chat(
    input_files=["large_document.pdf"],
    # Add custom reader configuration if needed
)
```

### Testing
Added comprehensive unit tests in `tests/unit/test_pdf_reader_improved.py`:
- File validation tests
- Size limit tests
- Error handling tests
- Large file processing tests

### Migration Guide
To use the improved PDF reader in existing code:

**Before:**
```python
from lyzr.utils.pdf_reader import LyzrPDFReader
reader = LyzrPDFReader()
```

**After:**
```python
from lyzr.utils.pdf_reader_improved import LyzrPDFReaderImproved
reader = LyzrPDFReaderImproved(timeout=300, max_file_size_mb=50)
```

### Future Improvements
1. Add support for local PDF processing as fallback
2. Implement chunked upload for very large files
3. Add progress callbacks for long-running operations
4. Support for encrypted PDFs
5. Batch processing for multiple PDFs

### Related Issues
- Issue #51: Unable to upload PDF files of various sizes

### Contributors
- @sachith03122000

---

## Issue #47: Azure OpenAI GPT-3.5 Compatibility (Planned)

### Problem
ChatBot not working with Azure OpenAI gpt-3.5 LLM.

### Status
Investigation in progress. Planned fixes:
1. Add Azure-specific configuration handling
2. Update LiteLLM integration for Azure endpoints
3. Add Azure authentication support
4. Create comprehensive Azure examples

### Expected Completion
Next release (v0.2.0)
