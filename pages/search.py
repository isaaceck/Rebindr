import flet as ft

def search(page: ft.Page):
    return ft.View(
        route="/pages/search",
        controls=[
            ft.Row(
                controls=[
                    ft.Button('Home', on_click=lambda _: page.push_route('/pages/home')),
                    ft.Button('Add', on_click=lambda _: page.push_route('/pages/add')),
                    ft.Button('To Do', on_click=lambda _: page.push_route('/pages/todo'))
                ]
            ),
            ft.Row(
                ft.Text('search')
            )
        ]
    )
