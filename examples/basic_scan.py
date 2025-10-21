# examples/basic_scan.py

import sys
sys.path.append('..')

from src.scanner.nmap_wrapper import NmapScanner

def main():
    '''Example: basic Nmap scan'''
    
    # Initialize scanner
    scanner = NmapScanner()
    
    # Get target from user
    target = input('Enter target (IP or hostname): ')
    
    # Scan with service detection
    print(f'\\nScanning {target}...')
    result = scanner.scan(target, '-sV -T4')
    
    if result['success']:
        print('\\n=== Scan Results ===')
        print(result['stdout'])
        
        # Save to XML
        xml_file = f'{target.replace(".", "_")}_scan.xml'
        xml_result = scanner.scan_to_xml(target, xml_file, '-sV -T4')
        
        if xml_result['success']:
            print(f'\\nResults saved to {xml_file}')
    else:
        print('Scan failed!')
        if 'error' in result:
            print(f'Error: {result["error"]}')

if __name__ == '__main__':
    main()
