from bs4 import BeautifulSoup

# Simulated HTML content (Mock data)
raw_html = """
<html>
    <body>
        <h1>Hacker Site Welcome</h1>
        <p>Nothing to see here...</p>
        <div class="ad-banner">Annoying Ads</div>
        
        <div id="secret-password">G3M1N1-PR0-M4ST3R</div>
        
        <p>Footer content</p>
    </body>
</html>
"""

# Initialize BeautifulSoup parser
soup = BeautifulSoup(raw_html, 'html.parser')

# Extract text from the specific element ID
# Using .strip() to remove accidental whitespace
secret_code = soup.find(id="secret-password").text.strip()

print(f"🕵️ Target found: {secret_code}")

# Save extraction to a local file
output_file = 'extracted_secret.txt'
print("💾 Saving data to disk...")

# Using UTF-8 encoding to prevent character glitches on Windows
with open(output_file, 'w', encoding='utf-8') as file:
    file.write("MISSION REPORT:\n")
    file.write(f"Secret Code: {secret_code}")

print("✅ File created successfully.")