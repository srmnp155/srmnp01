import calendar
import datetime
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    now = datetime.datetime.now()
    cal = calendar.HTMLCalendar(calendar.MONDAY)
    html_cal = cal.formatmonth(now.year, now.month)
    return render_template('index.html', calendar=html_cal, year=now.year, month=now.month)

if __name__ == '__main__':
    app.run(debug=True)
