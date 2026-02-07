from flask import Flask, request, jsonify
from flask_cors import CORS
from stats import anova_test
from ai_tutor import explain_concept

app = Flask(__name__)
CORS(app)

@app.route('/api/anova', methods=['POST'])
def anova():
    groups = request.json['groups']
    return jsonify(anova_test(groups))

@app.route('/api/explain', methods=['POST'])
def explain():
    topic = request.json['topic']
    return jsonify({'explanation': explain_concept(topic)})

if __name__ == '__main__':
    app.run(debug=True)
