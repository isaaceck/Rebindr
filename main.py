from bible import *
from database import initdb
from pages.home import home
from pages.add import add


import flet as ft
from flet import View

def main(page: ft.Page):
    initdb()
    page.title = "Rebindr"
    page.dark_theme

    

    def route_change(e=None):
        page.views.clear()
        page.views.append(home(page))
        if page.route == "/pages/add":
            page.views.append(add(page))
        page.update()

    page.on_route_change = route_change
    route_change()


    
#def open_add(e):
#    ft.page.navigate("/pages/add")

ft.run(main)