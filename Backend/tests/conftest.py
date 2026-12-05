import os
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

# Ensure repo root is on sys.path whether pytest runs from repo root or Backend/
REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

# Ensure Backend.AI_Bot.src.config.get_llm() can initialize during import in CI
os.environ.setdefault("GROQ_API_KEY", "test-groq-key")

from Backend.main import app  # noqa: E402


@pytest.fixture(scope="module")
def client():
    """Return a FastAPI TestClient for the Backend app."""
    with TestClient(app) as test_client:
        yield test_client
