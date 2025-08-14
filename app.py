from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

# Initialize Flask app
app = Flask(__name__, static_folder='static', static_url_path='')

# Database configuration
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'ielts_exam.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db = SQLAlchemy(app)

# Question Model
class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.String(500), nullable=False)
    option_a = db.Column(db.String(200), nullable=False)
    option_b = db.Column(db.String(200), nullable=False)
    option_c = db.Column(db.String(200), nullable=False)
    option_d = db.Column(db.String(200), nullable=False)
    correct_answer = db.Column(db.String(1), nullable=False)  # a, b, c, or d
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'text': self.text,
            'option_a': self.option_a,
            'option_b': self.option_b,
            'option_c': self.option_c,
            'option_d': self.option_d,
            'correct_answer': self.correct_answer
        }

# Create tables
with app.app_context():
    db.create_all()

# Routes

# Default route - serve the frontend
@app.route('/')
def index():
    return app.send_static_file('index.html')

# Admin CRUD routes

# Create a new question
@app.route('/api/questions', methods=['POST'])
def create_question():
    data = request.get_json()
    
    # Validate required fields
    if not all(key in data for key in ('text', 'option_a', 'option_b', 'option_c', 'option_d', 'correct_answer')):
        return jsonify({'error': 'Missing required fields'}), 400
    
    # Validate correct_answer is one of a, b, c, d
    if data['correct_answer'] not in ['a', 'b', 'c', 'd']:
        return jsonify({'error': 'Correct answer must be one of: a, b, c, d'}), 400
    
    question = Question(
        text=data['text'],
        option_a=data['option_a'],
        option_b=data['option_b'],
        option_c=data['option_c'],
        option_d=data['option_d'],
        correct_answer=data['correct_answer']
    )
    
    db.session.add(question)
    db.session.commit()
    
    return jsonify({'message': 'Question created successfully', 'id': question.id}), 201

# Get all questions
@app.route('/api/questions', methods=['GET'])
def get_questions():
    questions = Question.query.all()
    return jsonify([question.to_dict() for question in questions])

# Get a specific question
@app.route('/api/questions/<int:id>', methods=['GET'])
def get_question(id):
    question = Question.query.get_or_404(id)
    return jsonify(question.to_dict())

# Update a question
@app.route('/api/questions/<int:id>', methods=['PUT'])
def update_question(id):
    question = Question.query.get_or_404(id)
    data = request.get_json()
    
    # Update fields if provided
    if 'text' in data:
        question.text = data['text']
    if 'option_a' in data:
        question.option_a = data['option_a']
    if 'option_b' in data:
        question.option_b = data['option_b']
    if 'option_c' in data:
        question.option_c = data['option_c']
    if 'option_d' in data:
        question.option_d = data['option_d']
    if 'correct_answer' in data:
        if data['correct_answer'] in ['a', 'b', 'c', 'd']:
            question.correct_answer = data['correct_answer']
        else:
            return jsonify({'error': 'Correct answer must be one of: a, b, c, d'}), 400
    
    db.session.commit()
    return jsonify({'message': 'Question updated successfully', 'question': question.to_dict()})

# Delete a question
@app.route('/api/questions/<int:id>', methods=['DELETE'])
def delete_question(id):
    question = Question.query.get_or_404(id)
    db.session.delete(question)
    db.session.commit()
    return jsonify({'message': 'Question deleted successfully'})

# User routes

# Get random questions for exam
@app.route('/api/exam/questions', methods=['GET'])
def get_exam_questions():
    # Get all questions and randomize order
    questions = Question.query.all()
    
    # Convert to list and shuffle
    import random
    questions_list = list(questions)
    random.shuffle(questions_list)
    
    # Remove correct answers for exam
    exam_questions = []
    for question in questions_list:
        exam_questions.append({
            'id': question.id,
            'text': question.text,
            'option_a': question.option_a,
            'option_b': question.option_b,
            'option_c': question.option_c,
            'option_d': question.option_d
        })
    
    return jsonify(exam_questions)

# Submit exam answers and get results
@app.route('/api/exam/submit', methods=['POST'])
def submit_exam():
    data = request.get_json()
    answers = data.get('answers', {})
    
    # Get all questions
    questions = Question.query.all()
    
    total_questions = len(questions)
    correct_answers = 0
    
    # Check each answer
    for question in questions:
        question_id = str(question.id)
        if question_id in answers and answers[question_id] == question.correct_answer:
            correct_answers += 1
    
    # Calculate percentage
    percentage = (correct_answers / total_questions * 100) if total_questions > 0 else 0
    
    return jsonify({
        'total_questions': total_questions,
        'correct_answers': correct_answers,
        'percentage': round(percentage, 2)
    })

if __name__ == '__main__':
    app.run(debug=True)