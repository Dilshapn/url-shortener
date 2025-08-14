from flask import Blueprint, render_template, request, redirect
from . import db
from .models import URL
import string, random

bp = Blueprint('main', __name__)

def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

@bp.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        original_url = request.form['original_url']
        short_code = generate_short_code()
        new_url = URL(original_url=original_url, short_code=short_code)
        db.session.add(new_url)
        db.session.commit()
        return f"Short URL: {request.host_url}{short_code}"

    recent_urls = URL.query.order_by(URL.created_at.desc()).limit(5).all()
    return render_template('index.html', recent_urls=recent_urls)

@bp.route('/<short_code>')
def redirect_short(short_code):
    url = URL.query.filter_by(short_code=short_code).first_or_404()
    url.clicks += 1
    db.session.commit()
    return redirect(url.original_url)
