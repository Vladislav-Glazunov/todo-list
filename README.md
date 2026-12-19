# Todo-list

A simple app for managing a list of daily tasks. The app lets you describe tasks, set deadlines, and add tags.

You can mark tasks as completed or incomplete, edit and delete them, and create and edit tags as well.

## Installation

Python3 must be already installed

```shell
git clone https://github.com/Vladislav-Glazunov/todo-list.git
cd todo-list
python -m venv venv
venv\Scripts\activate (on Windows)
source venv/bin/activate (on macOS)
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver  # starts Django Server
```

## Demo

![Website Interface](demo.png)
