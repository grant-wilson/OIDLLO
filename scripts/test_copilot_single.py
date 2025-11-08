#!/usr/bin/env python3
"""
Test script to debug Copilot CLI interaction with a single file.
"""

import subprocess
import tempfile
import os
from pathlib import Path

# Test with a simple markdown file
test_input = Path("docs-md/How to use this manual/Browsing.md")

print(f"Testing with file: {test_input}")
print("=" * 60)

# Read the content
with open(test_input, 'r', encoding='utf-8') as f:
    content = f.read()

print(f"Content length: {len(content)} characters")
print()

# Create a simple prompt
prompt = """Review and polish this markdown documentation. 

Please:
1. Fix any formatting issues
2. Ensure code examples use proper markdown code blocks with backticks
3. Improve readability
4. Keep all original content

Output ONLY the polished markdown, no explanations."""

full_prompt = f"{prompt}\n\n--- ORIGINAL MARKDOWN ---\n{content}\n--- END ORIGINAL MARKDOWN ---"

print("Writing prompt to temp file...")
# Write to temp file
with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as tmp_file:
    tmp_file.write(full_prompt)
    tmp_file_path = tmp_file.name

print(f"Temp file: {tmp_file_path}")
print()

try:
    print("Calling Copilot CLI...")
    print("Command: Get-Content <temp_file> | copilot")
    print()
    print("=" * 60)
    
    # Call copilot via PowerShell
    cmd = f'Get-Content "{tmp_file_path}" | copilot'
    
    print("Executing...")
    result = subprocess.run(
        ['powershell', '-NoProfile', '-Command', cmd],
        capture_output=True,
        text=True,
        timeout=120
    )
    
    print("=" * 60)
    print(f"\nReturn code: {result.returncode}")
    print(f"\nSTDOUT length: {len(result.stdout)} characters")
    print(f"STDERR length: {len(result.stderr)} characters")
    
    if result.stdout:
        print("\n--- STDOUT (first 500 chars) ---")
        print(result.stdout[:500])
    
    if result.stderr:
        print("\n--- STDERR (first 500 chars) ---")
        print(result.stderr[:500])
    
    # Save output to a file for inspection
    output_file = Path("test_output.md")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"# DEBUG OUTPUT\n\n")
        f.write(f"Return code: {result.returncode}\n\n")
        f.write(f"## STDOUT\n\n{result.stdout}\n\n")
        f.write(f"## STDERR\n\n{result.stderr}\n\n")
    
    print(f"\n\nFull output saved to: {output_file}")
    
finally:
    # Clean up temp file
    try:
        os.unlink(tmp_file_path)
        print(f"Cleaned up temp file")
    except:
        pass

print("\nTest complete!")
