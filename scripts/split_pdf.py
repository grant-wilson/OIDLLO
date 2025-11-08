"""
PDF Splitter for REF.PDF
Splits the Omnis Reference Manual based on PDF outline/bookmarks
Creates a folder structure that mirrors the document outline
"""

import PyPDF2
import os
import re

def sanitize_filename(name):
    """
    Convert bookmark title to a safe filename/folder name
    """
    # Remove invalid filename characters
    name = re.sub(r'[<>:"/\\|?*]', '', name)
    # Replace multiple spaces with single space
    name = re.sub(r'\s+', ' ', name)
    # Strip leading/trailing spaces and dots
    name = name.strip('. ')
    # Limit length
    if len(name) > 100:
        name = name[:100]
    return name if name else 'Untitled'

def get_page_number(bookmark, pdf_reader):
    """
    Extract page number from a bookmark
    """
    try:
        if bookmark is None:
            return None
        
        # Try to get page from bookmark
        if hasattr(bookmark, 'page'):
            page = bookmark.page
        elif isinstance(bookmark, dict) and '/Page' in bookmark:
            page = bookmark['/Page']
        elif isinstance(bookmark, dict) and 'page' in bookmark:
            page = bookmark['page']
        else:
            return None
        
        # Resolve indirect references if needed
        if hasattr(page, 'get_object'):
            page = page.get_object()
        
        # Get the page index using indirect reference comparison (most reliable)
        for i, pdf_page in enumerate(pdf_reader.pages):
            # Direct comparison
            if pdf_page == page:
                return i
            # Indirect reference comparison (the method that works!)
            if (hasattr(page, 'indirect_reference') and 
                hasattr(pdf_page, 'indirect_reference')):
                if page.indirect_reference == pdf_page.indirect_reference:
                    return i
        
        # Alternative: try using page number directly
        if isinstance(page, int):
            return page
            
    except Exception as e:
        # Silently skip errors - many bookmarks may fail
        return None
    
    return None

def flatten_outline(outline, level=0):
    """
    Flatten the outline structure into a list with hierarchy information
    """
    items = []
    for item in outline:
        if isinstance(item, list):
            # Nested items
            items.extend(flatten_outline(item, level + 1))
        else:
            # Single bookmark
            items.append({
                'title': item.title if hasattr(item, 'title') else str(item),
                'destination': item if hasattr(item, 'title') else None,
                'level': level
            })
    return items

def build_outline_tree(pdf_reader):
    """
    Build a hierarchical tree structure from PDF outline
    """
    try:
        outline = pdf_reader.outline
        if not outline:
            print("No outline/bookmarks found in PDF")
            return []
        
        flat_items = flatten_outline(outline)
        
        # Get page numbers for each bookmark
        tree = []
        for item in flat_items:
            bookmark = item['destination']
            page_num = get_page_number(bookmark, pdf_reader)
            
            if page_num is not None:
                tree.append({
                    'title': item['title'],
                    'page': page_num,
                    'level': item['level']
                })
        
        print(f"Successfully extracted {len(tree)} bookmarks with valid page numbers")
        return tree
    except Exception as e:
        print(f"Error reading outline: {e}")
        import traceback
        traceback.print_exc()
        return []

def create_folder_structure(outline_tree, base_output_dir, pdf_reader):
    """
    Create folder structure and split PDF based on outline
    Only outputs leaf nodes with depth <= 3, or parent nodes at depth 3 if their children exceed depth 3
    """
    total_pages = len(pdf_reader.pages)
    MAX_DEPTH = 3  # Maximum depth (0-indexed, so 0, 1, 2 = depths 1, 2, 3)
    
    # First pass: determine which nodes are leaf nodes and which have deep children
    has_children = set()
    has_deep_children = set()  # Nodes that have children deeper than MAX_DEPTH
    
    for i, item in enumerate(outline_tree):
        level = item['level']
        # Check if this item has children
        if i + 1 < len(outline_tree) and outline_tree[i + 1]['level'] > level:
            has_children.add(i)
            # Check if any children exceed MAX_DEPTH
            for j in range(i + 1, len(outline_tree)):
                if outline_tree[j]['level'] <= level:
                    break
                if outline_tree[j]['level'] > MAX_DEPTH:
                    has_deep_children.add(i)
                    break
    
    # Build a list of sections with their page ranges
    sections = []
    path_stack = [base_output_dir]  # Track current folder path
    
    for i, item in enumerate(outline_tree):
        level = item['level']
        title = sanitize_filename(item['title'])
        start_page = item['page']
        
        if start_page is None:
            continue
        
        # Determine if we should output this section
        is_leaf = i not in has_children
        
        # Should output if:
        # 1. It's a leaf node at depth <= MAX_DEPTH
        # 2. It's at depth MAX_DEPTH and has children deeper than MAX_DEPTH (to avoid going deeper)
        should_output = False
        if is_leaf and level <= MAX_DEPTH:
            should_output = True
        elif level == MAX_DEPTH and i in has_deep_children:
            should_output = True
        
        # Find end page (start of next section at same or higher level)
        end_page = total_pages
        for j in range(i + 1, len(outline_tree)):
            if outline_tree[j]['level'] <= level and outline_tree[j]['page'] is not None:
                end_page = outline_tree[j]['page']
                break
        
        # Adjust folder path based on level
        while len(path_stack) > level + 1:
            path_stack.pop()
        
        # Current folder
        current_path = os.path.join(*path_stack) if len(path_stack) > 1 else path_stack[0]
        
        # Only add to sections if we should output it
        if should_output:
            sections.append({
                'title': title,
                'path': current_path,
                'start': start_page,
                'end': end_page,
                'level': level,
                'is_leaf': is_leaf
            })
        
        # If there might be subsections and we're not at max depth, add this as a folder for children
        if i in has_children and level < MAX_DEPTH:
            path_stack.append(title)
    
    return sections

def split_pdf(input_path, output_dir):
    """
    Split the PDF based on its outline/bookmarks structure
    """
    print(f"Opening PDF: {input_path}")
    
    # Open the PDF
    with open(input_path, 'rb') as pdf_file:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        total_pages = len(pdf_reader.pages)
        print(f"Total pages in PDF: {total_pages}")
        
        # Extract outline
        print("\nExtracting PDF outline/bookmarks...")
        outline_tree = build_outline_tree(pdf_reader)
        
        if not outline_tree:
            print("ERROR: No outline found. Cannot proceed.")
            return
        
        print(f"Found {len(outline_tree)} outline entries")
        
        # Build section structure
        print("\nBuilding folder structure from outline...")
        sections = create_folder_structure(outline_tree, output_dir, pdf_reader)
        
        print(f"Will create {len(sections)} section files")
        
        # Create sections
        print("\nExtracting sections...")
        for section in sections:
            # Create folder if needed
            if not os.path.exists(section['path']):
                os.makedirs(section['path'])
            
            # Create output filename
            output_filename = os.path.join(section['path'], f"{section['title']}.pdf")
            
            # Create PDF for this section
            pdf_writer = PyPDF2.PdfWriter()
            
            # Add pages
            page_count = 0
            for page_num in range(section['start'], section['end']):
                if page_num < total_pages:
                    pdf_writer.add_page(pdf_reader.pages[page_num])
                    page_count += 1
            
            # Write file
            if page_count > 0:
                with open(output_filename, 'wb') as output_file:
                    pdf_writer.write(output_file)
                
                indent = "  " * section['level']
                rel_path = os.path.relpath(output_filename, output_dir)
                leaf_marker = " [LEAF]" if section['is_leaf'] else ""
                print(f"{indent}Created: {rel_path} ({page_count} pages){leaf_marker}")
        
        print(f"\nComplete! Output files saved to: {output_dir}")

def main():
    # Set up paths
    input_pdf = r"c:\Users\grant\OneDrive\Desktop\docs\REF.PDF"
    output_directory = r"c:\Users\grant\OneDrive\Desktop\docs\outline_sections"
    
    # Check if input file exists
    if not os.path.exists(input_pdf):
        print(f"Error: Input file not found: {input_pdf}")
        return
    
    print("="*60)
    print("PDF Splitter - Using Document Outline/Bookmarks")
    print("="*60)
    
    # Split the PDF
    split_pdf(input_pdf, output_directory)
    
    print("\nDone!")

if __name__ == "__main__":
    main()
