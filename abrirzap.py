import pyautogui
from time import sleep
import webbrowser

telefones=[551495559999,5514944447777,5514922223333]

for telefone in telefones:
    webbrowser.open(f'https://api.whatsapp.com/send?phone={telefone}')
    sleep(3)
    pyautogui.click(645,334,duration=1)
    sleep(3)
    pyautogui.click(682,411,duration=1)
    sleep(12)
    pyautogui.click(766,695,duration=1)
    pyautogui.typewrite('teste realizado com sucesso')
    sleep(2)
    pyautogui.press('enter')
    sleep(300)