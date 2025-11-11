#!/usr/bin/env python3
"""
Polish Omnis Language Documentation Markdown Files

This script processes raw markdown documentation for the Omnis programming language,
using the Anthropic Batch API (Claude) to review and polish each file efficiently.

The script:
1. Recursively processes all markdown files in def-md/
2. Uses Claude AI Batch API to review and improve files in batches
3. Ensures consistent structure for similar document types (commands, functions, attributes)
4. Wraps all code examples in proper markdown code blocks
5. Outputs polished documentation to dev/
"""

import os
import sys
from pathlib import Path
from typing import Dict, List, Optional
import shutil
import threading
import argparse
from anthropic import Anthropic
from dotenv import load_dotenv


class DocumentationPolisher:
    """Handles the polishing of Omnis documentation using the Anthropic API (Claude)."""
    
    def __init__(self, input_dir: str, output_dir: str, max_workers: int = 4, batch_size: int = 1000):
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.max_workers = max_workers
        self.batch_size = batch_size
        self.stats = {
            'processed': 0,
            'failed': 0,
            'skipped': 0,
            'already_exists': 0
        }
        self.stats_lock = threading.Lock()
        self.print_lock = threading.Lock()
        
        # Initialize Anthropic client
        self.client = Anthropic(
            api_key=os.environ.get("ANTHROPIC_API_KEY")
        )
        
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
    
    def _prepare_batch_request(self, file_path: Path, custom_id: str) -> Optional[dict]:
        """
        Prepare a single file for batch processing.
        
        Args:
            file_path: Path to the markdown file
            custom_id: Unique identifier for this request
            
        Returns:
            Batch request dict or None if file should be skipped
        """
        # Calculate relative path and output path
        rel_path = file_path.relative_to(self.input_dir)
        output_path = self.output_dir / rel_path
        
        # Check if output already exists
        if output_path.exists():
            with self.stats_lock:
                self.stats['already_exists'] += 1
            return None
        
        # Read the original content
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            with self.print_lock:
                print(f"  ✗ Failed to read {rel_path}: {e}")
            with self.stats_lock:
                self.stats['failed'] += 1
            return None
        
        # Skip if empty or very short
        if len(content.strip()) < 50:
            # Create output directory and copy file
            output_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(file_path, output_path)
            with self.stats_lock:
                self.stats['skipped'] += 1
            return None
        
        # Detect document type and get appropriate prompt
        doc_type = self._detect_document_type(file_path)
        prompt = self.prompts[doc_type]
        
        # Construct the full prompt
        full_prompt = f"{prompt}\n\n--- ORIGINAL MARKDOWN ---\n{content}\n--- END ORIGINAL MARKDOWN ---"
        
        # Return batch request
        return {
            "custom_id": custom_id,
            "params": {
                "model": "claude-sonnet-4-5-20250929",
                "max_tokens": 8192,
                "messages": [
                    {
                        "role": "user",
                        "content": full_prompt
                    }
                ]
            }
        }
    
    def _process_batch_results(self, batch_id: str, file_map: Dict[str, Path]) -> None:
        """
        Process results from a completed batch.
        
        Args:
            batch_id: The batch ID to retrieve results from
            file_map: Mapping of custom_id to file paths
        """
        with self.print_lock:
            print(f"Retrieving results for batch {batch_id}...")
        
        try:
            result_stream = self.client.messages.batches.results(batch_id)
            
            for entry in result_stream:
                custom_id = entry.custom_id
                file_path = file_map.get(custom_id)
                
                if not file_path:
                    continue
                
                rel_path = file_path.relative_to(self.input_dir)
                output_path = self.output_dir / rel_path
                
                # Create output directory if needed
                output_path.parent.mkdir(parents=True, exist_ok=True)
                
                if entry.result.type == "succeeded":
                    # Extract the polished content
                    message = entry.result.message
                    if message.content and len(message.content) > 0:
                        polished_content = message.content[0].text
                        
                        # Write the polished content
                        try:
                            with open(output_path, 'w', encoding='utf-8') as f:
                                f.write(polished_content)
                            with self.print_lock:
                                print(f"  ✓ {rel_path}")
                            with self.stats_lock:
                                self.stats['processed'] += 1
                        except Exception as e:
                            with self.print_lock:
                                print(f"  ✗ Failed to write {rel_path}: {e}")
                            with self.stats_lock:
                                self.stats['failed'] += 1
                    else:
                        with self.print_lock:
                            print(f"  ✗ Empty response for {rel_path}")
                        # Copy original on failure
                        shutil.copy2(file_path, output_path)
                        with self.stats_lock:
                            self.stats['failed'] += 1
                else:
                    # Handle error result
                    with self.print_lock:
                        print(f"  ✗ Failed to polish {rel_path}: {entry.result.error}")
                    # Copy original on failure
                    shutil.copy2(file_path, output_path)
                    with self.stats_lock:
                        self.stats['failed'] += 1
        
        except Exception as e:
            with self.print_lock:
                print(f"  ✗ Error retrieving batch results: {e}")
            # Mark all files in this batch as failed
            with self.stats_lock:
                self.stats['failed'] += len(file_map)
    
    def process_all(self) -> Dict[str, int]:
        """
        Process all markdown files in the input directory using batch API.
        
        Returns:
            Statistics dictionary
        """
        print(f"Starting documentation polishing with Batch API...")
        print(f"Input:  {self.input_dir}")
        print(f"Output: {self.output_dir}")
        print(f"Batch size: {self.batch_size}")
        print()
        
        # Find all markdown files
        md_files = list(self.input_dir.rglob('*.md'))
        total_files = len(md_files)
        
        print(f"Found {total_files} markdown files to process\n")
        
        # Process files in batches
        batch_num = 0
        for i in range(0, len(md_files), self.batch_size):
            batch_num += 1
            batch_files = md_files[i:i + self.batch_size]
            
            print(f"=" * 60)
            print(f"Processing Batch {batch_num} ({len(batch_files)} files)")
            print(f"=" * 60)
            
            # Prepare batch requests
            batch_requests = []
            file_map = {}
            
            for idx, file_path in enumerate(batch_files):
                rel_path = file_path.relative_to(self.input_dir)
                custom_id = f"batch{batch_num}_file{idx}"
                
                print(f"[{i + idx + 1}/{total_files}] Preparing {rel_path}")
                
                request = self._prepare_batch_request(file_path, custom_id)
                if request:
                    batch_requests.append(request)
                    file_map[custom_id] = file_path
            
            # Submit batch if there are any requests
            if batch_requests:
                print(f"\nSubmitting batch with {len(batch_requests)} requests...")
                
                try:
                    # Create the batch
                    batch = self.client.messages.batches.create(
                        requests=batch_requests
                    )
                    
                    batch_id = batch.id
                    print(f"Batch created: {batch_id}")
                    print(f"Status: {batch.processing_status}")
                    
                    # Wait for batch to complete
                    import time
                    while True:
                        batch = self.client.messages.batches.retrieve(batch_id)
                        status = batch.processing_status
                        
                        if status == "ended":
                            print(f"Batch completed!")
                            break
                        elif status in ["canceling", "canceled"]:
                            print(f"Batch was canceled")
                            with self.stats_lock:
                                self.stats['failed'] += len(file_map)
                            break
                        else:
                            print(f"Batch status: {status} - waiting...")
                            time.sleep(5)
                    
                    # Process results if batch completed successfully
                    if status == "ended":
                        self._process_batch_results(batch_id, file_map)
                
                except Exception as e:
                    print(f"  ✗ Error creating/processing batch: {e}")
                    # Copy original files on batch failure
                    for file_path in file_map.values():
                        rel_path = file_path.relative_to(self.input_dir)
                        output_path = self.output_dir / rel_path
                        output_path.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(file_path, output_path)
                    with self.stats_lock:
                        self.stats['failed'] += len(file_map)
            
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


def main():
    """Main entry point."""
    # Load environment variables from .env file
    load_dotenv()
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description='Polish Omnis Language Documentation Markdown Files using Anthropic Batch API (Claude)'
    )
    parser.add_argument(
        '--workers',
        type=int,
        default=4,
        help='Number of parallel workers (default: 4) - currently unused with batch API'
    )
    parser.add_argument(
        '--batch-size',
        type=int,
        default=1000,
        help='Number of files to process in each batch (default: 1000)'
    )
    args = parser.parse_args()
    
    # Validate workers
    if args.workers < 1:
        print("Error: Number of workers must be at least 1")
        sys.exit(1)
    
    # Validate batch size
    if args.batch_size < 1:
        print("Error: Batch size must be at least 1")
        sys.exit(1)
    
    # Get script directory
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    
    # Define paths
    input_dir = project_root / 'def-md'
    output_dir = project_root / 'dev'
    
    # Check if input directory exists
    if not input_dir.exists():
        print(f"Error: Input directory not found: {input_dir}")
        sys.exit(1)
    
    # Check if ANTHROPIC_API_KEY is set
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY environment variable not set.")
        print("Please create a .env file in the project root with:")
        print("  ANTHROPIC_API_KEY=your-api-key-here")
        print("You can get an API key from: https://console.anthropic.com/")
        sys.exit(1)
    
    print("Using Anthropic Batch API (Claude) for documentation polishing")
    print()
    
    # Create polisher and process
    polisher = DocumentationPolisher(
        str(input_dir), 
        str(output_dir), 
        max_workers=args.workers,
        batch_size=args.batch_size
    )
    stats = polisher.process_all()
    
    # Exit with appropriate code
    if stats['failed'] > 0:
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == '__main__':
    main()
