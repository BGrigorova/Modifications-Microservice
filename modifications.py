from flask import Flask, request, jsonify
import csv

app = Flask(__name__)


def load_modifications():
    """Load modifications from CSV into a dictionary keyed by item name."""
    data = {}
    with open('modifications.csv', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            key = row['item'].strip().lower()
            entry = {
                'modification': row['modification'].strip(),
                'result': row['result'].strip()
            }
            data.setdefault(key, []).append(entry)
    return data


mod_data = load_modifications()


@app.route('/modifications', methods=['GET'])
def get_modifications():
    item_name = request.args.get('menu_item_name', '').strip().lower()
    if item_name in mod_data:
        return jsonify({"item": item_name, "modifications": mod_data[item_name]})
    else:
        return jsonify({"error": "Item not found"}), 404


if __name__ == '__main__':
    app.run(port=5004)
