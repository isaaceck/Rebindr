import flet as ft

def add(page: ft.Page):

    customer = ft.TextField()
    cover = ft.TextField()
    liner = ft.TextField()
    deadline = ft.TextField(hint_text='Day/Month/Year - 00/00/00')
    notes = ft.TextField(multiline=True, min_lines=3, max_lines=7)
    
    return page.View(
        route="/pages/add",    
        controls=[
            ft.Row(
                controls=[
                    ft.Button('Home'),
                    ft.Button('search'),
                    ft.Button('To Do')
                ]
            ),
            ft.Column(
                controls=[
                    ft.Text('Customer:'),
                    customer,
                    ft.Text('Cover:'),
                    cover,
                    ft.Text('liner'),
                    liner,
                    ft.Text('Deadline:'),
                    deadline,
                    ft.Text('Notes:'),
                    notes,
                    ft.Button('Add')
                ],
            )
        ]
    )