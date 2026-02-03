# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A CLI tool for translating PDF documents from English to Korean using the DeepL API. The tool preserves PDF layout during translation and is optimized for fast launch times and responsive user experience.

**Default Configuration:**
- Source language: English (EN)
- Target language: Korean (KO)
- Package manager: uv (for fast dependency resolution and installation)

## Development Setup

This project uses **uv** for Python package management:

```bash
# Install dependencies
uv pip install deepl-python

# Run the CLI tool (once implemented)
uv run python translate.py input.pdf
```

## Architecture

### Core Design Pattern
The tool is a thin wrapper around DeepL's Document Translation API:

1. **Input validation** - Check file existence and API key
2. **API interaction** - Use `translator.translate_document_from_filepath()` which handles:
   - Upload to DeepL server
   - Translation with layout preservation
   - Download of translated PDF
3. **Output** - Save as `[filename]_KO.pdf`

### Key Implementation Details

**API Client Initialization:**
```python
import deepl
translator = deepl.Translator(auth_key)
```

**Document Translation:**
The `translate_document_from_filepath()` method is preferred because it:
- Handles the entire upload/wait/download cycle internally
- Preserves PDF layout automatically
- Provides built-in progress tracking

**API Key Management:**
- Load from environment variables or `.env` file
- Never commit API keys to version control

### Error Handling Requirements

1. **API Usage Limits:** Check remaining quota with `translator.get_usage()` before translation
2. **File Size Limits:** Validate against DeepL's PDF size restrictions
3. **Network Errors:** Handle connection failures during translation
4. **File Format Errors:** Catch `deepl.DocumentTranslationException`

## Performance Considerations

**Fast Launch Time:**
- Minimize import overhead
- Lazy-load dependencies where possible
- Use uv for faster package resolution

**Responsive UX:**
- Display progress status during translation (Upload → Translating → Download)
- Provide clear error messages with actionable guidance

## Testing

When implementing tests:
```bash
# Run tests with uv
uv run pytest tests/

# Run specific test file
uv run pytest tests/test_translation.py
```

## Future Extensibility

The design supports these planned features:
- Multi-language support via `--target` argument
- Batch translation of directory contents
- Configuration file support for user preferences
