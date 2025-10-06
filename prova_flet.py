# [PYIA-A09] Desenvolva uma aplicação utilizando o framework Flet que permita ao usuário 
# adicionar itens a uma lista de tarefas. A interface da aplicação deve incluir um campo de 
# entrada de texto para o usuário digitar o nome da tarefa e um botão para adicionar a 
# tarefa à lista. Quando o usuário clicar no botão, o item deve ser adicionado a uma 
# lista exibida na tela, mostrando todas as tarefas que foram incluídas até o momento. 
# A lista de tarefas deve ser atualizada dinamicamente sempre que um novo item for adicionado.


import flet as ft

def main(page: ft.Page):
    page.title = "Lista de Tarefas"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window_width = 400
    page.window_height = 500

    # Coluna para exibir as tarefas
    lista_tarefas = ft.Column(spacing=5)

    # Campo de entrada da tarefa
    entrada_tarefa = ft.TextField(
        label="Digite uma tarefa",
        width=300,
        autofocus=True
    )

    # Função para adicionar tarefa
    def adicionar_click(e):
        if entrada_tarefa.value.strip() == "":
            return  # não adiciona tarefa vazia
        tarefa = ft.Text(entrada_tarefa.value)
        lista_tarefas.controls.append(tarefa)
        entrada_tarefa.value = ""  # limpa o campo
        page.update()

    # Botão adicionar
    botao_adicionar = ft.ElevatedButton(
        text="Adicionar",
        on_click=adicionar_click
    )

    # Layout principal
    layout = ft.Column(
        controls=[
            ft.Row([entrada_tarefa, botao_adicionar], spacing=10),
            lista_tarefas
        ],
        alignment=ft.MainAxisAlignment.START,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=15
    )

    page.add(layout)

# Executar o app
ft.app(target=main)
