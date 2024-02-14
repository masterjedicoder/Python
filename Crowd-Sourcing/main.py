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
from pywebio.session import set_env, run_js
from pywebio.platform.flask import webio_view

from pywebio.exceptions import SessionClosedException

from CrowdSourcing import CrowdSourcing
from customization import Customization

app = Flask(__name__)

def pywebio_application():
    set_env(title='Title!!!', auto_scroll_bottom=True, input_panel_fixed=False)
    run_js("$('head link[rel=icon]').attr('href', image_url)", image_url="/static/favicon.ico")

    try:
        cs = CrowdSourcing()
        custom = Customization(fav='static/Table-Tennis-4.png', logo='static/Table-Tennis-4.jpeg', wallpaper='static/Table-Tennis-4.jpeg')

        #put_html('<link rel="stylesheet" type="text/css" href="/static/custom.css">')
        #put_html('<script src="/static/custom.js"></script>')

        run_js("""
        var script = document.createElement('script');
        script.type = 'module';
        script.src = 'https://cdn.jsdelivr.net/npm/@bufferhead/nightowl@0.0.12/dist/nightowl.js';
        document.head.appendChild(script);
        """)

        
        custom.run()
        cs.main()

        put_html("""
        <script type="module">
            window.onload = function() {
                import {createNightowl} from '@bufferhead/nightowl'

                // Check local storage for dark mode setting
                var defaultMode = localStorage.getItem('darkMode') === 'true' ? 'dark' : 'light';

                createNightowl({
                    defaultMode: defaultMode,
                    toggleButtonMode: 'newState',
                    onModeChange: function(newMode) {
                        // Save dark mode setting in local storage
                        localStorage.setItem('darkMode', newMode === 'dark');
                    }
                })
            }
        </script>
        """)

        # Return a string instead of rendering a template
        return "PyWebIO Application Finished"

    # Exceptions
    except SessionClosedException:
        print("\nSession was closed.\n")
    except Exception as e:
        print(e)

@app.route('/pywebio')
def home():
    # Render the HTML file
    return render_template('first-page.html')

app.add_url_rule('/pywebio/survey', 'webio_view', webio_view(pywebio_application), methods=['GET', 'POST', 'OPTIONS'])

if __name__ == '__main__':
    app.run()
