from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, send_from_directory
import os
from werkzeug.utils import secure_filename
from config import Config
from tools.room_analyzer import RoomAnalyzer
from tools.style_suggester import StyleSuggester
from tools.furniture_optimizer import FurnitureOptimizer
from tools.budget_planner import BudgetPlanner
from tools.design_catalog import DesignCatalog
from agents.interior_agent import InteriorDesignAgent
import json
from datetime import datetime

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Ensure required directories exist
required_dirs = [
    app.config['UPLOAD_FOLDER'],
    'database',
    'static/css',
    'static/js',
    'templates'
]

for directory in required_dirs:
    os.makedirs(directory, exist_ok=True)
    print(f"✓ Directory checked/created: {directory}")

# Initialize tools and agents
print("\n🔧 Initializing AI Tools...")
room_analyzer = RoomAnalyzer()
print("✓ Room Analyzer initialized")

style_suggester = StyleSuggester()
print("✓ Style Suggester initialized")

furniture_optimizer = FurnitureOptimizer()
print("✓ Furniture Optimizer initialized")

budget_planner = BudgetPlanner()
print("✓ Budget Planner initialized")

design_catalog = DesignCatalog(app.config['DATABASE_URI'])
print("✓ Design Catalog initialized")

interior_agent = InteriorDesignAgent(
    room_analyzer,
    style_suggester,
    furniture_optimizer,
    budget_planner,
    design_catalog
)
print("✓ Interior Design Agent initialized\n")

def allowed_file(filename):
    """Check if uploaded file has allowed extension"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

# ==========================================
# Core Routes
# ==========================================

@app.route('/')
def index():
    """Homepage with feature cards and style gallery"""
    return render_template('index.html', 
                         styles=app.config['STYLE_THEMES'])

@app.route('/analyze', methods=['GET', 'POST'])
def analyze():
    """Room analysis page - Upload and analyze room photos"""
    if request.method == 'POST':
        # Check if file was uploaded
        if 'room_image' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['room_image']
        
        # Check if file was selected
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Validate and save file
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{timestamp}_{filename}"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            try:
                file.save(filepath)
                print(f"✓ File saved: {filepath}")
                
                # Analyze room using AI
                analysis = room_analyzer.analyze_room(filepath)
                print(f"✓ Analysis complete")
                
                return jsonify({
                    'success': True,
                    'analysis': analysis,
                    'image_path': filepath,
                    'filename': filename
                })
            except Exception as e:
                print(f"❌ Error analyzing room: {str(e)}")
                return jsonify({
                    'success': False,
                    'error': str(e)
                }), 500
        else:
            return jsonify({'error': 'Invalid file type. Allowed: PNG, JPG, JPEG, GIF'}), 400
    
    return render_template('analyze.html')

@app.route('/design-view')
def design_view():
    """Design Studio - Main design interface"""
    return render_template('design.html')

@app.route('/design', methods=['POST'])
def generate_design():
    """Generate AI-powered interior design"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Prepare room data
        room_data = {
            'image_path': data.get('image_path'),
            'dimensions': data.get('dimensions', {
                'width': 12,
                'length': 15,
                'height': 9,
                'unit': 'feet'
            }),
            'style_preference': data.get('style', 'Modern Minimalist'),
            'budget': data.get('budget', 5000),
            'room_type': data.get('room_type', 'living room')
        }
        
        print(f"\n🎨 Generating design for {room_data['room_type']} in {room_data['style_preference']} style...")
        
        # Generate design using AI agent
        design_result = interior_agent.create_design(room_data)
        
        print(f"✓ Design generation complete\n")
        
        return jsonify({
            'success': True,
            'design': design_result
        })
    
    except Exception as e:
        print(f"❌ Error in generate_design: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ==========================================
# AR & Visualization Routes
# ==========================================

@app.route('/ar-viewer')
def ar_viewer():
    """3D Model Viewer with AR support"""
    return render_template('ar_viewer.html')

@app.route('/live-ar-camera')
def live_ar_camera():
    """Live AR Camera with real-time furniture placement"""
    return render_template('live_ar_camera.html')

@app.route('/camera-test')
def camera_test():
    """Camera access testing page"""
    return render_template('camera_test.html')

# ==========================================
# Design Catalog Routes
# ==========================================

@app.route('/catalog')
def catalog():
    """View saved designs catalog"""
    try:
        designs = design_catalog.get_all_designs()
        print(f"✓ Loaded {len(designs)} designs from catalog")
        return render_template('catalog.html', designs=designs)
    except Exception as e:
        print(f"❌ Error loading catalog: {str(e)}")
        return render_template('catalog.html', designs=[])

@app.route('/save-design', methods=['POST'])
def save_design():
    """Save design to catalog"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Validate required fields
        if 'title' not in data:
            data['title'] = f"Design {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        
        design_id = design_catalog.save_design(data)
        print(f"✓ Design saved with ID: {design_id}")
        
        return jsonify({
            'success': True,
            'design_id': design_id
        })
    except Exception as e:
        print(f"❌ Error saving design: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/get-design/<int:design_id>', methods=['GET'])
def get_design(design_id):
    """Get a specific design by ID"""
    try:
        design = design_catalog.get_design(design_id)
        if design:
            print(f"✓ Retrieved design ID: {design_id}")
            return jsonify({
                'success': True,
                'design': design
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Design not found'
            }), 404
    except Exception as e:
        print(f"❌ Error getting design: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/delete-design/<int:design_id>', methods=['DELETE'])
def delete_design(design_id):
    """Delete a design from catalog"""
    try:
        success = design_catalog.delete_design(design_id)
        if success:
            print(f"✓ Design {design_id} deleted")
            return jsonify({
                'success': True,
                'message': 'Design deleted successfully'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Design not found'
            }), 404
    except Exception as e:
        print(f"❌ Error deleting design: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/update-design/<int:design_id>', methods=['PUT'])
def update_design(design_id):
    """Update an existing design"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        success = design_catalog.update_design(design_id, data)
        
        if success:
            print(f"✓ Design {design_id} updated")
            return jsonify({
                'success': True,
                'message': 'Design updated successfully'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Design not found'
            }), 404
    except Exception as e:
        print(f"❌ Error updating design: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ==========================================
# AI Tool API Routes
# ==========================================

@app.route('/get-style-suggestions', methods=['POST'])
def get_style_suggestions():
    """Get AI-powered style suggestions"""
    try:
        data = request.get_json()
        preferences = data.get('preferences', '')
        suggestions = style_suggester.suggest_styles(preferences)
        
        return jsonify({
            'success': True,
            'suggestions': suggestions
        })
    except Exception as e:
        print(f"❌ Error getting style suggestions: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/optimize-furniture', methods=['POST'])
def optimize_furniture():
    """Get furniture placement optimization"""
    try:
        data = request.get_json()
        room_dimensions = data.get('dimensions', {
            'width': 12,
            'length': 15,
            'height': 9,
            'unit': 'feet'
        })
        style = data.get('style', 'Modern Minimalist')
        
        optimization = furniture_optimizer.optimize_placement(room_dimensions, style)
        
        return jsonify({
            'success': True,
            'optimization': optimization
        })
    except Exception as e:
        print(f"❌ Error optimizing furniture: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/budget-plan', methods=['POST'])
def create_budget_plan():
    """Create budget allocation plan"""
    try:
        data = request.get_json()
        budget = data.get('budget', 5000)
        style = data.get('style', 'Modern Minimalist')
        
        plan = budget_planner.create_plan(budget, style)
        
        return jsonify({
            'success': True,
            'plan': plan
        })
    except Exception as e:
        print(f"❌ Error creating budget plan: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ==========================================
# Static File Routes
# ==========================================

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# ==========================================
# Error Handlers
# ==========================================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('index.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    print(f"❌ 500 Error: {str(error)}")
    return jsonify({
        'error': 'Internal server error',
        'message': str(error)
    }), 500

@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file too large errors"""
    return jsonify({
        'error': 'File too large',
        'message': 'Maximum file size is 16MB'
    }), 413

# ==========================================
# Health Check & Info Routes
# ==========================================

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'version': '1.0.0',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/info')
def api_info():
    """API information endpoint"""
    return jsonify({
        'name': 'Gruha Alankara API',
        'version': '1.0.0',
        'endpoints': {
            'design': '/design',
            'analyze': '/analyze',
            'catalog': '/catalog',
            'ar_viewer': '/ar-viewer',
            'live_ar': '/live-ar-camera'
        },
        'features': [
            'AI-powered design generation',
            'Room analysis',
            'Furniture optimization',
            'Budget planning',
            'AR visualization',
            'Design catalog'
        ]
    })

# ==========================================
# Development Helpers
# ==========================================

@app.route('/debug/session')
def debug_session():
    """Debug session information (development only)"""
    if app.debug:
        return jsonify({
            'upload_folder': app.config['UPLOAD_FOLDER'],
            'database': app.config['DATABASE_URI'],
            'styles': app.config['STYLE_THEMES']
        })
    return jsonify({'error': 'Debug mode not enabled'}), 403

# ==========================================
# Main Entry Point
# ==========================================

if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("🏡  GRUHA ALANKARA - AI INTERIOR STYLIST")
    print("=" * 60)
    print("Starting Flask application...")
    print(f"📁 Upload folder: {app.config['UPLOAD_FOLDER']}")
    print(f"💾 Database: {app.config['DATABASE_URI']}")
    print(f"🎨 Available styles: {len(app.config['STYLE_THEMES'])}")
    print("=" * 60)
    
    # Check if running with HTTPS
    use_https = os.getenv('USE_HTTPS', 'false').lower() == 'true'
    
    if use_https:
        try:
            import ssl
            context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            context.load_cert_chain('cert.pem', 'key.pem')
            
            print("🔒 HTTPS Mode: ENABLED")
            print("📡 Server: https://0.0.0.0:5000")
            print("⚠️  Using self-signed certificate")
            print("=" * 60)
            
            app.run(debug=True, host='0.0.0.0', port=5000, ssl_context=context)
            
        except FileNotFoundError:
            print("⚠️  SSL Certificate Error!")
            print("📝 Generate certificates with:")
            print("   openssl req -x509 -newkey rsa:4096 -nodes -out cert.pem -keyout key.pem -days 365")
            print("\n🌐 Falling back to HTTP mode...")
            print("📡 Server: http://0.0.0.0:5000")
            print("⚠️  Camera features require HTTPS")
            print("💡 Use ngrok: ngrok http 5000")
            print("=" * 60)
            
            app.run(debug=True, host='0.0.0.0', port=5000)
            
    else:
        print("🌐 HTTP Mode: ENABLED")
        print("📡 Server: http://0.0.0.0:5000")
        print("📡 Local: http://127.0.0.1:5000")
        print("\n⚠️  Camera features require HTTPS!")
        print("💡 Quick Solution:")
        print("   1. Install ngrok: https://ngrok.com/download")
        print("   2. Run: ngrok http 5000")
        print("   3. Use the https:// URL provided")
        print("\n🎯 Available Routes:")
        print("   • Home:          http://127.0.0.1:5000/")
        print("   • Analyze:       http://127.0.0.1:5000/analyze")
        print("   • Design Studio: http://127.0.0.1:5000/design-view")
        print("   • My Catalog:    http://127.0.0.1:5000/catalog")
        print("   • AR Viewer:     http://127.0.0.1:5000/ar-viewer")
        print("   • Live AR:       http://127.0.0.1:5000/live-ar-camera")
        print("=" * 60)
        print("✨ Ready to transform spaces with AI!")
        print("🛑 Press CTRL+C to quit")
        print("=" * 60 + "\n")
        
        app.run(debug=True, host='0.0.0.0', port=5000)
