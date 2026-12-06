
import flet as ft
import pages.add

def home(page: ft.Page):

    return ft.View(
        route="/",
        controls=[
            ft.Row(
                controls=[
                    ft.Text('Welcome To Rebindr!')
                ]
            ),
            ft.Row(
                controls=[
                    ft.Button('Search'),
                    ft.Button('Add', on_click=lambda _: page.push_route('/pages/add')),
                    ft.Button('To Do')
                ]
            ),
            ft.Row(
                controls=[
                    ft.Text('Upcoming Deadlines:', size = 15)
                ]
            ),
            ft.Column(
                controls=[
                ]
            )
        ]
    )
