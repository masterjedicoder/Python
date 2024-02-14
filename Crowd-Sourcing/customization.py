from flask import url_for
from pywebio.input import *
from pywebio.output import *
from pywebio.session import *

class Customization:
    def __init__(self, fav, logo, wallpaper):
        self.logo = logo
        self.fav = fav
        self.wallpaper = wallpaper
        self.bg_color = '#509161'
    
    # Custom Logo
    def custom_logo(self):
        put_image(self.logo, width='50%', height='50%')

    # Favicon
    def favicon(self):
        run_js(f'''
        var link = document.createElement('link');
        link.rel = 'icon';
        link.href = '{url_for('static', filename=self.fav)}';
        document.head.appendChild(link);
        ''')

    # Wallpaper
    def wallpaper(self):
        wallpaper_url = url_for('static', filename=self.wallpaper)
        put_html("""
                 <style>
                 body {
                        background-image: url('{wallpaper_url}');
                        background-size: cover;
                     }
                 </style>
                 """)


    # Background Color
    def bg_color(self):
        put_html("""
                <style>
                body {background-color: powderblue;}
                </style>
                 """)

    # Input Area Background Color
    def input_bg_color(self):
        run_js("""
        setTimeout(function() {
            $('.pywebio-session .input').css('background-width: 2%' !important');
        }, 1000);
        """)


    # Alert
    def first_alert_msg(self):
        run_js('alert("This Survey Will End on April 1 20XX! Please Do this Survey Only Once!")')


    # Change Footer
    def footer(self):
        footer_html = "This is made by Avyukt Yadav"
        run_js(f'$("footer").html("{footer_html}")')


    # Custom Font
    def custom_font(self):
        put_html("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Rancho&display=swap');
        body { 
                 font-family: 'Tangerine', serif;
                 text-shadow: 4px 4px 4px #aaa;
            }
        </style>
        """)

    # Custom Font Size
    def custom_font_size(self):
        put_html("<style>* { font-size: 25px !important; }</style>")

    def auto_scroll(self):
        run_js("""
        var observer = new MutationObserver(function() {
            window.scrollTo(0, document.body.scrollHeight);
        });

        observer.observe(document.body, {childList: true, subtree: true});
        """)

    def title(self):
        put_html('''
                <!DOCTYPE html>
                <html lang="en">
                <head>
                    <title>Survey Page</title>
                </head>
                </html>
                ''')


    def run(self):
        put_html('<div class="nightowl-daylight"></div>')
        put_html("""
        <script type="module">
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
        </script>
        """)
        put_html("""
        <style>
        body {
            background-image: url("/static/wallpapers.jpeg");
            background-color: #d4f0fc;
            font-family: 'Tangerine', serif;
            text-shadow: 4px 4px 4px #aaa;
        }

        .pywebio-session .input {
            width: 2% !important; /* Adjusts as needed */
            background-color: #509161 !important;
        }

        * {
            font-size: 25px !important;
        }

        @media (prefers-color-scheme: dark) {
            body {
                filter: invert(95%);
            }
        }
        </style>
        
        """)
        run_js("""
        var script = document.createElement('script');
        script.type = 'module';
        script.src = 'https://cdn.jsdelivr.net/npm/@bufferhead/nightowl@0.0.12/dist/nightowl.js';
        document.head.appendChild(script);
        """)

        self.first_alert_msg()
        self.footer()
        self.auto_scroll()