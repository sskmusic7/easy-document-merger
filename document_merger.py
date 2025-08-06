#!/usr/bin/env python3
"""
Simple Python Document Merger
Merges multiple text documents into a single file with various formatting options
"""

import os
import sys
import argparse
import glob
from datetime import datetime
from pathlib import Path

class DocumentMerger:
    def __init__(self):
        self.supported_extensions = ['.txt', '.md', '.text', '.log', '.csv', '.py', '.js', '.html', '.css']
        
    def get_file_info(self, filepath):
        """Get basic file information"""
        try:
            stat = os.stat(filepath)
            size = stat.st_size
            modified = datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
            return size, modified
        except:
            return 0, 'Unknown'
    
    def read_file_safe(self, filepath, encoding='utf-8'):
        """Safely read a file with fallback encodings"""
        encodings = [encoding, 'utf-8', 'latin-1', 'cp1252']
        
        for enc in encodings:
            try:
                with open(filepath, 'r', encoding=enc) as f:
                    return f.read(), enc
            except UnicodeDecodeError:
                continue
            except Exception as e:
                return None, f"Error: {str(e)}"
        
        return None, "Could not decode file with any supported encoding"
    
    def create_file_header(self, filepath, include_stats=True, header_style='simple'):
        """Create a header for each merged file"""
        filename = os.path.basename(filepath)
        
        if header_style == 'none':
            return ""
        elif header_style == 'simple':
            return f"\n{'='*60}\nFILE: {filename}\n{'='*60}\n\n"
        elif header_style == 'detailed':
            size, modified = self.get_file_info(filepath)
            size_str = f"{size:,} bytes" if size > 0 else "Unknown size"
            
            header = f"\n{'='*80}\n"
            header += f"FILE: {filename}\n"
            header += f"PATH: {filepath}\n"
            if include_stats:
                header += f"SIZE: {size_str}\n"
                header += f"MODIFIED: {modified}\n"
            header += f"{'='*80}\n\n"
            return header
        elif header_style == 'markdown':
            return f"\n\n## {filename}\n\n"
        else:
            return f"\n--- {filename} ---\n\n"
    
    def merge_files(self, file_patterns, output_file, **options):
        """Merge multiple files based on patterns"""
        
        # Extract options with defaults
        header_style = options.get('header_style', 'simple')
        separator = options.get('separator', '\n\n')
        include_stats = options.get('include_stats', True)
        include_toc = options.get('include_toc', False)
        sort_files = options.get('sort_files', True)
        encoding = options.get('encoding', 'utf-8')
        file_filter = options.get('file_filter', None)
        
        # Collect all files
        all_files = []
        for pattern in file_patterns:
            if os.path.isfile(pattern):
                all_files.append(pattern)
            elif os.path.isdir(pattern):
                # Add all supported files in directory
                for ext in self.supported_extensions:
                    all_files.extend(glob.glob(os.path.join(pattern, f"*{ext}")))
            else:
                # Treat as glob pattern
                all_files.extend(glob.glob(pattern))
        
        # Remove duplicates and filter
        all_files = list(set(all_files))
        
        # Apply file filter if specified
        if file_filter:
            all_files = [f for f in all_files if file_filter.lower() in os.path.basename(f).lower()]
        
        # Sort files if requested
        if sort_files:
            all_files.sort()
        
        if not all_files:
            print("❌ No files found matching the specified patterns!")
            return False
        
        print(f"📁 Found {len(all_files)} files to merge...")
        
        # Start building merged content
        merged_content = []
        
        # Add header with timestamp
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        merged_content.append(f"Document Merger Output\nGenerated: {timestamp}\nTotal Files: {len(all_files)}\n")
        merged_content.append("=" * 80 + "\n")
        
        # Add table of contents if requested
        if include_toc:
            merged_content.append("\nTABLE OF CONTENTS:\n")
            merged_content.append("-" * 20 + "\n")
            for i, filepath in enumerate(all_files, 1):
                filename = os.path.basename(filepath)
                size, modified = self.get_file_info(filepath)
                size_str = f" ({size:,} bytes)" if size > 0 else ""
                merged_content.append(f"{i:2d}. {filename}{size_str}\n")
            merged_content.append("\n" + "=" * 80 + "\n")
        
        # Process each file
        successful_merges = 0
        failed_files = []
        
        for i, filepath in enumerate(all_files, 1):
            filename = os.path.basename(filepath)
            print(f"  Processing {i}/{len(all_files)}: {filename}")
            
            # Read file content
            content, encoding_used = self.read_file_safe(filepath, encoding)
            
            if content is None:
                print(f"    ❌ Failed: {encoding_used}")
                failed_files.append((filepath, encoding_used))
                continue
            
            # Add file header
            file_header = self.create_file_header(filepath, include_stats, header_style)
            merged_content.append(file_header)
            
            # Add encoding info if different from requested
            if encoding_used != encoding and header_style != 'none':
                merged_content.append(f"[Encoding: {encoding_used}]\n\n")
            
            # Add file content
            merged_content.append(content)
            
            # Add separator (but not after last file)
            if i < len(all_files):
                merged_content.append(separator)
            
            successful_merges += 1
            print(f"    ✅ Success ({len(content):,} characters)")
        
        # Write merged file
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(''.join(merged_content))
            
            print(f"\n✅ Successfully merged {successful_merges} files!")
            print(f"📄 Output saved to: {output_file}")
            
            # Show file info
            output_size = os.path.getsize(output_file)
            print(f"📊 Output file size: {output_size:,} bytes")
            
            if failed_files:
                print(f"\n❌ Failed to process {len(failed_files)} files:")
                for filepath, error in failed_files:
                    print(f"  • {os.path.basename(filepath)}: {error}")
            
            return True
            
        except Exception as e:
            print(f"❌ Failed to write output file: {str(e)}")
            return False
    
    def merge_directory(self, directory, output_file, recursive=False, **options):
        """Merge all supported files in a directory"""
        if not os.path.isdir(directory):
            print(f"❌ Directory not found: {directory}")
            return False
        
        pattern = os.path.join(directory, "**", "*") if recursive else os.path.join(directory, "*")
        
        all_files = []
        for ext in self.supported_extensions:
            if recursive:
                all_files.extend(glob.glob(os.path.join(directory, "**", f"*{ext}"), recursive=True))
            else:
                all_files.extend(glob.glob(os.path.join(directory, f"*{ext}")))
        
        if not all_files:
            print(f"❌ No supported files found in {directory}")
            return False
        
        return self.merge_files(all_files, output_file, **options)

def main():
    parser = argparse.ArgumentParser(
        description='Simple Python Document Merger',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python merger.py file1.txt file2.txt -o merged.txt
  python merger.py "*.txt" -o all_text_files.txt
  python merger.py /path/to/folder/ -o folder_contents.txt
  python merger.py "reddit_conversations/*.txt" -o all_conversations.txt --header detailed --toc
  python merger.py *.py -o source_code.txt --header markdown --filter "test"
        """
    )
    
    parser.add_argument(
        'files',
        nargs='+',
        help='Files, directories, or glob patterns to merge'
    )
    parser.add_argument(
        '-o', '--output',
        default='merged_documents.txt',
        help='Output file name (default: merged_documents.txt)'
    )
    parser.add_argument(
        '--header',
        choices=['none', 'simple', 'detailed', 'markdown', 'custom'],
        default='simple',
        help='Header style for each file (default: simple)'
    )
    parser.add_argument(
        '--separator',
        default='\n\n',
        help='Separator between files (default: two newlines)'
    )
    parser.add_argument(
        '--encoding',
        default='utf-8',
        help='Preferred encoding (default: utf-8)'
    )
    parser.add_argument(
        '--filter',
        help='Only include files containing this string in filename'
    )
    parser.add_argument(
        '--no-sort',
        action='store_true',
        help="Don't sort files alphabetically"
    )
    parser.add_argument(
        '--no-stats',
        action='store_true',
        help="Don't include file statistics in headers"
    )
    parser.add_argument(
        '--toc',
        action='store_true',
        help='Include table of contents at the beginning'
    )
    parser.add_argument(
        '--recursive',
        action='store_true',
        help='Recursively process directories'
    )
    
    args = parser.parse_args()
    
    # Set up options
    options = {
        'header_style': args.header,
        'separator': args.separator.replace('\\n', '\n'),  # Allow literal \n
        'include_stats': not args.no_stats,
        'include_toc': args.toc,
        'sort_files': not args.no_sort,
        'encoding': args.encoding,
        'file_filter': args.filter,
    }
    
    # Initialize merger
    merger = DocumentMerger()
    
    print("📚 Document Merger Starting...")
    print(f"Output file: {args.output}")
    print(f"Header style: {args.header}")
    
    if args.filter:
        print(f"File filter: {args.filter}")
    
    print("-" * 50)
    
    # Check if we're dealing with directories
    if len(args.files) == 1 and os.path.isdir(args.files[0]):
        success = merger.merge_directory(args.files[0], args.output, args.recursive, **options)
    else:
        success = merger.merge_files(args.files, args.output, **options)
    
    if success:
        print("\n🎉 Merge completed successfully!")
    else:
        print("\n💥 Merge failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()