###################################################################################################################
################################### julia.goes.dev  ---  1. Programmieraufgabe  ###################################
################################################ April - Mai 2026 #################################################
###################################################################################################################
#############################################   SPIEL ZAHLEN RATEN   ##############################################
###################################################################################################################
### AUFGABE:
### Stufe 1: Schreib ein Programm, das eine Zahl ausgibt — zum Beispiel: "Die gesuchte Zahl ist 7". --- überspringe ich
### Stufe 2: Lass den User eine Zahl eingeben. Dein Programm antwortet: "zu hoch", "zu niedrig" oder "Treffer!". --- erledigt am 26.4.2026
### Stufe 3: Mach es richtig cool! Zufällige Zahl bei jedem Start, Versuchszähler, eine Highscore-Anzeige, farbige Ausgabe, ein Menü — deiner Kreativität sind keine Grenzen gesetzt. Zeig was du drauf hast.

### WEITERFÜHRENDE IDEEN:
# Eingabe aufräumen: Eventuelle Leerzeichen vor/nach der Zahl entfernen.
# eingabe prüfen: Hat der User wirklich eine Zahl eingegebenat oder Quatsch? Bei Quatsch Nachricht ausgeben und Programm neu starten. 
# Versuchszähler / Leben implementieren
# ASCII-ART zur Gestaltung der Begrüßung und des Rate-Feedbacks.
# Tipps geben: Wenn man nah dran ist (+/-10) bekommt man eine andere Nachricht à la "Du bist nah dran!"

###################################################################################################################
################################################## PROGRAMMSTART ##################################################
###################################################################################################################

# Zuerst wird das Modul random geladen. Mit randint(a,b) kann ich dann eine zufällige Zahl erstellen, die der User erraten soll.
from random import randint
zielzahl = randint(0,10)

# rein zu Kontrollzwecken beim Programmieren lasse ich mir hier die gesuchte Zahl ausgeben - im fertigen Programm kommt das natürlich weg
print(zielzahl)

# EINGABE User zur Tippeingabe auffordern und Tipp in eine Zahl umfandeln
input("Willkommen beim Spiel *** Zahlen raten ***! Das Ziel ist, mit so wenig Versuchen wie möglich die gesuchte Zahl zu erraten.")
raten = input("Gib deinen Tipp ein: ")
raten_zahl = int(raten)

if raten_zahl == zielzahl:
    print("Treffer! Glückwunsch, du hast die Zahl erraten!")
    # nachfragen, ob der User noch eine Runde spielen möchte mit input und ja/nein als Antwort

elif raten_zahl < zielzahl:
    print("Deine Zahl", raten_zahl, "ist zu niedrig. Versuchs noch einmal!")
    # neuen Versuch starten

else:
    print("Deine Zahl", raten_zahl, "ist zu hoch. Versuche es noch einmal!")
    #neuen Versuch starten