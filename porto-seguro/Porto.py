import pyautogui
import time
import pandas as pd
from PIL import Image
from pathlib import Path

time.sleep(1)
pyautogui.PAUSE = 0.3
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter") 
time.sleep(3)
pyautogui.write("https://corretor.portoseguro.com.br/corretoronline/")
pyautogui.press("enter")
time.sleep(5)

pyautogui.click(x=1418, y=164)
time.sleep(2)
pyautogui.click(x=967, y=452)
time.sleep(2)
pyautogui.click(x=1128, y=292)
time.sleep(1)
pyautogui.click(x=845, y=382)
time.sleep(1)
pyautogui.click(x=966, y=346)
time.sleep(15)


pyautogui.click(x=1438, y=851)
time.sleep(5)
pyautogui.click(x=446, y=976)
time.sleep(3)
pyautogui.click(x=332, y=511)
time.sleep(3)

BASE = Path(__file__).parent
tabela = pd.read_csv(BASE / "porto.csv", dtype=str)
botao = Image.open(BASE / "botao.png")

print(tabela)

for linha in tabela.index:
    estipulante = tabela.loc[linha, 'estipulante']
    nome = tabela.loc[linha, "nome"]

    pyautogui.write(str(estipulante))
    time.sleep(2)
    pyautogui.press("enter")
    time.sleep(2)

    pyautogui.press("tab")
    time.sleep(0.1)
    pyautogui.press("tab")
    time.sleep(0.1)
    pyautogui.press("tab")
    time.sleep(0.1)
    pyautogui.press("enter") 
    time.sleep(2)

    pyautogui.press("tab")
    time.sleep(0.1)
    pyautogui.press("tab")
    time.sleep(0.1)
    pyautogui.press("tab")
    time.sleep(0.1)
    pyautogui.press("enter") 
    time.sleep(2)

    caixa = pyautogui.locateOnScreen(botao, confidence=0.8)

    x = caixa.left + 12                  
    y = caixa.top + caixa.height // 2    
    pyautogui.click(x, y)
    time.sleep(1)
    pyautogui.hotkey('shift', 'tab')
    pyautogui.press("enter") 
    time.sleep(1)

    pyautogui.rightClick()
    time.sleep(1)
    pyautogui.hotkey('ctrl', 'p')
    time.sleep(5)

    pyautogui.click(x=1478, y=901)
    time.sleep(1)
    pyautogui.write(str(nome))
    time.sleep(1)
    pyautogui.write(" - porto")
    pyautogui.click(x=798, y=502)

    for c in range(0, 3):
            pyautogui.click(x=20, y=59)
            time.sleep(1)

    pyautogui.click(x=608, y=525)
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(1)
    pyautogui.press('backspace')