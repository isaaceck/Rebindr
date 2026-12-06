
import flet as ft

def home(page: ft.Page):

    return ft.View(
        route="/pages/home",
        controls=[
            page.add(
                ft.Row(
                    ft.Text('Welcome To Rebindr!')
                ),
                ft.Row(
                    controls=[
                        ft.Button('Search'),
                        ft.Button('Add', on_click=lambda _: page.navigate("/pages/add")),
                        ft.Button('To Do')
                    ]
                ),
                ft.Row(
                    ft.Text('Upcoming Deadlines:', color=deadline, size = 15)
                ),
                ft.Column(
                    controls=[
                    ]
                )
            )
        ]
    )