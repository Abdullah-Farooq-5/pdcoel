from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import requests

app = Flask(__name__, template_folder='/home/abdullah/templates')
CORS(app)

SOLR_URL = "http://localhost:8983/solr/students/select"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search')
def search():
    raw_q = request.args.get('q', '').strip()
    
    if not raw_q or raw_q == '*:*':
        q = '*:*'
    else:
        q = f'name:{raw_q}* OR department:{raw_q}*'

    params = {
        'q': q,
        'wt': 'json',
        'rows': request.args.get('rows', 10),
        'start': request.args.get('start', 0),
        'facet': 'true',
        'facet.field': 'department',
        'facet.mincount': '1',
        'hl': 'true',
        'hl.fl': 'name,department',
        'hl.simple.pre': '<mark>',
        'hl.simple.post': '</mark>',
    }
    if request.args.get('sort'):
        params['sort'] = request.args.get('sort')
    if request.args.getlist('fq'):
        params['fq'] = request.args.getlist('fq')

    try:
        resp = requests.get(SOLR_URL, params=params)
        return jsonify(resp.json())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
