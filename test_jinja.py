from flask import Flask, render_template_string

app = Flask(__name__)
with app.test_request_context():
    print(render_template_string("var a = {{ data | tojson }};", data=['Critical', 'High']))
