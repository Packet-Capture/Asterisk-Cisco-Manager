from flask import Blueprint, jsonify, request, current_app
from services.config_generator import ConfigGenerator
import os

api_bp = Blueprint('api', __name__)

@api_bp.route('/status')
def status():
    # Check services
    tftp_status = "Running" if current_app.tftp_service.running else "Stopped"
    ami_status = "Connected" if current_app.asterisk_service.connected else "Disconnected"
    
    return jsonify({
        "status": "online",
        "tftp": tftp_status,
        "asterisk": ami_status
    })

@api_bp.route('/phones', methods=['GET'])
def list_phones():
    output_dir = current_app.config['UPLOAD_FOLDER']
    phones = []
    if os.path.exists(output_dir):
        for f in os.listdir(output_dir):
            if f.startswith("SEP") and f.endswith(".cnf.xml"):
                phones.append({"filename": f, "mac": f[3:-8]})
    return jsonify(phones)

@api_bp.route('/phones', methods=['POST'])
def provision_phone():
    data = request.form
    mac = data.get('mac')
    extension = data.get('extension')
    firmware = data.get('firmware')
    
    if not mac or not extension:
        return jsonify({"error": "Missing MAC or Extension"}), 400

    generator = ConfigGenerator(current_app.config['UPLOAD_FOLDER'])
    # In a real scenario, Server IP would come from settings
    filepath = generator.generate_config(mac, extension, "192.168.1.10", firmware)
    
    return jsonify({"message": f"Config generated for {mac}", "path": filepath})

@api_bp.route('/asterisk/reload', methods=['POST'])
def reload_asterisk():
    result = current_app.asterisk_service.reload_configs()
    return jsonify({"message": "Reload command sent", "result": result})

@api_bp.route('/firmware', methods=['POST'])
def upload_firmware():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    
    if file:
        filename = file.filename
        file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
        return jsonify({"message": f"File {filename} uploaded successfully"})
