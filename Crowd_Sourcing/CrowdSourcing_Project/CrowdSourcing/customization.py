from django.shortcuts import render

class Customization:
    def __init__(self, fav, logo, wallpaper):
        self.logo = logo
        self.fav = fav
        self.wallpaper = wallpaper
        self.bg_color = '#509161'
    
    def run(self, request):
        context = {
            'fav': self.fav,
            'logo': self.logo,
            'wallpaper': self.wallpaper,
            'bg_color': self.bg_color,
            'footer_html': "This is made by Avyukt Yadav",
            'font_size': '25px',
            'font_family': 'Tangerine, serif',
        }
        return render(request, 'index.html', context)