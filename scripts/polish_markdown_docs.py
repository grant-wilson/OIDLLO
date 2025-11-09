#!/usr/bin/env python3
"""
Polish Omnis Language Documentation Markdown Files

This script processes raw markdown documentation for the Omnis programming language,
using GitHub Copilot CLI in programmatic mode to review and polish each file.

The script:
1. Recursively processes all markdown files in docs-md/
2. Uses Copilot CLI to review and improve each file
3. Ensures consistent structure for similar document types (commands, functions, attributes)
4. Wraps all code examples in proper markdown code blocks
5. Outputs polished documentation to docs/
"""

import os
import subprocess
import json
import sys
from pathlib import Path
from typing import Dict, List, Optional
import shutil
import platform
import tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed
import threading
import argparse


class DocumentationPolisher:
    """Handles the polishing of Omnis documentation using Copilot CLI."""
    
    def __init__(self, input_dir: str, output_dir: str, max_workers: int = 4):
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.max_workers = max_workers
        self.stats = {
            'processed': 0,
            'failed': 0,
            'skipped': 0,
            'already_exists': 0
        }
        self.stats_lock = threading.Lock()
        self.print_lock = threading.Lock()
        
        # Document type templates for consistent structure
        self.prompts = {
            'command': self._get_command_prompt(),
            'function': self._get_function_prompt(),
            'attribute': self._get_attribute_prompt(),
            'constant': self._get_constant_prompt(),
            'general': self._get_general_prompt()
        }
    
    def _get_command_prompt(self) -> str:
        """Get the prompt template for command documentation."""
        return """Review and polish this Omnis command documentation. Apply the following improvements:

1. **Structure**: Use this consistent structure (adapt as needed based on content present):
   - Title (# Command Name)
   - Brief description paragraph
   - **Platform:** All | Windows | macOS | Linux
   - **Parameters:** List of parameters (if applicable)
   - **Reversible:** YES | NO
   - **Flag affected:** YES | NO
   - **Syntax:** (use code block)
   - Detailed description paragraphs
   - Examples section with code blocks (if examples exist in input)
   - "See also" references (if present in input)

2. **Code Formatting**: 
   - Wrap ALL Omnis code examples in ```omnis code blocks
   - Use inline backticks for command names, field names, variables in text
   - Format the Syntax section as a code block

3. **Critical Rules**:
   - DO NOT invent or create new syntax examples that are not in the input
   - DO NOT add example code that is not already present in the original
   - Only format and reorganize existing content
   - Preserve ALL technical details, examples, and information from the original
   - If the input has no examples section, do not create one

4. **Clarity**:
   - Improve readability and flow
   - Fix grammatical issues
   - Use consistent terminology
   - Use proper markdown headers

You have access to the read_file tool if you need to check referenced files for context.

Output ONLY the polished markdown, no explanations or meta-commentary."""

    def _get_function_prompt(self) -> str:
        """Get the prompt template for function documentation."""
        return """Review and polish this Omnis function documentation. Apply the following improvements:

1. **Structure**: Use this consistent structure (adapt based on content):
   - Title (# Function Category or Function Name)
   - Brief overview paragraph
   - List of functions in category (if multiple, e.g., "asc() len() cap()...")
   - For each function:
     - Function heading (## or ### depending on level)
     - **Syntax:** (use code block)
     - Description paragraph(s)
     - Examples (use code blocks, only if present in input)
     - Notes (if present in input)

2. **Code Formatting**: 
   - Wrap ALL Omnis function syntax and examples in ```omnis code blocks
   - Use inline backticks for function names, parameters in text
   - Format function signatures consistently in code blocks

3. **Critical Rules**:
   - DO NOT invent or create new function examples that are not in the input
   - DO NOT add example code or syntax that is not already present
   - Only format and reorganize existing content
   - Preserve ALL technical details, examples, return values, and information
   - If a function has no examples in the input, do not create examples

4. **Clarity**:
   - Improve readability and flow
   - Fix grammatical issues
   - Use consistent terminology
   - Use proper markdown headers

You have access to the read_file tool if you need to check referenced files for context.

Output ONLY the polished markdown, no explanations or meta-commentary."""

    def _get_attribute_prompt(self) -> str:
        """Get the prompt template for attribute documentation."""
        return """Review and polish this Omnis attribute documentation. Apply the following improvements:

1. **Structure**: Use this consistent structure (adapt based on content):
   - Title (# Attribute Name)
   - **Notation** section (if present, use code block for notation syntax)
   - Brief description paragraph
   - Attribute table or list showing:
     - Attribute name (in code formatting)
     - Can assign (YES/NO)
     - Description
   - Detailed description paragraphs
   - Examples section (only if examples exist in input)
   - Notes or remarks (if present in input)

2. **Code Formatting**: 
   - Wrap ALL Omnis notation and examples in ```omnis code blocks
   - Use inline backticks for attribute names ($root, $lvars, etc.) in text
   - Format attribute tables with consistent columns
   - Format the Notation section as a code block

3. **Critical Rules**:
   - DO NOT invent or create new examples that are not in the input
   - DO NOT add code snippets or attribute descriptions not already present
   - Only format and reorganize existing content
   - Preserve ALL technical details, attribute lists, and information
   - If there are no examples in the input, do not create examples

4. **Clarity**:
   - Improve readability and flow
   - Fix grammatical issues
   - Use consistent terminology
   - Use proper markdown headers and table formatting

You have access to the read_file tool if you need to check referenced files for context.

Output ONLY the polished markdown, no explanations or meta-commentary."""

    def _get_constant_prompt(self) -> str:
        """Get the prompt template for constant documentation."""
        return """Review and polish this Omnis constants documentation. Apply the following improvements:

1. **Structure**: Use this consistent structure (adapt based on content):
   - Title (# Constant Category)
   - Brief description paragraph (if present)
   - Constant definitions list or table:
     - Constant name (in code formatting, e.g., `kFalse`, `kTrue`)
     - Value (if specified in input)
     - Description
   - Usage notes or examples (only if present in input)

2. **Code Formatting**: 
   - Use inline backticks for all constant names (e.g., `kFalse`, `kButtonOK`)
   - Wrap any Omnis code examples in ```omnis code blocks
   - Format constant lists/tables consistently

3. **Critical Rules**:
   - DO NOT invent or create new constants that are not in the input
   - DO NOT add usage examples or code that is not already present
   - Only format and reorganize existing content
   - Preserve ALL constant names, values, and descriptions exactly
   - If there are no usage examples in the input, do not create examples

4. **Clarity**:
   - Improve readability and flow
   - Fix grammatical issues
   - Use consistent formatting for constant names
   - Use proper markdown headers

You have access to the read_file tool if you need to check referenced files for context.

Output ONLY the polished markdown, no explanations or meta-commentary."""

    def _get_general_prompt(self) -> str:
        """Get the prompt template for general documentation."""
        return """Review and polish this Omnis documentation. Apply the following improvements:

1. **Structure**: 
   - Use clear hierarchical headers (# ## ###)
   - Organize content logically based on what's present in the input
   - Maintain the original section structure and flow

2. **Code Formatting**: 
   - Wrap ALL Omnis code examples in ```omnis code blocks
   - Use inline backticks for keywords, commands, field names, variables in text
   - Ensure all syntax examples are properly formatted in code blocks

3. **Critical Rules**:
   - DO NOT invent or create new examples that are not in the input
   - DO NOT add code snippets or content not already present
   - Only format and reorganize existing content
   - Preserve ALL technical details, examples, and information from the original
   - If there are no code examples in the input, do not create examples

4. **Clarity**:
   - Improve readability and flow
   - Fix grammatical issues
   - Use consistent terminology
   - Use proper markdown formatting throughout

You have access to the read_file tool if you need to check referenced files for context.

Output ONLY the polished markdown, no explanations or meta-commentary."""

    def _detect_document_type(self, file_path: Path) -> str:
        """Detect the type of document based on its path."""
        path_parts = file_path.parts
        
        if 'Commands' in path_parts:
            return 'command'
        elif 'Functions' in path_parts:
            return 'function'
        elif 'Attributes' in path_parts:
            return 'attribute'
        elif 'Constants' in path_parts:
            return 'constant'
        else:
            return 'general'
    
    def _call_copilot_cli(self, content: str, prompt: str) -> Optional[str]:
        """
        Call GitHub Copilot CLI in programmatic mode to polish the content.
        
        Args:
            content: The original markdown content
            prompt: The prompt to guide the polishing
            
        Returns:
            Polished markdown content or None if failed
        """
        try:
            # Construct the full prompt
            full_prompt = f"{prompt}\n\n--- ORIGINAL MARKDOWN ---\n{content}\n--- END ORIGINAL MARKDOWN ---"
            
            # Write prompt to a temporary file to avoid command line length/escaping issues
            with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as tmp_file:
                tmp_file.write(full_prompt)
                tmp_file_path = tmp_file.name
            
            try:
                # Call copilot CLI in programmatic mode with tool access enabled
                # On Windows, copilot is a .ps1 script, so we need to use PowerShell
                if platform.system() == 'Windows':
                    cmd = f'Get-Content "{tmp_file_path}" | copilot --allow-tool read_file --allow-tool write'
                    result = subprocess.run(
                        ['powershell', '-NoProfile', '-Command', cmd],
                        capture_output=True,
                        text=True,
                        timeout=120
                    )
                else:
                    # On Unix-like systems
                    result = subprocess.run(
                        ['copilot', '--allow-tool', 'read_file', '--allow-tool', 'write'],
                        input=full_prompt,
                        capture_output=True,
                        text=True,
                        timeout=120
                    )
                
                if result.returncode != 0:
                    print(f"  ⚠ Copilot CLI error: {result.stderr}")
                    return None
                
                # Parse the output to extract the polished markdown
                output = result.stdout.strip()
                
                # The output should contain the polished markdown
                return output
            finally:
                # Clean up temporary file
                try:
                    os.unlink(tmp_file_path)
                except:
                    pass
            
        except subprocess.TimeoutExpired:
            print("  ⚠ Timeout waiting for Copilot CLI")
            return None
        except FileNotFoundError as e:
            print(f"  ⚠ Copilot CLI not found: {e}")
            print("  See: https://docs.github.com/en/copilot/how-tos/set-up/install-copilot-cli")
            sys.exit(1)
        except Exception as e:
            print(f"  ⚠ Error calling Copilot CLI: {e}")
            return None
    
    def _process_file(self, file_path: Path) -> bool:
        """
        Process a single markdown file.
        
        Args:
            file_path: Path to the markdown file
            
        Returns:
            True if successful, False otherwise
        """
        # Calculate relative path and output path
        rel_path = file_path.relative_to(self.input_dir)
        output_path = self.output_dir / rel_path
        
        # Thread-safe printing helper
        def print_msg(msg: str):
            with self.print_lock:
                print(msg)
        
        # Check if output already exists
        if output_path.exists():
            print_msg(f"  ⊙ Already exists, skipping")
            with self.stats_lock:
                self.stats['already_exists'] += 1
            return True
        
        # Create output directory if needed
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Read the original content
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            print_msg(f"  ✗ Failed to read file: {e}")
            with self.stats_lock:
                self.stats['failed'] += 1
            return False
        
        # Skip if empty or very short
        if len(content.strip()) < 50:
            print_msg(f"  ⊘ Skipping (too short)")
            shutil.copy2(file_path, output_path)
            with self.stats_lock:
                self.stats['skipped'] += 1
            return True
        
        # Detect document type and get appropriate prompt
        doc_type = self._detect_document_type(file_path)
        prompt = self.prompts[doc_type]
        
        print_msg(f"  Processing as '{doc_type}' type...")
        
        # Call Copilot CLI to polish
        polished_content = self._call_copilot_cli(content, prompt)
        
        if polished_content is None:
            print_msg(f"  ✗ Failed to polish, copying original")
            shutil.copy2(file_path, output_path)
            with self.stats_lock:
                self.stats['failed'] += 1
            return False
        
        # Write the polished content
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(polished_content)
            print_msg(f"  ✓ Polished successfully")
            with self.stats_lock:
                self.stats['processed'] += 1
            return True
        except Exception as e:
            print_msg(f"  ✗ Failed to write output: {e}")
            with self.stats_lock:
                self.stats['failed'] += 1
            return False
    
    def process_all(self) -> Dict[str, int]:
        """
        Process all markdown files in the input directory.
        
        Returns:
            Statistics dictionary
        """
        print(f"Starting documentation polishing...")
        print(f"Input:  {self.input_dir}")
        print(f"Output: {self.output_dir}")
        print(f"Parallel workers: {self.max_workers}")
        print()
        
        # Find all markdown files
        md_files = list(self.input_dir.rglob('*.md'))
        total_files = len(md_files)
        
        print(f"Found {total_files} markdown files to process\n")
        
        # Process files in parallel
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # Submit all tasks
            future_to_file = {
                executor.submit(self._process_file_with_header, file_path, idx, total_files): file_path
                for idx, file_path in enumerate(md_files, 1)
            }
            
            # Wait for completion
            for future in as_completed(future_to_file):
                file_path = future_to_file[future]
                try:
                    future.result()
                except Exception as e:
                    with self.print_lock:
                        rel_path = file_path.relative_to(self.input_dir)
                        print(f"Error processing {rel_path}: {e}")
                        print()
        
        # Print summary
        print("=" * 60)
        print("SUMMARY")
        print("=" * 60)
        print(f"Total files:           {total_files}")
        print(f"Successfully polished: {self.stats['processed']}")
        print(f"Already exists:        {self.stats['already_exists']}")
        print(f"Skipped (too short):   {self.stats['skipped']}")
        print(f"Failed:                {self.stats['failed']}")
        print()
        
        return self.stats
    
    def _process_file_with_header(self, file_path: Path, idx: int, total: int) -> bool:
        """
        Process a file with a header indicating progress.
        
        Args:
            file_path: Path to the file
            idx: Current file index (1-based)
            total: Total number of files
            
        Returns:
            True if successful, False otherwise
        """
        rel_path = file_path.relative_to(self.input_dir)
        
        with self.print_lock:
            print(f"[{idx}/{total}] {rel_path}")
        
        result = self._process_file(file_path)
        
        with self.print_lock:
            print()  # Blank line after each file
        
        return result


def main():
    """Main entry point."""
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description='Polish Omnis Language Documentation Markdown Files using GitHub Copilot CLI'
    )
    parser.add_argument(
        '--workers',
        type=int,
        default=4,
        help='Number of parallel workers (default: 4)'
    )
    args = parser.parse_args()
    
    # Validate workers
    if args.workers < 1:
        print("Error: Number of workers must be at least 1")
        sys.exit(1)
    
    # Get script directory
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    
    # Define paths
    input_dir = project_root / 'docs-md'
    output_dir = project_root / 'docs'
    
    # Check if input directory exists
    if not input_dir.exists():
        print(f"Error: Input directory not found: {input_dir}")
        sys.exit(1)
    
    # Check if copilot CLI is available
    try:
        if platform.system() == 'Windows':
            result = subprocess.run(
                ['powershell', '-NoProfile', '-Command', 'copilot --version'],
                capture_output=True,
                text=True
            )
        else:
            result = subprocess.run(
                ['copilot', '--version'],
                capture_output=True,
                text=True
            )
        
        if result.returncode != 0:
            print("Error: GitHub Copilot CLI not responding correctly.")
            print("Please install it: https://docs.github.com/en/copilot/how-tos/set-up/install-copilot-cli")
            sys.exit(1)
        else:
            version_info = result.stdout.strip() if result.stdout else result.stderr.strip()
            print(f"Using Copilot CLI: {version_info}")
            print()
    except FileNotFoundError:
        print("Error: PowerShell or Copilot CLI not found.")
        print("Please install Copilot CLI: https://docs.github.com/en/copilot/how-tos/set-up/install-copilot-cli")
        sys.exit(1)
    
    # Create polisher and process
    polisher = DocumentationPolisher(str(input_dir), str(output_dir), max_workers=args.workers)
    stats = polisher.process_all()
    
    # Exit with appropriate code
    if stats['failed'] > 0:
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == '__main__':
    main()
