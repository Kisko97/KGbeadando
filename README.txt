Kovács Gergő - MQ02MY

Program leírása:
A program egy reakcióidő játék, melyben 4 gomb közül kell arra kattintani
amelyik zöld színnel felvillan. A játék a start gomb megnyomásával indul,
ezt követően 10 alkalommal fog zöldre váltani véletlenszerűen valamelyik gomb,
random idő elteltével. A játék méri és pontozza a reakcióidőt, illetve, hogy helyes
gomb került-e megnyomásra és ezekről minden gombnyomás után visszajelzést ad a felületen.
A 10. kör után megjelenik a pontszám és az átlagos reakcióidő is.


Modulok és osztályok:

kg_game_logic.py
    Ebben van megírva a játék logikája.

    ReflexGameKG osztály
        Inicializálás, új kör kezdése, startidő beállítás és rakcióidő számítás
        történik benne.

    szamolj_pontszam_KG metódus
        Ebben történik a reakcióidő alapú pontszám kiszámítás.

main.py
    Innen van indítva a játék, és ebben vannak megírva a felületi elemek és a
    jéték modul vezérlése.

    ReflexJatek osztály
        Kezdő értékek beállítása, és inicializálások
        ReflexGameKG modul vezérlése.
        Felületi elemek létrehozása a tkinter modullal.
        A játékhoz szükséges generálások a random modullal és a
        time modullal. (A time modul itt van importálva, de paraméterként van átadva
        a ReflexGameKG modul metódusainak, így valójában a használata ott történik).