from flask import Flask, request, jsonify
from utils.search_tool import search_keyword_in_file

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to the MCP Keyword Search Server!",
        "available_routes": ["/search"]
    })

@app.route("/search", methods=["POST"])
def search_keyword():
    """
    POST endpoint to search for a keyword within a file.
    Example JSON body:
    {
        "filePath": "sample.txt",
        "keyword": "test"
    }
    """
    data = request.get_json()
    file_path = data.get("filePath")
    keyword = data.get("keyword")

    if not file_path or not keyword:
        return jsonify({
            "success": False,
            "error": "Both 'filePath' and 'keyword' fields are required."
        }), 400

    result = search_keyword_in_file(file_path, keyword)
    return jsonify(result)

if __name__ == "__main__":
    app.run(port=5000, debug=True)
