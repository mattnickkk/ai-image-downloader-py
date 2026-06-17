import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import StaleElementReferenceException 
from time import sleep
import random 

# --- Profilo Utente ---
percorso_profilo = "/Users/mattiamessina/Library/Application Support/BraveSoftware/Brave-Browser"

# --- Selettori Corretti (Definitivi) ---
SELETTORE_COOKIE_ACCETTA = "//button[contains(., 'Accetto')]"
SELETTORE_TEXT_BOX = "div[role='textbox'][contenteditable='true']"
SELETTORE_BOTTONE_SCARICA = "//button[.//span[text()='Scarica']]"
SELETTORE_IMMAGINE_GENERATA = '//img[@alt=concat("Un", "\'", "immagine creata in base al prompt di input")]'
# ---------------------------------------------------

# 1. Opzioni
options = uc.ChromeOptions()
options.binary_location = '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser'
options.add_argument(f"user-data-dir={percorso_profilo}")

# --- Avvio Driver ---
print("Avvio del driver 'invisibile' (CON IL TUO PROFILO)...")
try:
    driver = uc.Chrome(options=options)
    wait = WebDriverWait(driver, 60) # Attesa lunga
    wait_short = WebDriverWait(driver, 5) # Attesa breve
except Exception as e:
    print(f"--- ERRORE AVVIO DRIVER ---")
    print(f"Dettagli: {e}")
    exit()

# 4. Apri sito
print("Apertura di Google ImageFX...")
driver.get("https://labs.google/fx/it/tools/image-fx")

# 5. GESTIONE BANNER 
try:
    print("Cerco il banner dei cookie...")
    cookie_button = wait_short.until(EC.element_to_be_clickable((By.XPATH, SELETTORE_COOKIE_ACCETTA)))
    cookie_button.click()
    print("Banner dei cookie accettato.")
except Exception as e:
    print("Nessun banner dei cookie trovato (probabilmente già accettato). Proseguo.")

# -----------------------------------------------------------------
# 8. Input prompt (MODIFICATO: Lista "Hard-coded")
# -----------------------------------------------------------------
print("Carico i prompt direttamente dallo script...")

# Usiamo le triple virgolette per incollare testo su più righe

# Puliamo la stringa (togliamo spazi/a capo extra)
tutta_la_stringa = "Digital illustration, cinematic wide shot of a massive Ottoman army marching in 1395, 40000 soldiers, red banners, dust rising, golden hour lighting, epic scale; Digital illustration, close up portrait of Sultan Bayezid I The Thunderbolt, fierce expression, intricate turban, heavy armor, confident look, dark background; Digital illustration, split screen composition, left side massive ottoman army, right side small wallachian guerilla force, contrast in numbers, strategic map style; Digital illustration, medieval map of the Balkans, Ottoman empire spreading like red ink, threatening Wallachia, parchment texture; Digital illustration, portrait of Mircea the Elder, old but wise bearded prince, looking at a map, candlelight, worried but determined, medieval robes; Digital illustration, ominous dark forest in Wallachia, thick fog, ancient trees, scary atmosphere, minimal light, mysterious mood; Digital illustration, Ottoman Janissaries marching in formation, elite soldiers, distinct white hats, curved swords, disciplined look, historical accuracy; Digital illustration, Wallachian scouts hiding in dense foliage, wearing green and brown camouflage cloaks, watching the enemy, focus on eyes, stealthy; Digital illustration, bird's eye view of the Danube river, thousands of ottoman troops crossing on pontoon bridges, epic scale, sunny day; Digital illustration, low angle shot of Ottoman Sipahi cavalry, heavy armor, holding lances, looking powerful and intimidating, horses snorting; Digital illustration, close up of a soldier's boot stepping into mud, symbolic of the terrain difficulty, wet texture, dirty ground; Digital illustration, abstract representation of fear, shadows stretching long in a forest, menacing shapes, dark color palette; Digital illustration, abandoned medieval village, empty houses, silence, dust blowing in the wind, melancholic atmosphere; Digital illustration, Mircea the Elder giving orders to his commanders, pointing at a forest on a table map, war room setting; Digital illustration, peasants evacuating a village, carts loaded with goods, women and children walking, sad expressions, sunset; Digital illustration, fields of wheat burning, fire and smoke rising, scorched earth tactic, dramatic lighting, orange and black colors; Digital illustration, a medieval well covered with wooden planks and rocks, hidden from the enemy, mystery, textured detail; Digital illustration, close up of a dead cow inside a well, poisoned water concept, grim atmosphere, dark colors; Digital illustration, Ottoman soldiers looking exhausted and thirsty, sweating, cracked lips, hot sun, marching in a line; Digital illustration, empty granaries, wooden interior, dust motes dancing in light beams, symbol of hunger; Digital illustration, a group of Ottoman soldiers looking nervously at the trees, paranoia, misty forest background, blue tones; Digital illustration, a single arrow flying from the dark forest, motion blur, dynamic angle, sense of sudden danger; Digital illustration, an Ottoman supply wagon wheel breaking in the mud, soldiers trying to push it, frustration, rain falling; Digital illustration, Wallachian archers camouflaged in tree branches, drawing bows, waiting for the signal, tension; Digital illustration, night scene, Ottoman camp with campfires, soldiers sleeping uneasily, shadows moving in the background; Digital illustration, close up of Bayezid's face turning from confidence to anger, emotional shift, dramatic lighting; Digital illustration, heavy rain falling on armor, steel texture, wet and miserable atmosphere, grey sky; Digital illustration, a horse looking skinny and weak, ribs showing, lack of fodder, sad animal portrait; Digital illustration, wide shot of the Wallachian landscape, marshes and swamps, tall reeds, treacherous terrain, gloomy weather; Digital illustration, Mircea’s army digging trenches, hidden traps in the ground, soldiers working with shovels, dirt textures; Digital illustration, wooden spikes being covered with leaves and mud, medieval booby trap, close up detail; Digital illustration, the Ottoman army entering a narrow forest path, claustrophobic composition, towering trees on both sides; Digital illustration, sudden ambush, Wallachian soldiers jumping from bushes, dynamic action, blur, chaos; Digital illustration, an Ottoman commander shouting orders that no one can hear, confusion, crowded composition; Digital illustration, supply wagons burning in the night, orange fire against dark blue sky, sparks flying; Digital illustration, Bayezid holding a council of war in a tent, arguing with generals, tense atmosphere, candlelight; Digital illustration, soldiers checking their food rations, finding them empty or rotten, despair, close up on hands; Digital illustration, the location of Rovine, a valley filled with mud and water, mist rising, battlefield preparation; Digital illustration, Wallachian banners rising from the treeline, simple heraldry, fog clearing, revealing the trap; Digital illustration, Bayezid on his horse pointing forward, ordering the charge, aggressive stance, battle imminent; Digital illustration, thousands of horses charging, hooves kicking up mud, dynamic motion, sense of speed; Digital illustration, heavy cavalry horses getting stuck in deep mud, panic in the animals' eyes, splashing water; Digital illustration, a knight falling off his horse into the swamp, heavy armor dragging him down, water splash; Digital illustration, the sky filled with thousands of arrows, blocking the sun, silhouette of arrows, doom; Digital illustration, Wallachian soldiers using long spears to attack stuck cavalry, tactical advantage, violent action; Digital illustration, chaos of battle, close quarters combat in the mud, swords clashing, expressive faces, gritty style; Digital illustration, Janissaries trying to maintain formation in the swamp, struggling, mud on their white uniforms; Digital illustration, wide shot of the battlefield at Rovine, chaos, bodies, horses, mud, grey and brown color palette; Digital illustration, sunset over the battlefield, red sky reflecting on bloody water, tragic beauty; Digital illustration, night falling on the battlefield, torches being lit, smoke drifting, eerie atmosphere; Digital illustration, Wallachian night raiders attacking tents, silhouettes against firelight, stealth action; Digital illustration, Ottoman soldiers panicking in the dark, running without direction, fear on faces; Digital illustration, Mircea watching the battle from a safe distance, stoic expression, analyzing the situation; Digital illustration, Bayezid looking defeated and frustrated, rain dripping from his turban, dark mood; Digital illustration, Ottoman army retreating, soldiers walking away with heads down, defeat, rainy weather; Digital illustration, the aftermath of the battle, broken lances and shields in the mud, silence, crows flying; Digital illustration, Mircea the Elder standing on the battlefield, tired but victorious, leaning on his sword; Digital illustration, a map showing the Ottoman retreat back across the Danube, arrow movement, faded paper style; Digital illustration, starving Ottoman soldiers eating boiled leather or grass, desperation, gritty detail; Digital illustration, a conceptual image of a 'Wall' made of trees and mud stopping a wave of steel, metaphorical; Digital illustration, portrait of an anonymous Wallachian peasant soldier, gritty, determined, holding a simple weapon; Digital illustration, comparison split screen, Vietnam jungle warfare vs Wallachian forest warfare, historical parallel; Digital illustration, Bayezid fighting in another battle years later, showing his resilience, dynamic pose; Digital illustration, the Battle of Nicopolis, crusaders fighting ottomans, historical context, wide shot; Digital illustration, Mircea paying tribute to the Ottomans, diplomatic scene, exchange of gold, serious atmosphere; Digital illustration, a statue of Mircea the Elder, stone texture, weathering, low angle shot against blue sky; Digital illustration, a history book opening to a page about Rovine, dust flying, magical lighting; Digital illustration, a modern map of Romania highlighting the Wallachia region, educational style; Digital illustration, silhouette of a guerilla fighter against a large moon, symbol of resistance; Digital illustration, extreme close up of an eye watching through a helmet visor, fear and adrenaline; Digital illustration, abstract visualization of 'Psychological Warfare', mind maze, dark colors; Digital illustration, a chess board where pawns are defeating a king, metaphorical strategy; Digital illustration, rain turning the ground into a river of mud, texture focus, hyper-realistic detail; Digital illustration, soldiers sleeping in the mud, exhaustion, huddled together for warmth; Digital illustration, the Danube river flowing peacefully, contrasting with the violence of history, landscape; Digital illustration, Mircea’s legacy, a ghostly image of him protecting the land, ethereal style; Digital illustration, a broken Ottoman sword half-buried in the ground, moss growing on it, passage of time; Digital illustration, dark cinematic title card 'ROVINE' carved into wood, dramatic lighting; Digital illustration, YouTube subscribe button stylized as a medieval wax seal, red and gold; Digital illustration, 'Next Episode' teaser card, silhouette of a castle under siege, mysterious and dark;"
tutta_la_stringa = tutta_la_stringa.strip()

# Dividiamo la stringa in una lista usando la virgola
lista_grezza = tutta_la_stringa.split(';')

# Puliamo ogni prompt da spazi bianchi extra
prompt = [p.strip() for p in lista_grezza if p.strip()]

print(f"Ho caricato {len(prompt)} prompt. Avvio automazione...")
# -----------------------------------------------------------------


# 9. Ciclo
for i in prompt:
    try:
        print(f"Elaboro: '{i}'")
        
        print("...trovo la barra di testo...")
        quiprompt = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, SELETTORE_TEXT_BOX)))
        
        print("...scrivo il prompt...")
        quiprompt.click()
        sleep(0.3)
        quiprompt.send_keys(Keys.COMMAND, 'a') # Cmd+A
        sleep(0.2)
        quiprompt.send_keys(Keys.BACKSPACE) # Canc
        sleep(0.3)
        quiprompt.send_keys(i)
        
        print("...invio il prompt con il tasto INVIO...")
        quiprompt.send_keys(Keys.ENTER)
        
        # "Retry Loop" per il Mouse-Over
        print("...generazione in corso... attendo l'immagine (con ALT text corretto)...")
        
        tentativi = 5 
        for n in range(tentativi):
            try:
                immagine_generata = wait.until(
                    EC.presence_of_element_located((By.XPATH, SELETTORE_IMMAGINE_GENERATA))
                )
                print(f"...(Tentativo {n+1}) Simulo il mouse-over sull'immagine...")
                actions = ActionChains(driver)
                actions.move_to_element(immagine_generata).perform() 
                print("...Mouse-over riuscito.")
                break 
            except StaleElementReferenceException:
                print(f"...(Tentativo {n+1}) Elemento 'stale'! Riprovo tra 1 secondo...")
                sleep(1)
                if n == tentativi - 1: 
                    raise 
        
        sleep(0.5) 
        
        print("...attendo il pulsante di download...")
        scarica = wait.until(EC.element_to_be_clickable((By.XPATH, SELETTORE_BOTTONE_SCARICA)))

        print("...generazione completata. Scarico.")
        actions_click = ActionChains(driver)
        actions_click.move_to_element(scarica).pause(0.5).click().perform()
        sleep(5) 

    except Exception as e:
        print(f"--- ERRORE durante l'elaborazione di '{i}': {e}")
        print("Causa probabile: La generazione è fallita o il sito è cambiato.")
        print("Ricarico la pagina per il prossimo prompt...")
        driver.get("https://labs.google/fx/it/tools/image-fx") 

print("Elaborazione terminata. Chiudo il browser.")
driver.quit()