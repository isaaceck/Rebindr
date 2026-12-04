from bible import *
from database import initdb


import flet as ft


def main(page: ft.Page):
    initdb()
    page.title = "Rebindr"
    page.dark_theme
    deadline = 'red'
    
    test = bible(10, 'joe', 'bc waxy red', 'white', '12/14/26', 'not started', '')
    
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
        ),
        ft.Column(
            controls=[
                ft.Button(f"Customer: {test.customer}, Deadline: {test.deadline}"),
                ft.Button(f"Customer: {test.customer}, Deadline: {test.deadline}"),
                ft.Button(f"Customer: {test.customer}, Deadline: {test.deadline}")
            ]
        )
    )

ft.run(main)