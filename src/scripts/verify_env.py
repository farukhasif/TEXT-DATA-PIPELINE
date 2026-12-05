import importlib
import sys

REQUIRED_MODULES = [
    "pandas",
    "sentence_transformers",
    "chromadb",
    "spacy",
    "langdetect",
    "pytest",
    "datasets",
    "pyarrow",
    "torch"
]

def main():
    missing = []

    for module in REQUIRED_MODULES:
        try:
            importlib.import_module(module)
            print(f"[OK] {module} installed")
        except ImportError:
            missing.append(module)
            print(f"[MISSING] {module}")

    if missing:
        print("Some packages are missing.")
        print("Install using: pip install -r requirements.txt")
        return 1

    print("Environment verification completed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
