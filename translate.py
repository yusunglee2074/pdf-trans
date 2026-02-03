#!/usr/bin/env python3
"""Fast PDF translation CLI using DeepL API."""

import argparse
import os
import sys
import time
from pathlib import Path


def main():
    """Main entry point for PDF translation CLI."""
    # Parse arguments
    parser = argparse.ArgumentParser(
        description="Translate PDF documents from English to Korean using DeepL API",
        prog="pdf-trans",
    )
    parser.add_argument("input", nargs="?", help="Input PDF file path")
    parser.add_argument(
        "output", nargs="?", help="Output PDF file path (default: <input>_KO.pdf)"
    )
    parser.add_argument(
        "-c",
        "--check-usage",
        action="store_true",
        help="Check API usage quota and exit",
    )

    args = parser.parse_args()

    # Handle check-usage flag
    if args.check_usage:
        check_api_usage()
        return

    # Validate input argument
    if not args.input:
        parser.print_usage(sys.stderr)
        print("Error: input file is required", file=sys.stderr)
        sys.exit(1)

    input_path = args.input

    # Determine output path
    if args.output:
        output_path = args.output
    else:
        # Default: add _KO suffix before extension
        input_file = Path(input_path)
        output_path = str(input_file.with_stem(f"{input_file.stem}_KO"))

    # Validate input file exists
    if not os.path.isfile(input_path):
        print(f"Error: Input file '{input_path}' not found", file=sys.stderr)
        sys.exit(1)

    # Translate the document
    translate_document(input_path, output_path)


def check_api_usage():
    """Check and display DeepL API usage quota."""
    # Lazy import for faster startup
    try:
        import deepl
    except ImportError:
        print("Error: deepl package not installed", file=sys.stderr)
        print("Install with: uv pip install deepl", file=sys.stderr)
        sys.exit(1)

    # Get API key
    api_key = os.getenv("DEEPL_API_KEY")
    if not api_key:
        print("Error: DEEPL_API_KEY environment variable not set", file=sys.stderr)
        print(
            "Set it with: set -x DEEPL_API_KEY 'your-api-key' (fish)", file=sys.stderr
        )
        sys.exit(1)

    # Initialize translator
    try:
        translator = deepl.Translator(api_key)
    except deepl.AuthorizationException:
        print("Error: Invalid DeepL API key", file=sys.stderr)
        sys.exit(1)

    # Get and display usage
    try:
        usage = translator.get_usage()

        print("DeepL API Usage:")
        print("-" * 40)

        # Character usage
        if usage.character:
            if usage.character.limit:
                used = usage.character.count
                limit = usage.character.limit
                remaining = limit - used
                percentage = (used / limit) * 100
                print(f"Characters: {used:,} / {limit:,} ({percentage:.1f}% used)")
                print(f"  Remaining: {remaining:,}")
            else:
                print(f"Characters: {usage.character.count:,} (unlimited)")

        # Document usage
        if usage.document:
            if usage.document.limit:
                used = usage.document.count
                limit = usage.document.limit
                remaining = limit - used
                percentage = (used / limit) * 100
                print(f"Documents: {used:,} / {limit:,} ({percentage:.1f}% used)")
                print(f"  Remaining: {remaining:,}")
            elif usage.document.count is not None:
                print(f"Documents: {usage.document.count:,} (unlimited)")
            else:
                print("Documents: Not available for this account type")

        # Warn if limits reached
        if usage.any_limit_reached:
            print("\n⚠️  Warning: API usage limit reached!")

    except Exception as e:
        print(f"Error checking usage: {e}", file=sys.stderr)
        sys.exit(1)


def translate_document(input_path, output_path):
    """Translate a PDF document with progress tracking."""
    # Lazy import for faster startup
    try:
        import deepl
    except ImportError:
        print("Error: deepl package not installed", file=sys.stderr)
        print("Install with: uv pip install deepl", file=sys.stderr)
        sys.exit(1)

    # Get API key
    api_key = os.getenv("DEEPL_API_KEY")
    if not api_key:
        print("Error: DEEPL_API_KEY environment variable not set", file=sys.stderr)
        print(
            "Set it with: set -x DEEPL_API_KEY 'your-api-key' (fish)", file=sys.stderr
        )
        sys.exit(1)

    # Initialize translator
    try:
        translator = deepl.Translator(api_key)
    except deepl.AuthorizationException:
        print("Error: Invalid DeepL API key", file=sys.stderr)
        sys.exit(1)

    # Check usage quota
    try:
        usage = translator.get_usage()
        if usage.any_limit_reached:
            print("Error: DeepL API usage limit reached", file=sys.stderr)
            sys.exit(1)

        # Show usage info for document translation
        if usage.document and usage.document.limit:
            remaining = usage.document.limit - usage.document.count
            print(f"Document quota: {remaining:,} remaining")
    except Exception as e:
        print(f"Warning: Could not check usage quota: {e}", file=sys.stderr)

    # Start translation
    print(f"Translating: {input_path}")
    print(f"Output: {output_path}")
    print("Status: Uploading...")

    try:
        # Upload document
        with open(input_path, "rb") as input_file:
            handle = translator.translate_document_upload(
                input_file, source_lang="EN", target_lang="KO"
            )

        print("Status: Uploaded ✓")

        # Poll for translation status
        while True:
            status = translator.translate_document_get_status(handle)

            if status.status == deepl.DocumentStatus.Status.DONE:
                print("Status: Translation complete ✓")
                break
            elif status.status == deepl.DocumentStatus.Status.ERROR:
                print(
                    f"Error: Translation failed - {status.error_message}",
                    file=sys.stderr,
                )
                sys.exit(1)
            elif status.status == deepl.DocumentStatus.Status.TRANSLATING:
                if status.seconds_remaining:
                    print(
                        f"Status: Translating... (estimated {status.seconds_remaining}s remaining)"
                    )
                else:
                    print("Status: Translating...")
            elif status.status == deepl.DocumentStatus.Status.QUEUED:
                print("Status: Queued...")

            # Wait before next poll
            time.sleep(2)

        # Download translated document
        print("Status: Downloading...")
        with open(output_path, "wb") as output_file:
            translator.translate_document_download(handle, output_file)

        print("Status: Complete ✓")
        print(f"Translated PDF saved to: {output_path}")

    except deepl.DocumentTranslationException as e:
        print(f"Error during translation: {e}", file=sys.stderr)
        sys.exit(1)
    except deepl.DeepLException as e:
        print(f"DeepL API error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(1)
