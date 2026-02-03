# PDF Translator CLI

Fast CLI tool for translating PDF documents from English to Korean using the DeepL API.

## Features

- 🚀 Fast launch time with lazy imports
- 📄 Preserves PDF layout during translation
- 🌐 Default: English → Korean translation
- 📊 Shows remaining API quota
- ⚡ Built with uv for fast dependency management

## Setup

1. Install dependencies:
```fish
uv venv
source .venv/bin/activate.fish
uv pip install deepl
```

2. Your DeepL API key is already set:
```fish
echo $DEEPL_API_KEY  # Verify it's set
```

If you need to set it in a new shell session:
```fish
set -x DEEPL_API_KEY "8e0d00ad-7c57-45ae-a698-1e3aa516f556:fx"
```

## Usage

Basic usage:
```fish
python3 translate.py input.pdf
# or use the wrapper:
./pdf-trans input.pdf
```

This creates `input_KO.pdf` in the same directory.

Specify custom output path:
```fish
python3 translate.py input.pdf output.pdf
```

## Requirements

- Python 3.9+
- DeepL API key (get one at https://www.deepl.com/pro-api)
- uv package manager

## How It Works

The tool uses DeepL's Document Translation API which:
1. Uploads your PDF to DeepL servers
2. Translates text while preserving layout
3. Downloads the translated PDF

Translation happens server-side, so the tool is fast and doesn't require heavy local processing.
