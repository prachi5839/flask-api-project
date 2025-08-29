from flask import Flask, request, jsonify

app = Flask(__name__)

# Your details
FULL_NAME = "prachi"       # lowercase
DOB = "05082005"           # example: ddmmyyyy (replace with your actual DOB)
EMAIL = "prachi5839.k@gmail.com"
ROLL_NUMBER = "22BEE0132"

@app.route('/bfhl', methods=['POST'])
def process_data():
    try:
        data = request.get_json()
        arr = data.get("data", [])

        # Categorize
        even_numbers = [x for x in arr if x.isdigit() and int(x) % 2 == 0]
        odd_numbers = [x for x in arr if x.isdigit() and int(x) % 2 != 0]
        alphabets = [x.upper() for x in arr if x.isalpha()]
        special_chars = [x for x in arr if not x.isalnum()]

        # Sum of numbers
        numbers = [int(x) for x in arr if x.isdigit()]
        total_sum = str(sum(numbers))

        # Concatenation (reverse, alternating caps)
        concat_string = ""
        alpha_str = "".join([x for x in arr if x.isalpha()])
        rev = alpha_str[::-1]
        for i, ch in enumerate(rev):
            concat_string += ch.upper() if i % 2 == 0 else ch.lower()

        result = {
            "is_success": True,
            "user_id": f"{FULL_NAME}_{DOB}",
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "even_numbers": even_numbers,
            "odd_numbers": odd_numbers,
            "alphabets": alphabets,
            "special_characters": special_chars,
            "sum": total_sum,
            "concat_string": concat_string
        }

        return jsonify(result), 200

    except Exception as e:
        return jsonify({"is_success": False, "error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
