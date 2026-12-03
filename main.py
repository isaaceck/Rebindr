from bible import *
from database import initdb


import flet as ft


def main(page: ft.Page):
    initdb()
    page.title = "Rebindr"
    page.dark_theme
    deadline = 'red'
    def testbutton(e: ft.Event[ft.Button]):
        page.show_dialog(ft.SnackBar(ft.Text("Button clicked!"), bgcolor='yellow'))
    
    page.add(
        ft.Row(
            ft.Text('Welcome To Rebindr!')
        ),
        ft.Row(
            controls=[
                ft.Button('Search'),
                ft.Button('Add'),
                ft.Button('To Do')
            ]
        ),
        ft.Row(
            ft.Text('Upcoming Deadlines:', color=deadline)
        )
    )

ft.run(main)