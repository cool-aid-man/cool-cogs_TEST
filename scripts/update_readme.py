import json
import os
import re

def get_version(folder_path):
    # Common pattern for __version__
    version_pattern = re.compile(r'^__version__\s*=\s*[\'"]([^\'"]+)[\'"]', re.MULTILINE)
    
    # Check all python files in the cog directory
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.endswith('.py'):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        match = version_pattern.search(content)
                        if match:
                            return match.group(1)
                except Exception as e:
                    print(f"Failed to read {file_path}: {e}")
    return "N/A"

def generate_readme():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    readme_path = os.path.join(repo_root, "README.md")
    
    cogs = []
    
    for item in sorted(os.listdir(repo_root)):
        folder_path = os.path.join(repo_root, item)
        if not os.path.isdir(folder_path):
            continue
            
        info_json_path = os.path.join(folder_path, "info.json")
        if not os.path.exists(info_json_path):
            continue
            
        # Extract from info.json
        try:
            with open(info_json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                name = data.get('name', item)
                short_desc = data.get('short', data.get('description', 'No description provided.'))
                author = ", ".join(data.get('author', ["Unknown"]))
        except Exception as e:
            print(f"Failed to parse info.json in {item}: {e}")
            continue
            
        version = get_version(folder_path)
        cogs.append({
            'name': name,
            'folder': item,
            'description': short_desc,
            'author': author,
            'version': version
        })

    # Build markdown table
    table_lines = [
        "| ⚙️ Cog | 📝 Description | 🧑‍💻 Author | 📌 Version |",
        "|:---|:---|:---|:---|"
    ]
    
    for cog in cogs:
        # Link to the folder
        cog_link = f"**[{cog['name']}](https://github.com/cool-aid-man/cool-cogs/tree/main/{cog['folder']})**"
        desc = cog['description'].replace('\n', ' ')
        
        # Format version with backticks
        version_str = f"`v{cog['version']}`" if cog['version'] != "N/A" else "`N/A`"
        
        table_lines.append(f"| {cog_link} | {desc} | {cog['author']} | {version_str} |")
        
    table_content = "\n".join(table_lines)
    
    # Read README and replace
    try:
        with open(readme_path, 'r', encoding='utf-8') as f:
            readme_text = f.read()
    except FileNotFoundError:
        print(f"{readme_path} not found.")
        return

    start_marker = "<!-- COGS_START -->"
    end_marker = "<!-- COGS_END -->"
    
    pattern = re.compile(rf"{start_marker}.*?{end_marker}", re.DOTALL)
    
    if start_marker in readme_text and end_marker in readme_text:
        new_text = pattern.sub(f"{start_marker}\n{table_content}\n{end_marker}", readme_text)
        
        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(new_text)
        print("README updated successfully!")
    else:
        print(f"Could not find the markers {start_marker} and {end_marker} in README.md")

if __name__ == "__main__":
    generate_readme()
