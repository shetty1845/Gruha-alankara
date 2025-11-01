import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-gruha-alankara'
    UPLOAD_FOLDER = 'static/uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    DATABASE_URI = 'database/designs.db'
    
    # AI Model Settings
    HUGGINGFACE_API_KEY = os.environ.get('HUGGINGFACE_API_KEY', '')
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY', '')
    MODEL_NAME = "gpt2"
    
    # Design Parameters
    STYLE_THEMES = [
        'Modern Minimalist',
        'Scandinavian',
        'Industrial',
        'Bohemian',
        'Contemporary',
        'Traditional',
        'Mid-Century Modern',
        'Farmhouse'
    ]
    
    COLOR_PALETTES = {
        'Modern Minimalist': ['#FFFFFF', '#000000', '#808080', '#C0C0C0'],
        'Scandinavian': ['#FFFFFF', '#F5F5DC', '#87CEEB', '#D2B48C'],
        'Industrial': ['#36454F', '#A9A9A9', '#8B4513', '#2F4F4F'],
        'Bohemian': ['#FF6347', '#FFD700', '#9370DB', '#20B2AA'],
        'Contemporary': ['#2C3E50', '#ECF0F1', '#E74C3C', '#3498DB'],
        'Traditional': ['#8B4513', '#DAA520', '#800020', '#2F4F4F'],
        'Mid-Century Modern': ['#FF6B35', '#004E89', '#F7B801', '#1A535C'],
        'Farmhouse': ['#FFFFF0', '#F5F5DC', '#8B4513', '#556B2F']
    }
