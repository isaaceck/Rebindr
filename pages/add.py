import flet as ft
from database import add_bible

def add(page: ft.Page):

    customer = ft.TextField()
    cover = ft.TextField()
    liner = ft.TextField()
    deadline = ft.TextField(hint_text='Day/Month/Year - 00/00/00')
    notes = ft.TextField(multiline=True, min_lines=3, max_lines=7)
    

    def add(e):
        add_bible(customer.value, cover.value, liner.value, deadline.value, notes.value)
        customer.value = ""
        cover.value = ""
        liner.value = ""
        deadline.value = ""
        notes.value = ""

    

    
    return ft.View(
        route="/pages/add",    
        controls=[
            ft.Row(
                controls=[
                    ft.Button('Home', on_click=lambda _: page.push_route('/pages/home')),
                    ft.Button('search', on_click=lambda _: page.push_route('/pages/search')),
                    ft.Button('To Do', on_click=lambda _: page.push_route('/pages/todo'))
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
                    ft.Button('Add', on_click=add),
                ],
            )
        ]
    )