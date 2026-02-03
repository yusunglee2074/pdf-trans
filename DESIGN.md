# [Proposal] PDF English-Korean Automatic Translation CLI Tool (DeepL-based)

## 1. Project Overview
*   **Project Name:** `pdf-translator-cli` (provisional)
*   **Purpose:** To build a tool where a user inputs a PDF file in the terminal, and it translates English to Korean while maintaining the layout via the DeepL API and saves the resulting file.
*   **Key Technologies:** Python, `deepl-python` library.

## 2. Core Functional Requirements
1.  **PDF Translation:** Read a local PDF file, send it to the DeepL server, and download the translated PDF.
2.  **Language Auto-configuration:** Fix or set default source language to English (EN) and target language to Korean (KO).
3.  **Progress Status Display:** Notify the user of the translation process status (Upload -> Translating -> Download).
4.  **API Key Management:** Authenticate the DeepL API key via environment variables or a configuration file.

## 3. Library Utilization Plan (deepl-python)
This project centrally utilizes the **"Document Translation"** feature of the library.

### 3.1. Environment Setup
```python
import deepl
auth_key = "YOUR_DEEPL_API_KEY"  # User's API key
translator = deepl.Translator(auth_key)
```

### 3.2. Core Logic (Document Translation)
DeepL's `translate_document_from_filepath` function is highly suitable for CLI implementation as it automatically handles the **Upload -> Wait -> Download** process internally.

```python
# Usage Example Code
try:
    translator.translate_document_from_filepath(
        input_path="input.pdf",
        output_path="output_ko.pdf",
        source_lang="EN",
        target_lang="KO"
    )
except deepl.DocumentTranslationException as error:
    # Error handling during document translation (e.g., file format mismatch, etc.)
    print(f"Error: {error}")
```

## 4. Program Operation Scenario (Workflow)
1.  **Input Phase:**
    *   User enters command in terminal: `python translate.py input.pdf`
2.  **Validation Phase:**
    *   Check if the input file exists.
    *   Verify if the DeepL API key is valid.
3.  **Translation Phase:**
    *   Transmit PDF via the `deepl-python` library.
    *   DeepL server performs text translation while maintaining the PDF layout.
4.  **Output Phase:**
    *   Once translation is complete, save as `[filename]_KO.pdf` in the current directory.
    *   Display completion message.

## 5. Exception Handling Items
*   **API Usage Exceeded:** Recommended to add a feature to check the remaining quota before translation by calling the `get_usage()` function.
*   **File Size Limit:** Check and provide guidance on DeepL API's PDF capacity limits (based on the free plan).
*   **Network Error:** Exception handling for cases where the connection is lost during translation.

## 6. Future Scalability
*   **Multi-language Support:** Expand to allow translation into languages other than Korean by adding a `--target` argument.
*   **Batch Directory Translation:** Feature to translate all PDFs within a specific folder at once.
*   **Configuration File Support:** API key management via `.env` files.

---

You may begin coding based on this proposal. First, issue an API Key from your DeepL account, then functionalize the code in **Section 3.2** above to accept CLI arguments (utilizing libraries like `argparse`)!
