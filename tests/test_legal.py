from pathlib import Path


def test_legal_documents_exist():
    assert Path("docs/terms.md").exists()
    assert Path("docs/privacy.md").exists()
