from flask import url_for
from pywebio.output import *
from pywebio.session import run_js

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
            $('.pywebio-session .input').css('background-color', '#509161 !important');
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
        #self.title()
        #self.custom_logo()
        self.first_alert_msg()
        self.footer()
        self.auto_scroll()
        #self.custom_font_size()
        #self.custom_font()
        # Favicon
        # Custom Logo
        # Alert
        # Change Footer
        # Font Size
        # Change BG Color
        #self.input_bg_color()
        #self.bg_color()
        #self.favicon()
        #self.wallpaper()