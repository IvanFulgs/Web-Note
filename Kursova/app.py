from flask import Flask, render_template, request, redirect, url_for
from database import db
from models import Note

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///notes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

# Головна сторінка
@app.route('/')
def index():
    notes = Note.query.all()
    return render_template('index.html', notes=notes)

# Створення нотатки
@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        content = request.form['content']
        note = Note(content=content)
        note.generate_public_id()
        db.session.add(note)
        db.session.commit()
        return redirect('/')
    return render_template('create.html')

# Редагування
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    note = Note.query.get_or_404(id)

    if request.method == 'POST':
        note.content = request.form['content']
        db.session.commit()
        return redirect('/')

    return render_template('edit.html', note=note)

# Видалення
@app.route('/delete/<int:id>')
def delete(id):
    note = Note.query.get_or_404(id)
    db.session.delete(note)
    db.session.commit()
    return redirect('/')

# Перегляд по посиланню
@app.route('/note/<public_id>')
def view(public_id):
    note = Note.query.filter_by(public_id=public_id).first_or_404()
    return render_template('view.html', note=note)

if __name__ == '__main__':
    app.run(debug=True)