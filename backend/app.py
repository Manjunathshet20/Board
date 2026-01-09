from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_cors import CORS
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import re

app = Flask(__name__)
app.secret_key = 'your-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['WTF_CSRF_CHECK_DEFAULT'] = False  # Disable WTForm CSRF (we'll handle separately)

# Security
CORS(app, supports_credentials=True, origins=['http://localhost:3000'])
csrf = CSRFProtect(app)
bcrypt = Bcrypt(app)
db = SQLAlchemy(app)
limiter = Limiter(app=app, key_func=get_remote_address)

# ----------- Models -----------
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    company = db.Column(db.String(200), nullable=False)
    employees = db.Column(db.String(50), nullable=False)
    job_level = db.Column(db.String(100), nullable=False)
    job_function = db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(150), nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())

# ----------- Routes -----------

@app.route("/api/register", methods=["POST"])
@limiter.limit("5 per minute")
def register():
    data = request.json
    
    # Extract all form fields
    first_name = data.get('firstName')
    last_name = data.get('lastName')
    email = data.get('email')
    phone = data.get('phone')
    company = data.get('company')
    employees = data.get('employees')
    job_level = data.get('jobLevel')
    job_function = data.get('jobFunction')
    country = data.get('country')

    # Validate required fields
    required_fields = [first_name, last_name, email, phone, company, employees, job_level, job_function, country]
    if not all(required_fields):
        return jsonify({"error": "All fields are required"}), 400

    # Validate email format
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return jsonify({"error": "Invalid email format"}), 400

    # Check if email already exists
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "Email already registered"}), 400

    # Set default password
    default_password = "Welcom@123"
    hashed_pw = bcrypt.generate_password_hash(default_password).decode('utf-8')
    
    # Create new user with all fields
    new_user = User(
        first_name=first_name,
        last_name=last_name,
        email=email,
        phone=phone,
        company=company,
        employees=employees,
        job_level=job_level,
        job_function=job_function,
        country=country,
        password=hashed_pw
    )
    
    db.session.add(new_user)
    db.session.commit()

    return jsonify({
        "message": "Registration successful!",
        "default_password": "Welcom@123"
    }), 201

@app.route("/api/check-email", methods=["POST"])
@limiter.limit("10 per minute")
def check_email():
    data = request.json
    email = data.get('email')
    
    if not email:
        return jsonify({"error": "Email is required"}), 400
    
    user = User.query.filter_by(email=email).first()
    if user:
        return jsonify({
            "exists": True,
            "message": "User found. Please enter your password.",
            "default_password": "Welcom@123"
        }), 200
    else:
        return jsonify({
            "exists": False,
            "message": "User not found. Please create an account first."
        }), 404

@app.route("/api/login", methods=["POST"])
@limiter.limit("10 per minute")
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    user = User.query.filter_by(email=email).first()
    if not user or not bcrypt.check_password_hash(user.password, password):
        return jsonify({"error": "Invalid email or password"}), 401
    
    # Return user info (excluding password)
    user_info = {
        "id": user.id,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "email": user.email,
        "company": user.company,
        "created_at": user.created_at.isoformat() if user.created_at else None
    }
    
    return jsonify({
        "message": "Login successful!",
        "user": user_info
    }), 200

@app.route("/api/update-profile", methods=["PUT"])
@limiter.limit("5 per minute")
def update_profile():
    data = request.json
    
    # Extract all form fields
    first_name = data.get('firstName')
    last_name = data.get('lastName')
    email = data.get('email')
    phone = data.get('phone')
    company = data.get('company')
    employees = data.get('employees')
    job_level = data.get('jobLevel')
    job_function = data.get('jobFunction')
    country = data.get('country')
    user_id = data.get('userId')

    if not user_id:
        return jsonify({"error": "User ID is required"}), 400

    # Validate required fields
    required_fields = [first_name, last_name, email, phone, company, employees, job_level, job_function, country]
    if not all(required_fields):
        return jsonify({"error": "All fields are required"}), 400

    # Validate email format
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return jsonify({"error": "Invalid email format"}), 400

    # Find user
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    # Check if email is being changed and if it's already taken by another user
    if user.email != email:
        existing_user = User.query.filter_by(email=email).first()
        if existing_user and existing_user.id != user_id:
            return jsonify({"error": "Email already taken by another user"}), 400

    # Update user fields
    user.first_name = first_name
    user.last_name = last_name
    user.email = email
    user.phone = phone
    user.company = company
    user.employees = employees
    user.job_level = job_level
    user.job_function = job_function
    user.country = country
    
    db.session.commit()

    # Return updated user info
    user_info = {
        "id": user.id,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "email": user.email,
        "phone": user.phone,
        "company": user.company,
        "employees": user.employees,
        "job_level": user.job_level,
        "job_function": user.job_function,
        "country": user.country,
        "created_at": user.created_at.isoformat() if user.created_at else None
    }

    return jsonify({
        "message": "Profile updated successfully!",
        "user": user_info
    }), 200

@app.route("/api/change-password", methods=["PUT"])
@limiter.limit("5 per minute")
def change_password():
    data = request.json
    
    user_id = data.get('userId')
    current_password = data.get('currentPassword')
    new_password = data.get('newPassword')

    if not all([user_id, current_password, new_password]):
        return jsonify({"error": "All fields are required"}), 400

    if len(new_password) < 6:
        return jsonify({"error": "New password must be at least 6 characters long"}), 400

    # Find user
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    # Verify current password
    if not bcrypt.check_password_hash(user.password, current_password):
        return jsonify({"error": "Current password is incorrect"}), 400

    # Update password
    hashed_new_password = bcrypt.generate_password_hash(new_password).decode('utf-8')
    user.password = hashed_new_password
    db.session.commit()

    return jsonify({
        "message": "Password changed successfully!"
    }), 200

@app.route("/api/user/<int:user_id>", methods=["GET"])
@limiter.limit("10 per minute")
def get_user(user_id):
    """Get user data by ID"""
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    user_info = {
        "id": user.id,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "email": user.email,
        "phone": user.phone,
        "company": user.company,
        "employees": user.employees,
        "job_level": user.job_level,
        "job_function": user.job_function,
        "country": user.country,
        "created_at": user.created_at.isoformat() if user.created_at else None
    }

    return jsonify(user_info), 200

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
