import pyautogui
import time
import pandas as pd
from pathlib import Path

time.sleep(1)
pyautogui.PAUSE = 0.3
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter") 
time.sleep(3)
pyautogui.write("https://pessoalsaude.com.br/")
pyautogui.press("enter")
time.sleep(10)

for c in range(0, 4):
    pyautogui.press("PgDn")
time.sleep(1)
pyautogui.click(x=663, y=455)
time.sleep(1)

BASE = Path(__file__).parent
tabela = pd.read_csv(BASE / "padarias.csv", dtype=str)

print(tabela)

for linha in tabela.index:
    pyautogui.click(x=825, y=299)
    pyautogui.click(x=698, y=421)
    pyautogui.click(x=666, y=364)
    time.sleep(1)
    cnpj = tabela.loc[linha, "cnpj"]
    pyautogui.write(str(cnpj))
    time.sleep(1)
    pyautogui.press("tab")
    senha = tabela.loc[linha, "senha"]
    pyautogui.write(str(senha))
    pyautogui.click(x=768, y=513)
    pyautogui.press("enter")
    time.sleep(5)
    pyautogui.click(x=1207, y=715)
    time.sleep(5)
    pyautogui.click(x=508, y=385)
    time.sleep(1)
    pyautogui.click(x=375, y=395)
    time.sleep(0.5)
    pyautogui.click(x=1254, y=398)
    time.sleep(0.5)
    pyautogui.click(x=1247, y=488)
    time.sleep(0.5)
    
    pyautogui.click(x=63, y=550)
    time.sleep(1)
    pyautogui.click(x=166, y=548)
    time.sleep(1)
    pyautogui.click(x=1813, y=151)
    time.sleep(1)
    nome = tabela.loc[linha, "nome"]
    pyautogui.write("Rel.Pad ")
    time.sleep(0.5)
    pyautogui.write(str(nome))
    time.sleep(0.5)
    pyautogui.press("enter")
    pyautogui.click(x=490, y=19)
    time.sleep(1)
    for c in range(0, 3):
        pyautogui.click(x=20, y=59)
        time.sleep(1)
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('backspace')
