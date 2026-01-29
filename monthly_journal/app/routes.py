from flask import Blueprint, render_template, request, redirect, url_for, flash
from .models import MonthlyEntry, db
from datetime import datetime

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    entries = MonthlyEntry.query.order_by(MonthlyEntry.year.desc(), MonthlyEntry.month.desc()).all()
    return render_template('index.html', entries=entries)

@bp.route('/new', methods=['GET', 'POST'])
def new():
    if request.method == 'POST':
        year = int(request.form['year'])
        month = int(request.form['month'])
        goal = request.form.get('goal', '')
        content = request.form.get('content', '')

        exists = MonthlyEntry.query.filter_by(year=year, month=month).first()
        if exists:
            flash('この年月の記録は既に存在します。')
            return redirect(url_for('main.index'))

        entry = MonthlyEntry(year=year, month=month, goal=goal, content=content)
        db.session.add(entry)
        db.session.commit()
        return redirect(url_for('main.index'))

    today = datetime.today()
    return render_template('new.html', year=today.year, month=today.month)

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    entry = MonthlyEntry.query.get_or_404(id)

    if request.method == 'POST':
        entry.content = request.form.get('content', '')
        db.session.commit()
        return redirect(url_for('main.index'))

    return render_template('edit.html', entry=entry)

from flask import render_template

def init_app(app):
    @app.route("/")
    def index():
        return render_template("index.html")

