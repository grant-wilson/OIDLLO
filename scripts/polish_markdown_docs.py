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


class DocumentationPolisher:
    """Handles the polishing of Omnis documentation using Copilot CLI."""
    
    def __init__(self, input_dir: str, output_dir: str):
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.stats = {
            'processed': 0,
            'failed': 0,
            'skipped': 0
        }
        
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

1. **Structure**: Use this consistent structure:
   - Title (# Command Name)
   - Brief description paragraph
   - ## Syntax section with code block
   - ## Parameters section (if applicable)
   - ## Description section with detailed explanation
   - ## Platform/Reversible/Flag information (formatted as table or list)
   - ## Examples section with properly formatted code blocks
   - ## Notes or Remarks (if applicable)

2. **Code Formatting**: 
   - Wrap ALL Omnis code examples in backticks using ```omnis code blocks
   - Use inline backticks for command names, field names, variables in text
   - Ensure syntax examples are in code blocks

3. **Clarity**:
   - Improve readability and flow
   - Fix any grammatical issues
   - Ensure technical accuracy is preserved
   - Keep all original technical details

4. **Consistency**:
   - Use consistent terminology
   - Format parameter lists consistently
   - Use proper markdown headers

Output ONLY the polished markdown, no explanations or meta-commentary."""

    def _get_function_prompt(self) -> str:
        """Get the prompt template for function documentation."""
        return """Review and polish this Omnis function documentation. Apply the following improvements:

1. **Structure**: Use this consistent structure:
   - Title (# Function Name or Function Category)
   - Brief overview paragraph
   - ## Function List (if multiple functions)
   - For each function:
     - ### Function Name
     - **Syntax**: ```omnis syntax block```
     - **Description**: Clear explanation
     - **Parameters**: Parameter descriptions
     - **Returns**: Return value description
     - **Examples**: ```omnis example blocks```

2. **Code Formatting**: 
   - Wrap ALL Omnis function syntax and examples in ```omnis code blocks
   - Use inline backticks for function names, parameters in text
   - Format function signatures consistently

3. **Clarity**:
   - Improve readability and flow
   - Fix any grammatical issues
   - Ensure technical accuracy is preserved
   - Keep all original technical details and examples

4. **Consistency**:
   - Use consistent parameter notation
   - Format return values consistently
   - Use proper markdown headers

Output ONLY the polished markdown, no explanations or meta-commentary."""

    def _get_attribute_prompt(self) -> str:
        """Get the prompt template for attribute documentation."""
        return """Review and polish this Omnis attribute documentation. Apply the following improvements:

1. **Structure**: Use this consistent structure:
   - Title (# Attribute Name)
   - Brief description paragraph
   - ## Syntax section with ```omnis notation block```
   - ## Attributes Table or List with:
     - Attribute name (in code formatting)
     - Can assign (YES/NO)
     - Description
   - ## Examples section with ```omnis code blocks```
   - ## Notes or Remarks (if applicable)

2. **Code Formatting**: 
   - Wrap ALL Omnis notation and examples in ```omnis code blocks
   - Use inline backticks for attribute names, object references in text
   - Format attribute tables consistently

3. **Clarity**:
   - Improve readability and flow
   - Fix any grammatical issues
   - Ensure technical accuracy is preserved
   - Keep all original technical details

4. **Consistency**:
   - Use consistent notation format
   - Format attribute lists/tables consistently
   - Use proper markdown headers

Output ONLY the polished markdown, no explanations or meta-commentary."""

    def _get_constant_prompt(self) -> str:
        """Get the prompt template for constant documentation."""
        return """Review and polish this Omnis constants documentation. Apply the following improvements:

1. **Structure**: Use this consistent structure:
   - Title (# Constant Category)
   - Brief description paragraph
   - ## Constants table or list with:
     - Constant name (in code formatting)
     - Value (if applicable)
     - Description
   - ## Usage examples with ```omnis code blocks```
   - ## Notes or Remarks (if applicable)

2. **Code Formatting**: 
   - Wrap ALL Omnis code examples in ```omnis code blocks
   - Use inline backticks for constant names in text
   - Format constant tables consistently

3. **Clarity**:
   - Improve readability and flow
   - Fix any grammatical issues
   - Ensure technical accuracy is preserved
   - Keep all original technical details

4. **Consistency**:
   - Use consistent naming conventions
   - Format constant lists/tables consistently
   - Use proper markdown headers

Output ONLY the polished markdown, no explanations or meta-commentary."""

    def _get_general_prompt(self) -> str:
        """Get the prompt template for general documentation."""
        return """Review and polish this Omnis documentation. Apply the following improvements:

1. **Structure**: 
   - Use clear hierarchical headers (# ## ###)
   - Organize content logically
   - Add sections as needed for clarity

2. **Code Formatting**: 
   - Wrap ALL Omnis code examples in ```omnis code blocks
   - Use inline backticks for keywords, commands, field names in text
   - Ensure all syntax examples are properly formatted

3. **Clarity**:
   - Improve readability and flow
   - Fix any grammatical issues
   - Ensure technical accuracy is preserved
   - Keep all original technical details

4. **Consistency**:
   - Use consistent terminology
   - Format examples consistently
   - Use proper markdown throughout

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
                # Call copilot CLI in programmatic mode reading from file
                # On Windows, copilot is a .ps1 script, so we need to use PowerShell
                if platform.system() == 'Windows':
                    cmd = f'Get-Content "{tmp_file_path}" | copilot'
                    result = subprocess.run(
                        ['powershell', '-NoProfile', '-Command', cmd],
                        capture_output=True,
                        text=True,
                        timeout=120
                    )
                else:
                    # On Unix-like systems
                    result = subprocess.run(
                        ['copilot', '-p', full_prompt, '--allow-tool', 'write'],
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
        
        # Create output directory if needed
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Read the original content
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            print(f"  ✗ Failed to read file: {e}")
            return False
        
        # Skip if empty or very short
        if len(content.strip()) < 50:
            print(f"  ⊘ Skipping (too short)")
            shutil.copy2(file_path, output_path)
            self.stats['skipped'] += 1
            return True
        
        # Detect document type and get appropriate prompt
        doc_type = self._detect_document_type(file_path)
        prompt = self.prompts[doc_type]
        
        print(f"  Processing as '{doc_type}' type...")
        
        # Call Copilot CLI to polish
        polished_content = self._call_copilot_cli(content, prompt)
        
        if polished_content is None:
            print(f"  ✗ Failed to polish, copying original")
            shutil.copy2(file_path, output_path)
            self.stats['failed'] += 1
            return False
        
        # Write the polished content
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(polished_content)
            print(f"  ✓ Polished successfully")
            self.stats['processed'] += 1
            return True
        except Exception as e:
            print(f"  ✗ Failed to write output: {e}")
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
        print()
        
        # Find all markdown files
        md_files = list(self.input_dir.rglob('*.md'))
        total_files = len(md_files)
        
        print(f"Found {total_files} markdown files to process\n")
        
        # Process each file
        for idx, file_path in enumerate(md_files, 1):
            rel_path = file_path.relative_to(self.input_dir)
            print(f"[{idx}/{total_files}] {rel_path}")
            
            self._process_file(file_path)
            print()
        
        # Print summary
        print("=" * 60)
        print("SUMMARY")
        print("=" * 60)
        print(f"Total files:       {total_files}")
        print(f"Successfully polished: {self.stats['processed']}")
        print(f"Skipped (too short):   {self.stats['skipped']}")
        print(f"Failed:                {self.stats['failed']}")
        print()
        
        return self.stats


def main():
    """Main entry point."""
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
    polisher = DocumentationPolisher(str(input_dir), str(output_dir))
    stats = polisher.process_all()
    
    # Exit with appropriate code
    if stats['failed'] > 0:
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == '__main__':
    main()
