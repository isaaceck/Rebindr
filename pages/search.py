import flet as ft
from database import add_bible, search_name, search_sn, search_status

def search(page: ft.Page):

    customer = ft.TextField()
    status = ft.TextField()
    sn = ft.TextField()


    def search(e):
        name_list = search_name(customer.value)
        c.value= name_list[1]
        sn.value= name_list[0]
        cov.value= name_list[2]
        lin.value = name_list[3]
        dl.value = name_list[4]
        st.value = name_list[5]
        notes.value = name_list[6]
        customer.value = ""
        status.value = ""
        sn.value = ""

    number = ft.Text()
    c = ft.Text()
    cov = ft.Text()
    lin = ft.Text()
    dl = ft.Text()
    st = ft.Text()
    notes = ft.Text()



    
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
            ft.Column(
                controls=[
                    ft.Text('Search'),
                    ft.Text('Customer:'),
                    customer,
                    ft.Text('Status:'),
                    status,
                    ft.Text('Serial Number:'),
                    sn,
                    ft.Button('Search', on_click=search)
                ],
            ),
            ft.Column(
                controls=[
                    ft.Text('Serial Number:'),
                    number,
                    ft.Text('Customer:'),
                    c,
                    ft.Text('Cover:'),
                    cov,
                    ft.Text('Liner:'),
                    lin,
                    ft.Text('Dead Line'),
                    dl,
                    ft.Text('Status:'),
                    st,
                    ft.Text('Notes:'),
                    notes

                ]
            )
        ]
    )