import pytest
from src.controller.parser import Parser

# 1. Basic Functionality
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

# 2. Comment Handling (The crucial part)
def test_parse_comments(tmp_path):
    """
    Test that comments (#) are completely ignored.
    """
    p = tmp_path / "test_comments.txt"
    p.write_text("""
    fd 50 # This is a comment
    # This line is ONLY a comment
    rt 90 # Another comment
    """)
    
    parser = Parser()
    tokens = parser.parse(str(p))
    
    # Should only contain code, no '#' or comment text
    assert tokens == ["fd", "50", "rt", "90"]

# 3. Whitespace Handling
def test_parse_whitespace(tmp_path):
    """
    Test that tabs, newlines, and extra spaces are handled correctly.
    """
    p = tmp_path / "test_whitespace.txt"
    # Note the weird spacing and newlines below
    p.write_text("""
    fd    50
    
       rt 
    90
    """)
    
    parser = Parser()
    tokens = parser.parse(str(p))
    
    assert tokens == ["fd", "50", "rt", "90"]

# 4. Empty File Handling
def test_parse_empty_file(tmp_path):
    """
    Test that an empty file returns an empty list, not a crash.
    """
    p = tmp_path / "empty.txt"
    p.write_text("")
    
    parser = Parser()
    tokens = parser.parse(str(p))
    
    assert tokens == []

# 5. Missing File Handling
def test_parse_missing_file(capsys):
    """
    Test that a non-existent file prints an error but doesn't crash the program.
    """
    parser = Parser()
    
    # This file clearly doesn't exist
    tokens = parser.parse("non_existent_ghost_file.txt")
    
    # 1. Should return empty list (safe failure)
    assert tokens == []
    
    # 2. Verify it printed an error message (Optional, but good practice)
    captured = capsys.readouterr()
    assert "Error" in captured.out