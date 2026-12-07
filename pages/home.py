
import flet as ft
import pages.add
import pages.search
import pages.todo

def home(page: ft.Page):

    return ft.View(
        route="/",
        controls=[
            ft.Row(
                controls=[
                    ft.Button('Search', on_click=lambda _: page.push_route('/pages/search')),
                    ft.Button('Add', on_click=lambda _: page.push_route('/pages/add')),
                    ft.Button('To Do', on_click=lambda _: page.push_route('/pages/todo'))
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
