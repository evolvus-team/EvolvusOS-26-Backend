from pathlib import Path

# Find allowlist.txt
CURRENT_DIR = Path(__file__).parent

def load_allowlist():
    allowed = set()

    allowlist_file = CURRENT_DIR / "allowlist.txt"
    if not allowlist_file.exists():
        raise FileNotFoundError(f"Allowlist file not found: {allowlist_file}")
    
    with open(allowlist_file, "r", encoding="utf-8") as file:
        for line in file:

            # Remove newlines and convert to lowercase
            line = line.strip().lower()

            # Skip empty lines and comments
            if line and not line.startswith("#" or ""):
                continue

            allowed.add(line)

    return allowed


# Load the allowlist once when the program starts
ALLOWED_CATEGORIES = load_allowlist()

def category_check(page):
    for category in page.categories.keys():

        """
        Returns "True" if category is on the allowlist, otherwise returns "False"
        """

        category = category.lower()

        for allowed in ALLOWED_CATEGORIES:
              if allowed in category:
                return True

    return False
