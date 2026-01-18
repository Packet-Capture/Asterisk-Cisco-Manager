from flask import Flask, render_template
from routes.ui import ui_bp
from routes.api import api_bp
from services.tftp_service import TFTPService
from services.asterisk_service import AsteriskService
import os

app = Flask(__name__)
app.secret_key = 'supersecretkey' # Change in production
app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), 'output')

# Initialize Services
tftp_service = TFTPService(root_dir=app.config['UPLOAD_FOLDER'])
asterisk_service = AsteriskService()

app.tftp_service = tftp_service
app.asterisk_service = asterisk_service

# Register Blueprints
app.register_blueprint(ui_bp)
app.register_blueprint(api_bp, url_prefix='/api')

# Start TFTP Server in background
tftp_service.start_server()

if __name__ == '__main__':
    # Ensure output directory exists
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])
        
    app.run(host='0.0.0.0', port=5000, debug=True)
