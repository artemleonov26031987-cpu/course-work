import random
from pathlib import Path
from flask import Flask, render_template, request, redirect, make_response
from database import init_db,get_all_task,add_task,delete_task,complete_task,get_id_task, edit_task
app=Flask(__name__)
init_db()

def validation(text):
    if not text:
        return False
    elif len(text)>100:
        return False
    else:
        return True


def get_images():
    folder = Path(app.static_folder) / 'images'
    if not folder.is_dir():
        return []
    return [file.name for file in folder.iterdir()
            if file.is_file() and file.suffix.lower() in {'.jpg', '.jpeg', '.png', '.webp'}]


@app.route('/')
def index():
    status=request.args.get('status')
    tasks=get_all_task(status)
    images = get_images()
    previous = request.cookies.get('gallery', '').split('|')
    available = [name for name in images if name not in previous]
    count = min(random.randint(7, 9), len(images))
    photos = random.sample(available, min(count, len(available)))
    if len(photos) < count:
        remaining = [name for name in images if name not in photos]
        photos.extend(random.sample(remaining, count - len(photos)))

    response = make_response(render_template('site.html', tasks=tasks, status=status, photos=photos))
    response.set_cookie('gallery', '|'.join(photos), samesite='Lax', httponly=True)
    response.vary.add('Cookie')
    return response

@app.route('/add', methods=['POST'])
def add():
    task=request.form['task_text'].strip()
    if validation(task) is True:
        add_task(task)
        return redirect('/')
    else:
        return "Неверное поле ввода", 400

@app.route('/delete/<int:task_id>', methods=['POST'])
def delete(task_id):
    delete_task(task_id)
    return redirect('/')

@app.route('/complete/<int:task_id>', methods=['POST'])
def complete(task_id):
    complete_task(task_id)
    return redirect('/')

@app.route('/edit/<int:task_id>', methods=['POST','GET'])
def edit(task_id):
    task=get_id_task(task_id)
    if task is None:
        return "Задача не найдена", 404
    if request.method=="POST":
        new_text=request.form['task_text'].strip()
        if validation(new_text) is True:
            edit_task(new_text,task_id)
            return redirect('/')
        return "Неверное поле ввода", 400
    return render_template('edit.html', task=task)
    
if __name__=="__main__":
    app.run(debug=True)