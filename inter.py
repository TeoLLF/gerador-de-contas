import customtkinter as ctk 
from codecontas import gerar_contas

ctk.set_appearance_mode('dark')

app = ctk.CTk()
app.title('contas')
app.geometry('600x600')

def validar_valores():
    operacao = campo_ope.get()
    contas = campo_conta.get()
    numeros = campo_num.get()
    resposta = campo_resp.get().lower()

    if operacao not in ["+", "-", "*", "/"]:
        resultado_label.configure(text="Operação inválida!")
        return

    try:
        contas = int(contas)
        numeros = int(numeros)

    except ValueError:
        resultado_label.configure(text="Use apenas números!")
        return

    mostrar = True if resposta == "s" else False

    lista = gerar_contas(operacao, contas, numeros)

    texto = ""
    for i, (conta, resultado) in enumerate(lista):
        texto += f"Conta {i+1}: {conta}\n"
        if mostrar:
            texto += f"Resultado: {resultado}\n"
        texto += "----------\n"

    resultado_label.configure(text=texto)

ctk.CTkLabel(app, text='Insira qual operação deseja')
campo_ope = ctk.CTkEntry(app, placeholder_text='operações')
campo_ope.pack(pady=10)

ctk.CTkLabel(app, text='Insira quantas contas deseja')
campo_conta = ctk.CTkEntry(app, placeholder_text='contas')
campo_conta.pack(pady=10)

ctk.CTkLabel(app, text='Insira quantos valores deseja')
campo_num = ctk.CTkEntry(app, placeholder_text='numero de valores')
campo_num.pack(pady=10)

ctk.CTkLabel(app, text='Deseja respostas?')
campo_resp = ctk.CTkEntry(app, placeholder_text='respostas')
campo_resp.pack(pady=10)

ctk.CTkButton(app, text='gerar', command=validar_valores).pack(pady=10)

resultado_label = ctk.CTkLabel(app, text="", justify="left", wraplength=450)
resultado_label.pack(pady=10)

app.mainloop()
