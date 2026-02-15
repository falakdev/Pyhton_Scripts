"""
File Organizer - Automatically organize files by extension
Organizes files in a directory into subdirectories based on file extensions
"""

import os
import shutil
from pathlib import Path
from collections import defaultdict


def organize_files(directory_path, organize_by='extension'):
    """
    Organize files in a directory by extension or date
    
    Args:
        directory_path (str): Path to the directory to organize
        organize_by (str): 'extension' or 'date'
    """
    directory = Path(directory_path)
    
    if not directory.exists():
        print(f"[ERROR] Directory not found: {directory_path}")
        return False
    
    if not directory.is_dir():
        print(f"[ERROR] Path is not a directory: {directory_path}")
        return False
    
    print(f"Organizing files in: {directory_path}")
    print(f"Organization method: {organize_by}")
    print("-" * 50)
    
    files_organized = defaultdict(list)
    files_moved = 0
    
    # Get all files in the directory
    for item in directory.iterdir():
        if item.is_file():
            if organize_by == 'extension':
                # Get file extension
                ext = item.suffix.lower() if item.suffix else 'no_extension'
                folder_name = ext[1:] if ext.startswith('.') else ext
                if not folder_name:
                    folder_name = 'no_extension'
                
                # Create folder for this extension
                target_folder = directory / folder_name
                target_folder.mkdir(exist_ok=True)
                
                # Move file
                target_path = target_folder / item.name
                if target_path.exists():
                    # Handle duplicate names
                    counter = 1
                    name_parts = item.stem, item.suffix
                    while target_path.exists():
                        new_name = f"{name_parts[0]}_{counter}{name_parts[1]}"
                        target_path = target_folder / new_name
                        counter += 1
                
                shutil.move(str(item), str(target_path))
                files_organized[folder_name].append(item.name)
                files_moved += 1
                print(f"  [OK] Moved: {item.name} -> {folder_name}/")
    
    # Print summary
    print("-" * 50)
    print(f"[OK] Organization complete!")
    print(f"  - Total files organized: {files_moved}")
    print(f"  - Folders created: {len(files_organized)}")
    
    if files_organized:
        print("\nFiles organized by category:")
        for category, files in sorted(files_organized.items()):
            print(f"  {category}: {len(files)} file(s)")
    
    return True


def create_sample_files(directory_path):
    """Create sample files for testing"""
    directory = Path(directory_path)
    directory.mkdir(exist_ok=True)
    
    sample_files = {
        'document1.txt': 'This is a text file.',
        'document2.txt': 'Another text file.',
        'image1.jpg': 'Fake image content',
        'image2.png': 'Fake PNG content',
        'script.py': 'print("Hello World")',
        'data.csv': 'name,age\nJohn,30',
        'readme.md': '# Sample README',
    }
    
    print("Creating sample files for testing...")
    for filename, content in sample_files.items():
        file_path = directory / filename
        if not file_path.exists():
            file_path.write_text(content)
            print(f"  [OK] Created: {filename}")
    
    print(f"\nSample files created in: {directory_path}")


def main():
    """Main function"""
    print("=" * 50)
    print("File Organizer - Python Automation Script")
    print("=" * 50)
    
    # Use current directory or create a test directory
    test_dir = Path(__file__).parent / "test_files"
    
    # Create sample files for demonstration
    create_sample_files(test_dir)
    
    print("\n" + "=" * 50)
    # Organize the files
    organize_files(test_dir, organize_by='extension')
    
    print("\n" + "=" * 50)
    print("Note: You can organize any directory by calling:")
    print("  organize_files('path/to/directory')")


if __name__ == "__main__":
    main()

