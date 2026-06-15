from flask import Flask, render_template, request, jsonify, send_file, redirect, url_for
import os, json
from modules.executive_summary import get_executive_summary_data
from modules.ai_solution import get_ai_solution_data
from modules.market_analysis import get_market_analysis_data
from modules.implementation_plan import get_implementation_plan_data
from modules.financial_model import get_financial_model_data
from modules.docx_generator import generate_business_plan

app = Flask(__name__)
app.config['OUTPUT_DIR'] = os.path.join(os.path.dirname(__file__), 'output')
os.makedirs(app.config['OUTPUT_DIR'], exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/module/<int:module_id>')
def module_view(module_id):
    modules = {
        1: ('executive_summary', 'Executive Summary'),
        2: ('ai_solution', 'AI Solution & Tech Stack'),
        3: ('market_analysis', 'Market Analysis'),
        4: ('implementation_plan', 'Implementation Plan'),
        5: ('financial_model', 'Financial Model / ROI'),
    }
    if module_id not in modules:
        return redirect(url_for('index'))
    template_name, title = modules[module_id]
    return render_template(f'modules/{template_name}.html', module_id=module_id, title=title)

@app.route('/api/module/<int:module_id>/data')
def module_data(module_id):
    data_map = {
        1: get_executive_summary_data,
        2: get_ai_solution_data,
        3: get_market_analysis_data,
        4: get_implementation_plan_data,
        5: get_financial_model_data,
    }
    if module_id in data_map:
        return jsonify(data_map[module_id]())
    return jsonify({'error': 'Module not found'}), 404

@app.route('/api/generate', methods=['POST'])
def generate():
    payload = request.json or {}
    participant_name = payload.get('participant_name', 'Participant').strip() or 'Participant'
    try:
        output_path = generate_business_plan(participant_name, app.config['OUTPUT_DIR'])
        filename = os.path.basename(output_path)
        return jsonify({'success': True, 'filename': filename})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/download/<filename>')
def download(filename):
    filepath = os.path.join(app.config['OUTPUT_DIR'], filename)
    if not os.path.exists(filepath):
        return jsonify({'error': 'File not found'}), 404
    return send_file(filepath, as_attachment=True, download_name=filename,
                     mimetype='application/vnd.openxmlformats-officedocument.wordprocessingml.document')

@app.route('/preview')
def preview():
    return render_template('preview.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
