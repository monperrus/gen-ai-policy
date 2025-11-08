import subprocess
import os
from pathlib import Path
from urllib.parse import urlparse
from curl_cffi import requests


def sanitize_filename(url):
    """Convert URL to a safe filename."""
    parsed = urlparse(url)
    # Use domain + path, replace special chars
    filename = parsed.netloc + parsed.path
    filename = filename.replace('/', '_').replace(':', '_').replace('?', '_')
    # Remove trailing underscores and add .html extension
    filename = filename.strip('_')[:100] + '.html'
    return filename

def convert_urls_to_html(urls_file='urls.txt', output_dir='sources'):
    """Read URLs from file."""
    
    # Create output directory if it doesn't exist
    Path(output_dir).mkdir(parents=True, exist_ok=True)
        
    # Read URLs from file
    try:
        with open(urls_file, 'r') as f:
            urls = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: {urls_file} not found")
        return
    
    if not urls:
        print(f"No URLs found in {urls_file}")
        return
    
    print(f"Found {len(urls)} URLs to convert")
    
    # Convert each URL to HTML
    for i, url in enumerate(urls, 1):
        filename = sanitize_filename(url)
        output_path = os.path.join(output_dir, filename)
        
        print(f"\n[{i}/{len(urls)}] Converting: {url}")
        print(f"  Output: {output_path}")
        
        try:
            # Download with requests
            response = requests.get(url, timeout=60, impersonate="chrome")
            response.raise_for_status()
            
            # Save raw content
            with open(output_path, 'wb') as f:
                f.write(response.content)
            
            print(f"  ✓ Downloaded")
            
            
                
        except subprocess.TimeoutExpired:
            print(f"  ✗ Timeout (>60s)")
        except Exception as e:
            print(f"  ✗ Error: {e}")
    
    print(f"\nDone! HTMLs saved in '{output_dir}/' folder")

if __name__ == "__main__":
    convert_urls_to_html()