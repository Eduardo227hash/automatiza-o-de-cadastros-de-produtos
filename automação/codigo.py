# baixar as dependencias
import pyautogui
import time
import pandas

# 1° entrar no google
pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"


pyautogui.press("win")
pyautogui.write("google")
pyautogui.press("enter")

#entrar na conta google:
pyautogui.click(x=709, y=583)

# 2° logar no sistema da empresa
pyautogui.write(link)
pyautogui.press("enter")
time.sleep(2)
pyautogui.click(x=587, y=351)
pyautogui.write("eduardo@gmail.com")
pyautogui.press("tab") #passa para o campo de digitar a senha
pyautogui.write("12345")
pyautogui.press("tab") #passa para o botão de fazer login
pyautogui.press("enter")


# 3°  abiri o banco de dados (usando o pandas)
tabela = pandas.read_csv("produtos.csv")
print(tabela)


# 4° cadastrar um produto
for linha in tabela.index:
    pyautogui.click(x=526, y=251)

    #codigo
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")

    #marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    #tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")

    #categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    #preço
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    #custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    #obs
    obs = str(tabela.loc[linha, "obs"])
    if obs!= "nan":
        pyautogui.write(obs)
    pyautogui.press("tab")

    pyautogui.press("enter")

    pyautogui.scroll(5000)

# 5° repetir o passo 4 até acabar a lista de produtos