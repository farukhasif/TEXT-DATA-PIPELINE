import importlib

REQUIRED_MODULES = [
    "pandas",
    "sentence_transformers",
    "chromadb",
    "spacy",
    "langdetect",
    "pytest",
    "datasets",
    "pyarrow",
]


def main():
    failed = []

    for module in REQUIRED_MODULES:
        try:
            importlib.import_module(module)
            print(f"[OK] {module}")
        except ImportError as exc:
            failed.append(module)
            print(f"[MISSING] {module}: {exc}")

    try:
        import torch
        if torch.cuda.is_available():
            print("GPU:", torch.cuda.get_device_name(0))
        else:
            print("CUDA GPU not available; CPU detected.")
    except ImportError:
        print("PyTorch not installed.")

    if failed:
        raise SystemExit("Please install missing requirements.")

    print("Environment verification completed.")


if __name__ == "__main__":
    main()
