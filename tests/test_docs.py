from pathlib import Path


def test_operations_and_setup_docs_exist():
    assert Path("docs/ops.md").exists()
    assert "Setup and admin checklist" in Path("README.md").read_text()
