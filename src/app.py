"""
This module takes care of starting the API Server, Loading the DB and Adding the endpoints
"""
import os
from flask import Flask, request, jsonify, url_for
from flask_cors import CORS
from utils import APIException, generate_sitemap
from datastructures import FamilyStructure
#from models import Person

app = Flask(__name__)
app.url_map.strict_slashes = False
CORS(app)

# create the jackson family object
jackson_family = FamilyStructure("Jackson")

# Handle/serialize errors like a JSON object
@app.errorhandler(APIException)
def handle_invalid_usage(error):
    return jsonify(error.to_dict()), error.status_code

# generate sitemap with all your endpoints
@app.route('/')
def sitemap():
    return generate_sitemap(app)

# --------- MEMBERS API (align with tests) ---------

@app.route('/members', methods=['GET'])
def get_members():
    # GET /members -> list
    return jsonify(jackson_family.get_all_members()), 200


@app.route('/member', methods=['POST'])
def add_member():
    payload = request.get_json(silent=True)
    if not payload:
        return jsonify({"error": "Invalid or missing JSON body"}), 400

    first_name = payload.get("first_name")
    member_id = payload.get("id")
    age = payload.get("age")
    lucky_numbers = payload.get("lucky_numbers")

    missing = []
    if first_name is None: missing.append("first_name")
    if member_id is None: missing.append("id")
    if age is None: missing.append("age")
    if lucky_numbers is None: missing.append("lucky_numbers")
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    if jackson_family.get_member(member_id):
        return jsonify({"error": "A member with this id already exists"}), 400

    created = jackson_family.add_member({
        "id": int(member_id),
        "name": str(first_name),
        "age": int(age),
        "lucky_numbers": list(lucky_numbers),
    })
    return jsonify(created), 200


@app.route('/member/<int:member_id>', methods=['GET'])
def get_member(member_id):
    member = jackson_family.get_member(member_id)
    if not member:
        return jsonify({"error": "Member not found"}), 404

    public= dict(member)
    if "name in public" and "first_name" not in public:
        public["first_name"] = public.pop("name")

    return jsonify(public), 200


@app.route('/member/<int:member_id>', methods=['DELETE'])
def delete_member(member_id):
    if not jackson_family.delete_member(member_id):
        return jsonify({"error": "Member not found"}), 404
    return jsonify({"done": True}), 200


# this only runs if `$ python src/app.py` is executed
if __name__ == '__main__':
    PORT = int(os.environ.get('PORT', 3000))
    app.run(host='0.0.0.0', port=PORT, debug=True)
