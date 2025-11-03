import os

def search_keyword_in_file(file_path: str, keyword: str):
    """
    Searches for a given keyword inside a text file.
    Returns list of lines containing the keyword with their line numbers.
    """
    if not os.path.exists(file_path):
        return {"success": False, "error": f"File not found: {file_path}"}

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        matches = [
            {"lineNumber": i + 1, "line": line.strip()}
            for i, line in enumerate(lines)
            if keyword.lower() in line.lower()
        ]

        if not matches:
            return {"success": True, "message": f"No matches found for '{keyword}'."}

        return {"success": True, "results": matches}

    except Exception as e:
        return {"success": False, "error": str(e)}
