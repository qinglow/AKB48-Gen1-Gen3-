from flask import Blueprint, jsonify, request
import models

bp = Blueprint('routes', __name__)

@bp.route('/', methods=['GET'])
def index():
    return jsonify({
        "message": "Welcome to the AKB48 Member API!",
        "endpoints": {
            "all_members": "/members",
            "filter_by_team": "/members?team=Team A",
            "member_details": "/members/<id>",
            "add_member": "POST /members"
        }
    }), 200

@bp.route('/members', methods=['GET'])
def get_members():
    team = request.args.get('team')
    members = models.get_all_members(team)
    return jsonify(members), 200

@bp.route('/members/<int:member_id>', methods=['GET'])
def get_member(member_id):
    member = models.get_member_by_id(member_id)
    if member:
        return jsonify(member), 200
    return jsonify({"error": "Member not found"}), 404

@bp.route('/members', methods=['POST'])
def create_member():
    data = request.get_json()
    if not data or not all(k in data for k in ("name", "team", "generation")):
        return jsonify({"error": "Missing required fields"}), 400

    member_id = models.add_member(data['name'], data['team'], data['generation'])
    return jsonify({"message": "Member added successfully", "id": member_id}), 201

@bp.route('/senbatsu', methods=['GET'])
def get_senbatsu():
    senbatsu = models.get_all_senbatsu()
    return jsonify(senbatsu), 200

@bp.route('/senbatsu/<int:senbatsu_id>/members', methods=['GET'])
def get_senbatsu_members(senbatsu_id):
    members = models.get_members_by_senbatsu(senbatsu_id)
    return jsonify(members), 200

@bp.route('/members/rankings', methods=['GET'])
def get_member_rankings():
    rankings = models.get_member_rankings()
    return jsonify(rankings), 200