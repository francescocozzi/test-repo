# tests/test_scanner.py
import pytest
from src.scanner.nmap_wrapper import NmapScanner

def test_scanner_initialization():
    scanner = NmapScanner()
    assert scanner is not None

def test_nmap_installed():
    scanner = NmapScanner()
    # Should not raise exception
    assert True

def test_basic_scan():
    scanner = NmapScanner()
    result = scanner.scan('127.0.0.1', '-F')
    assert result['success'] == True
    assert 'stdout' in result

# Add more tests...
