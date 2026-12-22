"""Check the lab without an API key: every script imports, and Lesson 4 builds a vector store.

    pip install -r requirements.txt && python tests/smoke_test.py

A stand-in replaces the embedding model. Set REAL_EMBEDDINGS=1 to download and use the real one.
"""

import importlib.util
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
sys.path.insert(0, str(ROOT))
os.environ["OPENROUTER_API_KEY"] = "dummy"  # Lesson 1 builds its client on import; nothing is sent.
os.environ["LANGSMITH_TRACING"] = "false"


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


lessons = {p.name: load(p) for p in [*sorted(ROOT.glob("0*.py")), ROOT / "app.py"]}
print(f"imported {len(lessons)} scripts")

lesson4 = lessons["04_create_vectorstore.py"]
if not os.getenv("REAL_EMBEDDINGS"):
    from langchain_core.embeddings import DeterministicFakeEmbedding

    lesson4.HuggingFaceEmbeddings = lambda **kwargs: DeterministicFakeEmbedding(size=384)

with tempfile.TemporaryDirectory() as tmp:
    source = Path(tmp, "source")
    source.mkdir()
    for name in ("alpha", "beta"):
        (source / f"{name}.py").write_text(f"def {name}():\n    return 1\n")
    lesson4.SOURCE_CODE_PATH, lesson4.VECTORSTORE_PATH = str(source), str(Path(tmp, "store"))
    lesson4.main()
    built = {p.name for p in Path(tmp, "store").iterdir()}
    assert built == {"index.faiss", "index.pkl"}, built

print("SMOKE TEST PASSED")
