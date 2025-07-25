from flask import Flask, render_template, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import pytz

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///time.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class TimeLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.String(100), nullable=False)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/time')
def get_time():
    india_time = datetime.now(pytz.timezone('Asia/Kolkata')).strftime('%H:%M:%S')
    log = TimeLog(timestamp=india_time)
    db.session.add(log)
    db.session.commit()
    return jsonify({'time': india_time})

if __name__ == '__main__':
    app.run(debug=True)