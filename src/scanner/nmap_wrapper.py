'''
Nmap Scanner Wrapper
Executes Nmap scans and returns results
'''

import subprocess
import os
from typing import List, Optional

class NmapScanner:
    '''Wrapper for Nmap command-line tool'''
    
    def __init__(self):
        '''Initialize scanner'''
        self.nmap_path = 'nmap'
        self._check_nmap_installed()
    
    def _check_nmap_installed(self):
        '''Verify Nmap is installed'''
        try:
            result = subprocess.run(
                [self.nmap_path, '--version'],
                capture_output=True,
                text=True
            )
            if result.returncode != 0:
                raise Exception('Nmap not found')
        except FileNotFoundError:
            raise Exception('Nmap is not installed')
    
    def scan(self, target: str, arguments: str = '-sV') -> dict:
        '''
        Execute Nmap scan on target
        
        Args:
            target (str): Target IP or hostname
            arguments (str): Nmap arguments (default: -sV)
        
        Returns:
            dict: Scan results with stdout, stderr, returncode
        '''
        # Build command
        cmd = [self.nmap_path] + arguments.split() + [target]
        
        print(f'Executing: {" ".join(cmd)}')
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300  # 5 minutes max
            )
            
            return {
                'success': result.returncode == 0,
                'stdout': result.stdout,
                'stderr': result.stderr,
                'returncode': result.returncode,
                'target': target,
                'arguments': arguments
            }
        
        except subprocess.TimeoutExpired:
            return {
                'success': False,
                'error': 'Scan timeout (>5 minutes)',
                'target': target
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'target': target
            }
    
    def scan_to_xml(self, target: str, output_file: str, 
                    arguments: str = '-sV') -> dict:
        '''
        Execute scan and save output to XML file
        
        Args:
            target (str): Target IP or hostname
            output_file (str): Path to output XML file
            arguments (str): Nmap arguments
        
        Returns:
            dict: Scan results
        '''
        # Add XML output argument
        cmd = [self.nmap_path, '-oX', output_file] + \
              arguments.split() + [target]
        
        print(f'Executing: {" ".join(cmd)}')
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300
            )
            
            return {
                'success': result.returncode == 0,
                'output_file': output_file,
                'file_exists': os.path.exists(output_file),
                'stdout': result.stdout,
                'stderr': result.stderr,
                'target': target
            }
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'target': target
            }


# Main for testing
if __name__ == '__main__':
    scanner = NmapScanner()
    
    # Test 1: Basic scan
    print('\\n=== Test 1: Basic Scan ===')
    result = scanner.scan('scanme.nmap.org', '-sV -T4')
    print(f'Success: {result["success"]}')
    if result['success']:
        print(result['stdout'][:500])  # First 500 chars
    
    # Test 2: XML output
    print('\\n=== Test 2: XML Output ===')
    result = scanner.scan_to_xml(
        'scanme.nmap.org',
        'test_output.xml',
        '-F'  # Fast scan (top 100 ports)
    )
    print(f'Success: {result["success"]}')
    print(f'XML file exists: {result.get("file_exists", False)}')
