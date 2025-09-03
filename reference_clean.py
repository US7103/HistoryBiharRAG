import re

# Step 1: Load your cleansed text file
with open("HistoryDB/Vikramashila.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Step 2: Remove reference numbers like [41], [42], etc.
text = re.sub(r'\[\d+\]', '', text)

# Step 3: Fix paragraph breaks
# Collapse multiple newlines to a single newline
text = re.sub(r'\n+', '\n', text)

# Join lines within paragraphs (optional)
# This keeps real paragraphs separated by a single newline
text = re.sub(r'(?<!\n)\n(?!\n)', ' ', text)

# Step 4: Save cleaned text for chunking
with open("HistoryDB/Vikramashila.txt", "w", encoding="utf-8") as f:
    f.write(text)
 
print("✅ Text cleaned and ready for chunking!")
