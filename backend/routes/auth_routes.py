from flask import Blueprint, request, jsonify
from db.models import db, User
from security.jwt_handler import generate_token
from werkzeug.security import generate_password_hash, check_password_hash

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    user = User.query.filter_by(username=username).first()
    
    if user and check_password_hash(user.password_hash, password):
        token = generate_token(user.id, user.role)
        return jsonify({'token': token, 'role': user.role})
    
    return jsonify({'error': 'Invalid credentials'}), 401

@auth_bp.route('/register', methods=['POST'])
def register():
    # Admin only or initial setup
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    role = data.get('role', 'operator')
    
    if User.query.filter_by(username=username).first():
        return jsonify({'error': 'User already exists'}), 400
        
    hashed_pw = generate_password_hash(password)
    new_user = User(username=username, password_hash=hashed_pw, role=role)
    
    db.session.add(new_user)
    db.session.commit()
    
    return jsonify({'message': 'User registered successfully'}), 201
