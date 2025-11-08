"""
Convert all PDF files from /ref folder to Markdown files in /docs folder.
Preserves the folder structure while converting PDFs to .md files.
"""

from pathlib import Path
from markitdown import MarkItDown

def convert_pdfs_to_markdown(ref_folder: str, docs_folder: str):
    """
    Recursively convert all PDFs in ref_folder to markdown in docs_folder.
    
    Args:
        ref_folder: Source folder containing PDFs
        docs_folder: Destination folder for markdown files
    """
    ref_path = Path(ref_folder)
    docs_path = Path(docs_folder)
    
    # Initialize MarkItDown converter
    md = MarkItDown()
    
    # Find all PDF files in ref folder
    pdf_files = list(ref_path.rglob("*.pdf"))
    
    if not pdf_files:
        print(f"No PDF files found in {ref_folder}")
        return
    
    print(f"Found {len(pdf_files)} PDF file(s) to convert")
    
    # Process each PDF
    for pdf_file in pdf_files:
        # Calculate relative path from ref folder
        relative_path = pdf_file.relative_to(ref_path)
        
        # Create corresponding markdown path in docs folder
        md_relative_path = relative_path.with_suffix('.md')
        md_file = docs_path / md_relative_path
        
        # Create parent directories if they don't exist
        md_file.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            print(f"Converting: {relative_path}")
            
            # Convert PDF to markdown
            result = md.convert(str(pdf_file))
            
            # Write markdown content to file
            with open(md_file, 'w', encoding='utf-8') as f:
                f.write(result.text_content)
            
            print(f"  -> Created: {md_relative_path}")
            
        except Exception as e:
            print(f"  -> Error converting {relative_path}: {str(e)}")
    
    print("\nConversion complete!")


def main():
    """Main entry point for the script."""
    # Get script directory
    script_dir = Path(__file__).parent.parent
    
    # Define source and destination folders
    ref_folder = script_dir / "ref"
    docs_folder = script_dir / "docs"
    
    # Verify ref folder exists
    if not ref_folder.exists():
        print(f"Error: Reference folder not found at {ref_folder}")
        exit(1)
    
    # Convert PDFs to markdown
    convert_pdfs_to_markdown(str(ref_folder), str(docs_folder))


if __name__ == "__main__":
    main()
uv sync