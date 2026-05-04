from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from fake_useragent import UserAgent
import time
import csv

options = Options()
options.add_experimental_option('useAutomationExtension', False)
options.add_experimental_option('excludeSwitches', ['enable-automation'])
options.add_experimental_option('prefs', {'profile.managed_default_content_settings.media_stream': 2})
options.add_argument('--start-maximized')
options.add_argument('--disable-infobars')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--no-sandbox')
options.add_argument('--window-size=1920,1200')
options.add_argument('--start-fullscreen')
options.add_argument('--mute-audio')
options.add_extension('./ublock.crx')
options.add_argument('--blink-settings=imagesEnabled=false')
options.add_argument('--disable-notifications')
options.add_argument('--disable-features=PreloadMediaEngagementData,MediaEngagementBypassAutoplayPolicies')
options.add_argument('--autoplay-policy=user-required')

ua = UserAgent()
user_agent = ua.random
options.add_argument(f"user-agent={user_agent}")

monpilote = webdriver.Chrome(options=options)
print('Chrome démarré')

monpilote.get('https://www.franciskurkdjian.com/eu-fr')
print('Page ouverte')

# Cookies
monbouton = WebDriverWait(monpilote, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="onetrust-accept-btn-handler"]'))
)
time.sleep(1)
monbouton.click()
print('cookie')

# Aller directement sur la page de résultats
pdt = 'parfum'
monpilote.get(f'https://www.franciskurkdjian.com/eu-fr/search?q={pdt}')
print('recherche lancée')
time.sleep(3)

# Liste globale — un bloc par produit
listGlobale = WebDriverWait(monpilote, 10).until(
    EC.presence_of_all_elements_located((
        By.XPATH, '//*[@id="main"]/div[4]/div[3]/div'
    ))
)

# Construire la liste de listes
a = []
a.append(['Produit', 'Prix'])

for x in listGlobale:
    try:
        info1 = x.find_element(By.XPATH, './/h2').text
    except:
        info1 = 'abs'
    try:
        info2 = x.find_element(By.XPATH, './/div[@class="price"]//span[@class="value"]').text
    except:
        info2 = 'abs'
    r = [info1, info2]
    if info1 != '' and info1 != 'abs':
       a.append(r)
       print(len(a), r)

print(a)

# Enregistrer en CSV
fichier = open("kurkdjian_parfum.csv", "w")
écrivain = csv.writer(fichier, delimiter=',')
écrivain.writerows(a)
fichier.close()

print('Fichier enregistré')