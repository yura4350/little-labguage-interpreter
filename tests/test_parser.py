import pytest
from src.logo.controller.parser import Parser


# Basic Functionality
def test_parse_simple_commands(tmp_path):
    """
    Test that a simple file is parsed into a flat list of tokens.
    """
    # Create a temporary file
    d = tmp_path / "subdir"
    d.mkdir()
    p = d / "test_simple.txt"

    # Write content to it
    p.write_text("fd 50 rt 90")

    # Run Parser
    parser = Parser()
    tokens = parser.parse(str(p))

    # Verify result
    assert tokens == ["fd", "50", "rt", "90"]


# Comment Handling
def test_parse_comments_ignored(tmp_path):
    """
    Test that comments (#) are completely ignored.
    """
    p = tmp_path / "test_comments.txt"
    p.write_text(
        """
    fd 50 # This is a comment
    # This line is ONLY a comment
    rt 90 # Another comment
    """
    )

    parser = Parser()
    tokens = parser.parse(str(p))

    # Should only contain code, no '#' or comment text
    assert tokens == ["fd", "50", "rt", "90"]


# Whitespace Handling
def test_parse_whitespace_ignored(tmp_path):
    """
    Test that tabs, newlines, and extra spaces are handled correctly.
    """
    p = tmp_path / "test_whitespace.txt"
    # Note the weird spacing and newlines below
    p.write_text(
        """
    fd    50
    
       rt 
    90
    """
    )

    parser = Parser()
    tokens = parser.parse(str(p))

    assert tokens == ["fd", "50", "rt", "90"]


# Empty File Handling
def test_parse_empty_file_(tmp_path):
    """
    Test that an empty file returns an empty list, not a crash.
    """
    p = tmp_path / "empty.txt"
    p.write_text("")

    parser = Parser()
    tokens = parser.parse(str(p))

    assert tokens == []


# Missing File Handling
def test_parse_missing_file(caplog):
    """
    Test that a non-existent file logs an error using the logging module.
    """
    parser = Parser()

    # Run the parser on a fake file
    tokens = parser.parse("non_existent_ghost_file.txt")

    # Verify it returned an empty list (safe failure)
    assert tokens == []

    # Verify the log message was captured
    # caplog.text contains all log messages generated during this test
    assert "Could not find file" in caplog.text

    assert any(record.levelname == "ERROR" for record in caplog.records)
