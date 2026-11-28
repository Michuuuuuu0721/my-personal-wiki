import os
import re

# Files and folders to exclude from the sidebar
IGNORE_FILES = {'README.md', '_sidebar.md', 'categories.md'}
IGNORE_DIRS = {'.git', '.github', 'assets', 'images'}

def get_title(filepath):
    """Extracts the first # Heading from the markdown file, or formats the filename."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                match = re.match(r'^#\s+(.+)', line.strip())
                if match:
                    return match.group(1).strip()
    except Exception:
        pass
    name = os.path.splitext(os.path.basename(filepath))[0]
    return name.replace('-', ' ').replace('_', ' ').title()

def format_folder_name(folder):
    return folder.replace('-', ' ').replace('_', ' ').title()

def build_sidebar():
    lines = ['* [Home](/)']
    
    # 1. Add root-level markdown articles (excluding README, _sidebar, etc.)
    root_files = sorted([
        f for f in os.listdir('.')
        if os.path.isfile(f) and f.endswith('.md') and f not in IGNORE_FILES and not f.startswith('_')
    ])
    for f in root_files:
        title = get_title(f)
        lines.append(f'* [{title}](/{f})')

    # 2. Scan subfolders alphabetically and group articles under bold headers
    dirs = sorted([
        d for d in os.listdir('.')
        if os.path.isdir(d) and d not in IGNORE_DIRS and not d.startswith('.')
    ])
    for d in dirs:
        md_files = sorted([
            f for f in os.listdir(d)
            if os.path.isfile(os.path.join(d, f)) and f.endswith('.md') and not f.startswith('_')
        ])
        if not md_files:
            continue
            
        folder_title = format_folder_name(d)
        lines.append(f'* **{folder_title}**')
        
        # Put folder's README.md (Portal page) first if it exists
        if 'README.md' in md_files:
            lines.append(f'  * [Overview](/{d}/README.md)')
            md_files.remove('README.md')
            
        for f in md_files:
            filepath = os.path.join(d, f)
            title = get_title(filepath)
            lines.append(f'  * [{title}](/{d}/{f})')

    with open('_sidebar.md', 'w', encoding='utf-8') as out:
        out.write('\n'.join(lines) + '\n')

if __name__ == '__main__':
    build_sidebar()
