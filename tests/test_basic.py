"""Basic tests for smart-refactor."""

from smart_refactor.scanner import CodeScanner
from smart_refactor.analyzer import CodeAnalyzer, AnalysisResult


def test_scanner_discovers_files(tmp_path):
    """Scanner should find .py files and skip __pycache__."""
    (tmp_path / "main.py").write_text("print('hello')")
    (tmp_path / "__pycache__").mkdir()
    (tmp_path / "__pycache__" / "cached.py").write_text("")
    scanner = CodeScanner(str(tmp_path))
    files = scanner.discover_files()
    assert len(files) == 1
    assert files[0].name == "main.py"


def test_analysis_result_default_score():
    """AnalysisResult should default to score 100."""
    result = AnalysisResult(file_path="test.py")
    assert result.score == 100
    assert result.issues == []
