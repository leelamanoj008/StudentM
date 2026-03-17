from flask import Flask
from flask_login import LoginManager
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

app = Flask(__name__, template_folder='.')

# Secret key for sessions
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

# MongoDB Atlas URI (required)
mongo_uri = os.getenv("MONGODB_URI")

if not mongo_uri:
    raise ValueError("MONGODB_URI environment variable is not set")

app.config["MONGODB_URI"] = mongo_uri

# Initialize database
from shared.database.db_init import init_db
init_db(app)

# Setup login manager
login_manager = LoginManager(app)
login_manager.login_view = 'module1.login'

# Import models after database initialization
from shared.database import models

# Import module routes
from module1_ui.backend.routes import module1_bp
from module2_user_data.backend.routes import module2_bp
from module3_ai_processing.backend.routes import module3_bp
from module4_voice_visual.backend.routes import module4_bp
from module5_reminders.backend.routes import module5_bp

# Register blueprints
app.register_blueprint(module1_bp)
app.register_blueprint(module2_bp)
app.register_blueprint(module3_bp)
app.register_blueprint(module4_bp)
app.register_blueprint(module5_bp)

# User loader for Flask-Login
@login_manager.user_loader
def load_user(user_id):
    try:
        return models.User.objects(id=user_id).first()
    except Exception:
        return None

# Run the Flask app
if __name__ == '__main__':
    
    # Render automatically provides PORT
    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=True
    )