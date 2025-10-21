# src/scanner/scanner_config.py

class ScanConfig:
    '''Configuration for Nmap scans'''
    
    # Default scan arguments
    DEFAULT_ARGS = '-sV -T4'
    
    # Scan profiles
    PROFILES = {
        'quick': '-F -T4',  # Fast scan, top 100 ports
        'normal': '-sV -T4',  # Service detection
        'full': '-sV -sC -T4 -p-',  # Full scan, all ports
        'stealth': '-sS -T2',  # Stealth scan
    }
    
    # Timeouts
    SCAN_TIMEOUT = 300  # 5 minutes
    
    # Output
    XML_OUTPUT_DIR = 'scan_results/'
