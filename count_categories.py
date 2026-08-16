import re

with open('/home/ubuntu/awesome-ai-1000/README.md', 'r') as f:
    content = f.read()

categories = [
    "Agentic AI Frameworks",
    "Generative AI & LLM Ecosystem",
    "Computer Vision & Multimodal",
    "Machine Learning & Data Science",
    "Developer Tooling & DevOps",
    "Education & Curated Lists",
    "Miscellaneous / New Discoveries",
    "Game-Changing Mashup Ideas"
]

counts = {}
for i in range(len(categories)):
    start_marker = f"## {categories[i]}"
    end_marker = f"## {categories[i+1]}" if i+1 < len(categories) else None
    
    start_idx = content.find(start_marker)
    if start_idx == -1:
        counts[categories[i]] = 0
        continue
        
    end_idx = content.find(end_marker, start_idx) if end_marker else len(content)
    section = content[start_idx:end_idx]
    
    # Count rows in tables (lines starting with | and containing a link)
    repos = re.findall(r'^\|.*\[.*\]\(http.*\).*\|', section, re.MULTILINE)
    counts[categories[i]] = len(repos)

print(counts)
