import flet as ft

def main(page: ft.Page):
    page.bgcolor="#4797de"
    mensagem=ft.Text("Escolha aopção correta!",color="white")
    resposta_correta= "Bluey"

    def verificar_resposta(e):
        if e.control.content == resposta_correta:
            mensagem.value ="Parabéns 🥳"
        else:
            mensagem.value = "Resposta errada 🥺"
        page.update()    
        # page.add(ft.Text(e.control.content))
    page.title = "Game: Adivinha a imagem"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    page.add(
        ft.Column(
            controls=[
                ft.Text(
                    "Qual é o nome desse desenho ? ",
                    size=24,
                    weight="bold",
                    color="white"
                ),
                ft.Image(
                    src="images/bluey.jpg",
                    height=200
                ),
                ft.Row(
                    controls=[
                        ft.Button(
                            content="Daniel o Tigre",
                            on_click= verificar_resposta
                        ),
                        ft.Button(
                            content="Bluey",
                            on_click= verificar_resposta
                        ),
                        ft.Button(
                            content="Baby Thark",
                            on_click= verificar_resposta
                        )
                    ],
                      alignment=ft.MainAxisAlignment.CENTER
                ),
                mensagem
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

ft.run(main)