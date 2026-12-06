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
    

    def route_change(e):
        page.views.clear()
        page.views.append(
            View(
                "/pages/home",

            )
        )
        if page.route == "/pages/add":
            page.views.append(
                "/pages/add"
            )
            page.update()

#def open_add(e):
#    ft.page.navigate("/pages/add")

ft.run(main)