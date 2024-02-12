"""
# Imports
from CrowdSourcing import CrowdSourcing
from customization import Customization


from pywebio.exceptions import SessionClosedException


if __name__ == '__main__':
    try:
        cs = CrowdSourcing()
        custom = Customization()

        custom.run()
        cs.main()

    # Exceptions
    except SessionClosedException:
        print("\nSession was closed.\n")
    except Exception as e:
        print("e")
"""
from flask import Flask, render_template, url_for
from pywebio import STATIC_PATH
from pywebio.input import *
from pywebio.output import *
from pywebio.session import set_env
from pywebio.platform.flask import webio_view

from pywebio.exceptions import SessionClosedException

from CrowdSourcing import CrowdSourcing
from customization import Customization

app = Flask(__name__)

def pywebio_application():

    try:
        cs = CrowdSourcing()
        custom = Customization(fav='static/Table-Tennis-4.ico', logo='static/Table-Tennis-4.jpeg', wallpaper='static/Table-Tennis-4.jpeg')

        put_html('<link rel="stylesheet" type="text/css" href="/static/custom.css">')
        put_html('<script src="/static/custom.js"></script>')

        
        custom.run()
        cs.main()

        # Return a string instead of rendering a template
        return "PyWebIO Application Finished"

    # Exceptions
    except SessionClosedException:
        print("\nSession was closed.\n")
    except Exception as e:
        print("e")

@app.route('/')
def home():
    # Render the HTML file
    return render_template('index.html', pywebio_url=url_for('webio_view'))

app.add_url_rule('/pywebio', 'webio_view', webio_view(pywebio_application), methods=['GET', 'POST', 'OPTIONS'])

if __name__ == '__main__':
    app.run()
