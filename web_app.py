import os
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from chat_app import ChatApp
from laptop_control import LaptopController

# Set API key before initializing
os.environ["GROQ_API_KEY"] = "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"

app = Flask(__name__)
CORS(app)

# Initialize
chat_app = ChatApp()
controller = LaptopController()

@app.route('/')
def index():
    """Serve the web interface"""
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.json
        message = data.get('message', '')
        
        if not message:
            return jsonify({'success': False, 'error': 'No message provided'})
        
        response = chat_app.chat(message)
        return jsonify({'success': True, 'response': response})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/history', methods=['GET'])
def history():
    """Get chat history"""
    try:
        messages = chat_app.get_history(limit=10)
        return jsonify({'success': True, 'history': messages})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/clear', methods=['POST'])
def clear():
    """Clear chat history"""
    try:
        chat_app.command_handler.clear_history(chat_app)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/system', methods=['GET'])
def system_info():
    """Get system information"""
    try:
        battery = controller.get_battery_info()
        cpu = controller.get_cpu_info()
        memory = controller.get_memory_info()
        
        return jsonify({
            'success': True,
            'battery': battery,
            'cpu': cpu,
            'memory': memory
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    print("🚀 Starting Gemy Web App...")
    print("📱 Access from your phone:")
    print("   1. Make sure phone and laptop are on same WiFi")
    print("   2. Open browser on phone")
    print("   3. Go to: http://YOUR_LAPTOP_IP:5000")
    print("\n💡 To find your laptop IP:")
    print("   Windows: ipconfig")
    print("   Look for 'IPv4 Address'")
    print("\n🌐 Local access: http://localhost:5000")
    print("\n" + "="*50 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
