import flet as ft

def todo(page: ft.Page):
    return ft.View(
        route="/pages/todo",
        controls=[
            ft.Row(
                controls=[
                    ft.Button('Home', on_click=lambda _: page.push_route('/pages/home')),
                    ft.Button('Search', on_click=lambda _: page.push_route('/pages/search')),
                    ft.Button('Add', on_click=lambda _: page.push_route('pages/add')),
                ]
            ),
            ft.Row(
                ft.Text('Upcomming Bibles:')
            )
        ]

    )


