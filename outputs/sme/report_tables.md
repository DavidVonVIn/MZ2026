# Výsledky · sme

## Dáta (Sekcia 3)

| Vlastnosť | Hodnota |
|---|---|
| Počet dokumentov | 7233 |
| Počet skutočných kategórií | 12 |
| Priemerná dĺžka dokumentu (slová) | 20.0 |
| Medián dĺžky dokumentu (slová) | 19 |
| Zdroj a licencia | obsah © Petit Press (akademické použitie), split MIT |

Rozdelenie kategórií: svet 2738, domov 1315, ekonomika 1276, sport 878, bratislava 296, tech 250, auto 117, kultura 110, zena 88, komentare 88, primar 51, cestovanie 26

## Predspracovanie (Sekcia 3)

Pred: 7233, prázdne: 0, krátke: 0, duplicitné: 0, po: 7233.

- Pôvodný: Fico: Je úspech, že na summite EÚ odznela aj téma dvojitej kvality potravín Podľa neho je dvojitá kvalita potravín príkladom rozdeľovania Európanov na občanov prvej a druhej kategórie.
- TF-IDF vetva: fico úspech summita eú odznieť téma dvojitý kvalita potravina dvojitý kvalita potravina príklad rozdeľovanie európan občan prvý druhý kategória
- Embeddingová vetva: Fico: Je úspech, že na summite EÚ odznela aj téma dvojitej kvality potravín Podľa neho je dvojitá kvalita potravín príkladom rozdeľovania Európanov na občanov prvej a druhej kategórie.

## Vyhodnotenie (Sekcia 4)

| Metrika | tfidf + KMeans (k=12, známe) | tfidf + KMeans (k=30, silhouette) | e5-sk-small + KMeans (k=12, známe) | e5-sk-small + KMeans (k=3, silhouette) | e5-sk-small + UMAP + HDBSCAN (eom) | e5-sk-small + UMAP + HDBSCAN (leaf) | me5-large-instruct + KMeans (k=12, známe) | me5-large-instruct + KMeans (k=2, silhouette) | me5-large-instruct + UMAP + HDBSCAN (eom) | me5-large-instruct + UMAP + HDBSCAN (leaf) |
|---|---|---|---|---|---|---|---|---|---|---|
| Počet zhlukov | 12 | 30 | 12 | 3 | 56 | 70 | 12 | 2 | 109 | 118 |
| Podiel šumu | 0.0% | 0.0% | 0.0% | 0.0% | 42.6% | 54.4% | 0.0% | 0.0% | 27.2% | 31.2% |
| V-measure | 0.157 | 0.164 | 0.350 | 0.313 | 0.363 | 0.294 | 0.426 | 0.313 | 0.317 | 0.311 |
| V-measure bez šumu | — | — | — | — | 0.487 | 0.469 | — | — | 0.388 | 0.392 |
| Homogeneity | 0.174 | 0.227 | 0.414 | 0.241 | 0.455 | 0.355 | 0.502 | 0.189 | 0.503 | 0.487 |
| Homogeneity bez šumu | — | — | — | — | 0.701 | 0.754 | — | — | 0.684 | 0.699 |
| Completeness | 0.142 | 0.128 | 0.303 | 0.445 | 0.302 | 0.251 | 0.369 | 0.907 | 0.231 | 0.229 |
| Completeness bez šumu | — | — | — | — | 0.373 | 0.340 | — | — | 0.271 | 0.272 |
| ARI | 0.100 | 0.042 | 0.200 | 0.235 | 0.132 | 0.027 | 0.261 | 0.143 | 0.027 | 0.023 |
| ARI bez šumu | — | — | — | — | 0.278 | 0.093 | — | — | 0.050 | 0.048 |
| Silhouette (kosínus, vlastný priestor) | 0.092 | 0.144 | 0.046 | 0.054 | 0.050 | 0.068 | 0.137 | 0.261 | 0.166 | 0.159 |
| Davies-Bouldin (vlastný priestor) | 4.128 | 3.209 | 4.977 | 5.461 | 3.601 | 3.469 | 2.786 | 1.786 | 2.265 | 2.252 |
| V-measure, priemer 10 seedov | 0.150 | 0.163 | 0.359 | 0.313 | 0.294 | 0.288 | 0.420 | 0.313 | 0.320 | 0.312 |
| Stabilita: priemerné ARI medzi seedmi | 0.538 | 0.468 | 0.701 | 0.961 | 0.989 | 0.662 | 0.703 | 1.000 | 0.651 | 0.622 |
| Nové dokumenty: podiel priradených | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 30.5% | 100.0% | 100.0% | 68.2% | 63.0% |
| Nové dokumenty: ARI | 0.067 | 0.036 | 0.191 | 0.200 | 0.128 | 0.007 | 0.253 | 0.142 | 0.089 | 0.035 |
| Čas reprezentácie (s) | 0.285 | 0.285 | 11.086 | 11.086 | 11.086 | 11.086 | 323.125 | 323.125 | 323.125 | 323.125 |
| Čas zhlukovania (s) | 0.341 | 0.442 | 0.822 | 0.262 | 6.724 | 6.669 | 2.272 | 0.422 | 6.845 | 6.860 |

## Popis zhlukov (Sekcia 4)

### tfidf + KMeans (k=12, známe)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 400 | vláda, prezident, únia, minister, strana, premiér, eur, vrátiť, opozícia, trump | [doplniť] | svet (39%) |
| 1 | 546 | problém, ministerstvo, slovenský, zákon, pomôcť, práca, prezident, novela, vláda, úrad | [doplniť] | svet (32%) |
| 2 | 309 | slovensko, dieťa, slovenský, krajina, slušný, česko, správa, eú, percent, slušný slovensko | [doplniť] | domov (44%) |
| 3 | 489 | zomrieť, väzenie, odsúdiť, vek, percent, budúci, cena, eur, rast, trest | [doplniť] | svet (33%) |
| 4 | 918 | súd, vláda, strana, voľba, prezident, poslanec, návrh, zákon, minúta, komentár | [doplniť] | svet (44%) |
| 5 | 2448 | usa, americký, štát, trump, útok, krajina, eur, deň, cena, dohoda | [doplniť] | svet (48%) |
| 6 | 208 | polícia, muž, zadržať, zatkel, podozrivý, policajt, prípad, vyšetrovať, polícia zatkel, polícia zadržať | [doplniť] | svet (63%) |
| 7 | 355 | človek, útok, zahynúť, zahynúť človek, výbuch, zomrieť človek, zomrieť, zraniť, zabiť, zranenie | [doplniť] | svet (73%) |
| 8 | 301 | bratislava, mesto, doprava, námestie, ulica, bratislavský, hlavný, hlavný mesto, mestský, diaľnica | [doplniť] | bratislava (42%) |
| 9 | 349 | dieťa, varovať, eur, slovenský, malý, nájsť, usa, problém, štát, vrátiť | [doplniť] | svet (25%) |
| 10 | 542 | liga, zápas, vyhrať, gól, slovenský, slovák, zdolať, prehrať, kolo, postúpiť | [doplniť] | sport (96%) |
| 11 | 368 | vláda, predstaviť, slovenský, šéf, pravidlo, otvoriť, zákon, prezident, strana, model | [doplniť] | svet (28%) |

### tfidf + KMeans (k=30, silhouette)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 192 | usa, čín, čína, obchodný, americký, spojený, čínsky, spojený štát, štát, clo | [doplniť] | svet (61%) |
| 1 | 184 | británia, európa, svet, miera, britský, záujem, slovák, slovensko, investícia, človek | [doplniť] | ekonomika (35%) |
| 2 | 253 | slovensko, dieťa, slušný, krajina, česko, slušný slovensko, stupeň, ms, správa, európsky | [doplniť] | domov (47%) |
| 3 | 241 | prezident, trump, americký prezident, americký, trumpa, putin, macron, biely dom, kisko, ruský prezident | [doplniť] | svet (79%) |
| 4 | 357 | problém, práca, úrad, tím, pomôcť, záujem, ministerstvo, lekár, týždeň, vysoký | [doplniť] | svet (30%) |
| 5 | 253 | varovať, dieťa, malý, podcast, nájsť, zmeniť, voda, sociálny, auto, cesta | [doplniť] | svet (22%) |
| 6 | 182 | slovák, postúpiť, finál, turnaj, zdolať, získať, vyhrať, kolo, set, ms | [doplniť] | sport (89%) |
| 7 | 209 | vláda, babiš, čssd, krajina, rokovanie, poľský, opozícia, šéf, britský vláda, úrad | [doplniť] | svet (62%) |
| 8 | 128 | minúta, komentár, stĺpček, minúta minúta, stipček, reakcia, rozhovor, petra, stipček petra, podcast | [doplniť] | komentare (43%) |
| 9 | 187 | polícia, muž, zadržať, podozrivý, zatkel, vyšetrovať, prípad, policajt, polícia zadržať, polícia zatkel | [doplniť] | svet (62%) |
| 10 | 144 | strana, sas, politický strana, politický, vládny, opozičný strana, vládny strana, opozičný, voľba, smk | [doplniť] | svet (51%) |
| 11 | 249 | predstaviť, otvoriť, linka, model, pravidlo, šéf, auto, apple, ukázať, podcast | [doplniť] | ekonomika (27%) |
| 12 | 166 | percent, klesnúť, zisk, ekonomika, rast, vzrásť, eurozón, nezamestnanosť, inflácia, medziročno | [doplniť] | ekonomika (83%) |
| 13 | 151 | mesto, hlavný mesto, hlavný, námestie, dobyť, pracovný, pracovný mesto, bratislava, sýrsky, mestský | [doplniť] | svet (37%) |
| 14 | 143 | zápas, gól, streliť, výsledok, prehrať, góla, vyhrať, sezón, odohrať, bod | [doplniť] | sport (99%) |
| 15 | 124 | šéf, platiť, obchod, riaditeľ, sas, zaplatiť, škola, vrátiť, prerušiť, schváliť | [doplniť] | svet (28%) |
| 16 | 171 | útok, človek, útočník, prihlásiť, bombový útok, bombový, zahynúť, štát, útok prihlásiť, teroristický útok | [doplniť] | svet (93%) |
| 17 | 187 | slovenský, slovenský tenista, tenista, prehrať, končiť, slovák, volko, vieda, akadémia vieda, európa | [doplniť] | sport (39%) |
| 18 | 1426 | štát, krajina, migrant, americký, minister, deň, únia, európsky, šéf, ministerstvo | [doplniť] | svet (47%) |
| 19 | 338 | zomrieť, vek, väzenie, odsúdiť, budúci, vek zomrieť, krajina, koniec, deň, zomrieť vek | [doplniť] | svet (36%) |
| 20 | 158 | súd, ústavný súd, ústavný, vysoký súd, vysoký, súd rozhodnúť, rozhodnúť, kauza, rozhodnutie, trest | [doplniť] | domov (46%) |
| 21 | 169 | eur, milión, milión eur, miliarda, miliarda eur, výška eur, výška, dosiahnuť, tisíc eur, predať | [doplniť] | ekonomika (47%) |
| 22 | 457 | bratislava, požiar, nehoda, lietadlo, vyžiadať, bratislavský, doprava, auto, muž, letisko | [doplniť] | svet (47%) |
| 23 | 262 | únia, minister, vrátiť, premiér, dieťa, brexita, vlastný, fico, brusel, zakázať | [doplniť] | svet (37%) |
| 24 | 265 | človek, zahynúť, zahynúť človek, výbuch, zomrieť človek, zomrieť, zraniť, zranenie, zabiť, utrpieť | [doplniť] | svet (74%) |
| 25 | 119 | voľba, prezidentský, parlamentný, parlamentný voľba, prezidentský voľba, predčasný, volieb, predčasný voľba, kandidát, konať | [doplniť] | svet (62%) |
| 26 | 112 | cena, ropa, cena ropa, klesnúť, rast, zlato, získať, zvýšiť, nobelov, nobelov cena | [doplniť] | ekonomika (60%) |
| 27 | 89 | liga, majster, český liga, ligua, liga majster, český, európsky liga, bundeslig, slovan, trenčín | [doplniť] | sport (97%) |
| 28 | 220 | zákon, poslanec, návrh, parlament, novela, schváliť, novela zákon, návrh zákon, výbor, kritizovať | [doplniť] | domov (46%) |
| 29 | 97 | sagan, etap, onlin, prenos, skončiť, onlin prenos, video, reakcia, vyhrať, ohlas | [doplniť] | sport (91%) |

### e5-sk-small + KMeans (k=12, známe)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 202 | brexit, britský, brexita, británia, dohoda, únia, eú, johnson, európsky, rokovanie | [doplniť] | svet (53%) |
| 1 | 430 | trump, usa, americký, prezident, trumpa, trumpov, štát, spojený, spojený štát, americký prezident | [doplniť] | svet (77%) |
| 2 | 780 | liga, zápas, vyhrať, slovenský, gól, slovák, zdolať, prehrať, sagan, tím | [doplniť] | sport (97%) |
| 3 | 414 | percent, klesnúť, cena, banka, ekonomika, rast, zisk, vzrásť, eurozón, eur | [doplniť] | ekonomika (93%) |
| 4 | 491 | auto, eur, spoločnosť, model, firma, vozidlo, slovensko, výroba, vyrábať, plánovať | [doplniť] | ekonomika (49%) |
| 5 | 567 | bratislava, mesto, slovensko, bratislavský, doprava, požiar, búrka, stupeň, meteorológ, silný | [doplniť] | svet (30%) |
| 6 | 642 | súd, polícia, väzenie, vražda, obviniť, trest, prípad, kauza, obvinenie, trestný | [doplniť] | svet (54%) |
| 7 | 798 | voľba, strana, vláda, prezident, poslanec, kisko, kandidát, parlament, fico, minúta | [doplniť] | domov (55%) |
| 8 | 779 | človek, útok, zahynúť, polícia, vyžiadať, zomrieť, muž, obetie, migrant, výbuch | [doplniť] | svet (92%) |
| 9 | 696 | podcast, dieťa, svet, stipček, pozrieť, zomrieť, život, vyzerať, človek, ráno | [doplniť] | tech (17%) |
| 10 | 656 | ministerstvo, zákon, návrh, škola, eur, slovensko, dieťa, zmena, novela, slovenský | [doplniť] | domov (47%) |
| 11 | 778 | krajina, únia, vláda, prezident, ruský, európsky, rusko, vyzvať, migrant, osn | [doplniť] | svet (78%) |

### e5-sk-small + KMeans (k=3, silhouette)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 3755 | slovensko, vláda, eur, zákon, slovenský, strana, minister, krajina, návrh, poslanec | [doplniť] | ekonomika (32%) |
| 1 | 2585 | človek, útok, polícia, prezident, súd, zomrieť, muž, americký, štát, usa | [doplniť] | svet (76%) |
| 2 | 893 | liga, zápas, slovenský, vyhrať, gól, slovák, sagan, zdolať, prehrať, získať | [doplniť] | sport (89%) |

### e5-sk-small + UMAP + HDBSCAN (eom)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 102 | sagan, etap, vyhrať, tour, video, skončiť, prenos, preteky, víťaz, onlin | [doplniť] | sport (91%) |
| 1 | 736 | liga, zápas, gól, slovenský, slovák, prehrať, zdolať, hráč, vyhrať, finál | [doplniť] | sport (99%) |
| 2 | 64 | ryanair, letecký, lietadlo, boeing, leta, letisko, let, airbus, spoločnosť, lietaľlo | [doplniť] | ekonomika (73%) |
| 3 | 19 | misia, vojenský, vojac, slovenský vojac, gajdoš, vojak, slovensko, pobaltie, príslušník, odchádzať | [doplniť] | domov (79%) |
| 4 | 27 | minúta, minúta minúta, reakcia, stĺpček, komentár, kisko, šefčovič, čaputový, fico, šéfredaktorka | [doplniť] | domov (74%) |
| 5 | 65 | stipček, petra, stipček petra, stĺpček, komentár, zuzany, jakuba, stipček jakuba, stipček zuzany, schutzov | [doplniť] | komentare (83%) |
| 6 | 104 | stupeň, meteorológ, búrka, teplota, výstrah, slovensko, vydať výstrah, vydať, silný, stupeň celzia | [doplniť] | domov (63%) |
| 7 | 20 | eú, potravina, eurokomisia, kvalita potravina, kvalita, európsky prokuratúra, striedanie, európsky, prokuratúra, návrh | [doplniť] | ekonomika (35%) |
| 8 | 30 | pápež, kňaz, františek, cirkev, sexuálny, zneužívanie, dieťa, katolícky, benedikt, sexuálny zneužívanie | [doplniť] | svet (100%) |
| 9 | 18 | mäso, brazílsky, salmonel, zviera, nelegálny, slovensko, dovoz, hygienik, inšpektor, brazílsky mäso | [doplniť] | ekonomika (61%) |
| 10 | 34 | merkelová, kancelárka, nemecko, merkelov, nemecký, minúta, väčšina nemec, kresťanskodický, kresťanskodický únia, spd | [doplniť] | svet (82%) |
| 11 | 82 | lajčák, maďarský, poľský, maďarsko, orbán, únia, poľsko, obse, vláda, premiér | [doplniť] | svet (71%) |
| 12 | 30 | erdogan, turecký, rakúsky, turecko, tureck, strana, arménov, turecký prezident, rakúsko, voľba | [doplniť] | svet (97%) |
| 13 | 32 | katalánsky, puigdemont, španielsky, katalánska, nezávislosť, nezávislosť katalánska, súd, katalánsky parlament, separatista, katalánsko | [doplniť] | svet (97%) |
| 14 | 104 | brexit, brexita, britský, británia, únia, dohoda, eú, johnson, rokovanie, mayová | [doplniť] | svet (70%) |
| 15 | 19 | brexit, britský, firma, investícia, ekonomika, vplyv, britský firma, negatívny vplyv, británia, podnikateľský | [doplniť] | ekonomika (100%) |
| 16 | 19 | venezuel, maduro, venezuelský, opozícia, guaidó, prezident maduro, venezuelský opozícia, madura, kríza, humanitárny | [doplniť] | svet (95%) |
| 17 | 103 | putin, rusko, ukrajina, ruský, ukrajinský, nato, donbas, prezident, sankcia, zelenskyj | [doplniť] | svet (93%) |
| 18 | 23 | kniha, čitateľ, tvorba, žiť, kniha vyjsť, tvorba dieťa, žid, knižnica, román, literatúra | [doplniť] | kultura (87%) |
| 19 | 19 | princ, kráľovná, britský, princ william, princezná, william, britský princ, harry, alžbeta, kráľovský | [doplniť] | svet (89%) |
| 20 | 41 | ráno, ránodobrý, ránodobrý ráno, podcast, smeru, komentár, diať, voľba, strana, ránošpeciálny | [doplniť] | domov (95%) |
| 21 | 73 | zem, nasa, planéta, záber, mesiac, sonda, pozrieť, vesmírny, vesmír, hviezda | [doplniť] | tech (84%) |
| 22 | 234 | vedec, tip, dokázať, mozog, dovolenka, podcast, čítanie, správa, život, žena | [doplniť] | zena (26%) |
| 23 | 16 | facebook, používateľ, hacker, fotka, pokut, údaj, server, súkromie, analytica, dát | [doplniť] | tech (56%) |
| 24 | 75 | auto, model, suv, vyrábať, volkswagen, značka, elektrický, škoda, ford, renault | [doplniť] | auto (75%) |
| 25 | 26 | smartfón, apple, mobil, samsung, zariadenie, múdry, múdry hodinky, patent, hodinky, nabiť | [doplniť] | tech (77%) |
| 26 | 83 | protest, protestovať, demonštrant, hongkong, polícia, demonštrácia, človek, žltý, ulica, demonštrovať | [doplniť] | svet (99%) |
| 27 | 55 | macron, francúzsky, le, macronov, penová, francúzsky prezident, prezident, le penová, francúzsko, voľba | [doplniť] | svet (95%) |
| 28 | 17 | grécko, grécky, eurozón, banka, dlh, dlhopis, veriteľ, pomoc, taliansko, európsky centrálny | [doplniť] | ekonomika (100%) |
| 29 | 34 | slovensko, daňový, bývanie, banka, percent, raj, daňový raj, slovák, hdp, firma | [doplniť] | ekonomika (100%) |
| 30 | 65 | čín, usa, clo, čína, obchodný, čínsky, peking, americký, dovoz, ocela | [doplniť] | ekonomika (89%) |
| 31 | 198 | trump, prezident, trumpov, americký, trumpa, americký prezident, usa, trumpový, biely dom, kľdr | [doplniť] | svet (87%) |
| 32 | 48 | irán, iránsky, jadrový, dohoda, arábia, jadrový dohoda, usa, saudský, dohoda irán, teherán | [doplniť] | svet (92%) |
| 33 | 15 | banka, centrálny, centrálny banka, sadzba, európsky centrálny, úrokový, úrokový sadzba, eurozón, úrok, ecb | [doplniť] | ekonomika (100%) |
| 34 | 84 | zisk, ropa, cena, klesnúť, cena ropa, percent, trh, čistý zisk, rast, čistý | [doplniť] | ekonomika (100%) |
| 35 | 26 | nezamestnanosť, práca, percent, miera nezamestnanosť, klesnúť, počet, miera, nezamestnaný, človek práca, počet človek | [doplniť] | ekonomika (96%) |
| 36 | 64 | ekonomika, rast, inflácia, eurozón, percent, nemecký, klesnúť, štvrťrok, zrýchliť, vzrásť | [doplniť] | ekonomika (98%) |
| 37 | 209 | bratislava, eur, mesto, doprava, bratislavský, námestie, oprava, výstavba, most, dopravný | [doplniť] | bratislava (53%) |
| 38 | 17 | škola, materský škola, materský, škôlka, petržalka, eur, dieťa, budova, nadstavba, internát | [doplniť] | bratislava (59%) |
| 39 | 35 | migrant, more, loď, loda, migrant migrant, taliansko, stredozemný, malta, stredozemný more, taliansky | [doplniť] | svet (97%) |
| 40 | 93 | školstvo, učiteľ, škola, dieťa, žiak, ministerstvo, zákon, lubyová, vzdelávanie, komora | [doplniť] | domov (80%) |
| 41 | 19 | drucker, poplatok, pacient, nemocnica, zdravotníctvo, lekár, minister zdravotníctvo, pôrod, zdravotný, urgent | [doplniť] | domov (89%) |
| 42 | 16 | lekár, zdravotníctvo, pohotovostný, ambulancia, ambulantný, poisťovňa, služba, pohotovostný služba, dohodnúť, pohotovosť | [doplniť] | domov (88%) |
| 43 | 34 | kisko, prezident, novela, sr, fico, navštíviť, prezident kisko, veto, prelomiť, kiskov | [doplniť] | domov (91%) |
| 44 | 327 | poslanec, vláda, strana, danko, kandidát, voľba, zeman, sudca, parlament, babiš | [doplniť] | domov (71%) |
| 45 | 47 | zomrieť, vek, vek zomrieť, gitarista, autor, zomrieť vek, herec, režisér, rakovina, infarkt | [doplniť] | kultura (43%) |
| 46 | 28 | väzenie, odsúdiť, trest, špionáž, muž, sexuálny, súd, priznať, mesiac, vina | [doplniť] | svet (82%) |
| 47 | 156 | súd, kauza, vražda, prípad, trestný, kuciak, väzenie, prokurátor, kočner, obvinený | [doplniť] | domov (59%) |
| 48 | 27 | izrael, palestínčan, izraelskí vojac, hamas, izraelskí, útok, pásmo, izraelský, gazy, pásmo gazy | [doplniť] | svet (100%) |
| 49 | 37 | sýria, sýrii, sýrsky, turecko, asad, osn, sila, turecký, zóna, is | [doplniť] | svet (95%) |
| 50 | 20 | výbuch, zraniť, zraniť človek, človek, továreň, požiar, príčina, človek výbuch, nákupný, zrútenie | [doplniť] | svet (95%) |
| 51 | 95 | muž, policajt, útočník, polícia, streľba, zastreliť, človek, útok, podozrivý, zadržať | [doplniť] | svet (82%) |
| 52 | 46 | islamský štát, islamský, štát, sýrsky, mesto, dobyť, turecký, irak, sýrii, iracký | [doplniť] | svet (100%) |
| 53 | 76 | útok, človek, zahynúť, taliban, výbuch, prihlásiť, vyžiadať, zabiť, mŕtvy, útok prihlásiť | [doplniť] | svet (100%) |
| 54 | 24 | požiar, hasič, lesný požiar, lesný, bojovať, bojovať požiar, hasič bojovať, cyklón, portugalsko, obetie | [doplniť] | svet (96%) |
| 55 | 42 | autobus, nehoda, indii, človek, vyžiadať, vlak, zahynúť, zahynúť človek, havarovať, zrútiť | [doplniť] | svet (100%) |
| -1 | 3081 | — | — | svet (45%) |

### e5-sk-small + UMAP + HDBSCAN (leaf)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 64 | ryanair, letecký, lietadlo, boeing, leta, letisko, airbus, let, spoločnosť, lietaľlo | [doplniť] | ekonomika (73%) |
| 1 | 34 | sagan, etap, video, prenos, onlin, tour, profil etap, onlin prenos, profil, skončiť | [doplniť] | sport (100%) |
| 2 | 21 | etap, vyhrať, celkový, lídro, záverečný, etap etap, preteky, triumf, froome, baška | [doplniť] | sport (95%) |
| 3 | 115 | postúpiť, slovenko, finál, cibulková, kolo, svetový, získať, slovenka, súhrn, slovenský | [doplniť] | sport (98%) |
| 4 | 108 | klub, hráč, tréner, prestúpiť, pôsobiť, trénera, kariéra, futbalista, barcelon, tím | [doplniť] | sport (100%) |
| 5 | 27 | slovan, slovana, liga, zápas, tipsport liga, tipsport, hráč, liga majster, klub, tribúna | [doplniť] | sport (100%) |
| 6 | 64 | liga, ligua, český liga, gól, bundeslig, český, zápas, výsledok, pohár, liverpool | [doplniť] | sport (100%) |
| 7 | 75 | zápas, gól, streliť, prehrať, slovan, slovák, góla, žilina, výhra, asistovať | [doplniť] | sport (100%) |
| 8 | 43 | turnaj, tenista, martin, finál, zdolať, postúpiť, federer, kolo, kližan, atp | [doplniť] | sport (100%) |
| 9 | 19 | misia, vojenský, vojac, slovenský vojac, gajdoš, slovensko, vojak, pobaltie, príslušník, odchádzať | [doplniť] | domov (79%) |
| 10 | 27 | minúta, minúta minúta, reakcia, stĺpček, komentár, šefčovič, čaputový, kisko, fico, šéfredaktorka | [doplniť] | domov (74%) |
| 11 | 65 | stipček, petra, stipček petra, stĺpček, komentár, zuzany, jakuba, stipček zuzany, stipček jakuba, schutzov | [doplniť] | komentare (83%) |
| 12 | 36 | výstrah, búrka, meteorológ, vydať výstrah, vydať, nebezpečenstvo, výstraha, stupeň, meteorológ varovať, varovať | [doplniť] | domov (81%) |
| 13 | 26 | teplota, stupeň, celzia, stupeň celzia, vlna horúčav, teplotný, horúčav, vlna, slovensko, studený | [doplniť] | domov (77%) |
| 14 | 20 | potravina, eú, eurokomisia, kvalita potravina, kvalita, európsky prokuratúra, striedanie, európsky, prokuratúra, návrh | [doplniť] | ekonomika (35%) |
| 15 | 30 | pápež, kňaz, františek, cirkev, sexuálny, zneužívanie, dieťa, katolícky, sexuálny zneužívanie, kryť | [doplniť] | svet (100%) |
| 16 | 18 | mäso, brazílsky, zviera, salmonel, slovensko, nelegálny, inšpektor, chrípka, hygienik, brazílsky mäso | [doplniť] | ekonomika (61%) |
| 17 | 34 | merkelová, kancelárka, merkelov, nemecko, nemecký, nemec, väčšina nemec, cdu, angela, kresťanskodický únia | [doplniť] | svet (82%) |
| 18 | 82 | lajčák, maďarský, poľský, maďarsko, orbán, poľsko, únia, obse, premiér, vláda | [doplniť] | svet (71%) |
| 19 | 30 | erdogan, turecký, rakúsky, turecko, tureck, strana, turecký prezident, arménov, rakúsko, voľba | [doplniť] | svet (97%) |
| 20 | 32 | katalánsky, puigdemont, španielsky, katalánska, nezávislosť, nezávislosť katalánska, katalánsky parlament, separatista, súd, katalánsko | [doplniť] | svet (97%) |
| 21 | 104 | brexit, brexita, britský, británia, únia, dohoda, eú, johnson, rokovanie, mayová | [doplniť] | svet (70%) |
| 22 | 19 | brexit, britský, firma, investícia, ekonomika, britský firma, vplyv, negatívny vplyv, podnikateľský, británia | [doplniť] | ekonomika (100%) |
| 23 | 19 | venezuel, maduro, venezuelský, opozícia, guaidó, venezuelský opozícia, madura, prezident maduro, kríza, humanitárny | [doplniť] | svet (95%) |
| 24 | 103 | putin, rusko, ukrajina, ruský, ukrajinský, nato, donbas, sankcia, prezident, zelenskyj | [doplniť] | svet (93%) |
| 25 | 23 | kniha, čitateľ, tvorba, žiť, tvorba dieťa, žid, kniha vyjsť, knižnica, román, sex | [doplniť] | kultura (87%) |
| 26 | 19 | princ, kráľovná, britský, princezná, william, princ william, britský princ, kráľovná alžbeta, alžbeta, harry | [doplniť] | svet (89%) |
| 27 | 41 | ráno, ránodobrý ráno, ránodobrý, podcast, smeru, komentár, diať, voľba, sns, strana | [doplniť] | domov (95%) |
| 28 | 73 | zem, nasa, planéta, záber, mesiac, pozrieť, sonda, vesmír, vesmírny, hviezda | [doplniť] | tech (84%) |
| 29 | 16 | facebook, používateľ, hacker, fotka, pokut, údaj, server, súkromie, analytica, dát | [doplniť] | tech (56%) |
| 30 | 75 | auto, model, suv, vyrábať, volkswagen, značka, elektrický, škoda, renault, ford | [doplniť] | auto (75%) |
| 31 | 26 | smartfón, apple, mobil, samsung, patent, batéria, hodinky, múdry, nabiť, múdry hodinky | [doplniť] | tech (77%) |
| 32 | 83 | protest, protestovať, demonštrant, hongkong, polícia, demonštrácia, človek, žltý, demonštrovať, ulica | [doplniť] | svet (99%) |
| 33 | 55 | macron, francúzsky, le, macronov, penová, francúzsky prezident, prezident, le penová, francúzsko, prezidentský | [doplniť] | svet (95%) |
| 34 | 29 | mozog, vedec, choroba, srdce, žena, odhaliť, medicín, hawking, riziko, štúdium | [doplniť] | primar (66%) |
| 35 | 32 | tip, spýtať, necht, zdravý, práca, zdravie, deň, život, trénerka, behanie | [doplniť] | zena (53%) |
| 36 | 17 | dovolenka, komerčný, tip, hotel, zámok, destinácia, hora, navštíviť, hrad, minuta | [doplniť] | cestovanie (71%) |
| 37 | 17 | grécko, grécky, eurozón, banka, dlh, dlhopis, pomoc, veriteľ, taliansko, európsky centrálny | [doplniť] | ekonomika (100%) |
| 38 | 34 | slovensko, daňový, bývanie, slovák, raj, daňový raj, banka, percent, hdp, firma | [doplniť] | ekonomika (100%) |
| 39 | 65 | čín, usa, clo, čína, obchodný, čínsky, peking, americký, dovoz, trump | [doplniť] | ekonomika (89%) |
| 40 | 48 | irán, jadrový, iránsky, dohoda, arábia, jadrový dohoda, usa, saudský, dohoda irán, teherán | [doplniť] | svet (92%) |
| 41 | 15 | banka, centrálny, centrálny banka, sadzba, úrokový, európsky centrálny, úrokový sadzba, úrok, eurozón, ecb | [doplniť] | ekonomika (100%) |
| 42 | 84 | zisk, cena, ropa, klesnúť, cena ropa, percent, trh, čistý zisk, čistý, rast | [doplniť] | ekonomika (100%) |
| 43 | 26 | nezamestnanosť, práca, percent, miera nezamestnanosť, počet, klesnúť, miera, nezamestnaný, človek práca, práca človek | [doplniť] | ekonomika (96%) |
| 44 | 64 | ekonomika, rast, inflácia, eurozón, percent, nemecký, klesnúť, štvrťrok, zrýchliť, vzrásť | [doplniť] | ekonomika (98%) |
| 45 | 209 | bratislava, eur, doprava, mesto, bratislavský, námestie, oprava, výstavba, most, dopravný | [doplniť] | bratislava (53%) |
| 46 | 17 | trumpov, trump, rus, správa, vyšetrovanie, fbi, poradca, vyšetrovateľ, mueller, muellerov | [doplniť] | svet (100%) |
| 47 | 57 | trump, trumpov, prezident, americký prezident, trumpa, americký, zákaz, trumpový, post, cestovný zákaz | [doplniť] | svet (93%) |
| 48 | 17 | škola, materský škola, materský, škôlka, petržalka, eur, dieťa, nadstavba, internát, budova | [doplniť] | bratislava (59%) |
| 49 | 35 | migrant, more, loď, loda, migrant migrant, stredozemný, taliansko, malta, stredozemný more, taliansky | [doplniť] | svet (97%) |
| 50 | 93 | školstvo, učiteľ, škola, dieťa, žiak, ministerstvo, zákon, lubyová, vzdelávanie, komora | [doplniť] | domov (80%) |
| 51 | 19 | drucker, poplatok, pacient, nemocnica, zdravotníctvo, lekár, minister zdravotníctvo, pôrod, zdravotný, zdravotný poistenie | [doplniť] | domov (89%) |
| 52 | 16 | lekár, zdravotníctvo, pohotovostný, ambulancia, ambulantný, poisťovňa, služba, pohotovostný služba, dohodnúť, pohotovosť | [doplniť] | domov (88%) |
| 53 | 34 | kisko, prezident, novela, sr, fico, navštíviť, veto, prelomiť, prezident kisko, kiskov | [doplniť] | domov (91%) |
| 54 | 47 | zomrieť, vek, vek zomrieť, gitarista, zomrieť vek, autor, herec, rakovina, režisér, herečka | [doplniť] | kultura (43%) |
| 55 | 28 | väzenie, odsúdiť, trest, špionáž, muž, sexuálny, súd, priznať, vina, mesiac | [doplniť] | svet (82%) |
| 56 | 156 | súd, kauza, vražda, prípad, trestný, kuciak, väzenie, prokurátor, kočner, obvinený | [doplniť] | domov (59%) |
| 57 | 27 | izrael, palestínčan, hamas, izraelskí, izraelskí vojac, pásmo, útok, izraelský, hamasu, gazy | [doplniť] | svet (100%) |
| 58 | 36 | policajný, policajný prezident, gašpar, pellegrin, šéf, inšpekcia, policajný šéf, vnútro, matovič, kaliňák | [doplniť] | domov (94%) |
| 59 | 37 | sýria, sýrii, sýrsky, asad, turecko, osn, sila, zóna, turecký, is | [doplniť] | svet (95%) |
| 60 | 40 | babiš, zeman, čssd, vláda, babiša, ano, český, drahoš, prezident, česko | [doplniť] | svet (92%) |
| 61 | 20 | výbuch, zraniť, zraniť človek, človek, továreň, požiar, príčina, človek výbuch, nákupný, zrútenie | [doplniť] | svet (95%) |
| 62 | 95 | muž, policajt, útočník, polícia, streľba, zastreliť, útok, človek, podozrivý, zadržať | [doplniť] | svet (82%) |
| 63 | 46 | islamský štát, islamský, štát, sýrsky, dobyť, mesto, turecký, irak, iracký, sýria | [doplniť] | svet (100%) |
| 64 | 76 | útok, zahynúť, človek, taliban, prihlásiť, výbuch, vyžiadať, mŕtvy, zabiť, útok prihlásiť | [doplniť] | svet (100%) |
| 65 | 19 | danko, andrej danko, matovič, dankov, andrej, sns, rokovací, predseda parlament, glváč, danka | [doplniť] | domov (84%) |
| 66 | 24 | požiar, hasič, lesný požiar, lesný, bojovať, bojovať požiar, hasič bojovať, cyklón, portugalsko, ostrov | [doplniť] | svet (96%) |
| 67 | 42 | autobus, nehoda, indii, vyžiadať, človek, vlak, zahynúť, zahynúť človek, havarovať, zrútiť | [doplniť] | svet (100%) |
| 68 | 29 | ústavný, sudca, kandidát, kandidát ústavný, ústavný sudca, súdny, poslanec, súd, ústavný súd, kandidatúra | [doplniť] | domov (79%) |
| 69 | 24 | strana, beblavý, kdh, truban, voľba, koaličný, viskupič, ps, župný voľba, župný | [doplniť] | domov (92%) |
| -1 | 3933 | — | — | svet (39%) |

### me5-large-instruct + KMeans (k=12, známe)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 666 | banka, percent, ekonomika, klesnúť, cena, rast, firma, trh, zisk, americký | [doplniť] | ekonomika (96%) |
| 1 | 718 | útok, človek, zahynúť, islamský, vojak, štát, výbuch, islamský štát, lietadlo, vyžiadať | [doplniť] | svet (92%) |
| 2 | 422 | požiar, človek, búrka, voda, silný, zasiahnuť, zemetrasenie, stupeň, slovensko, meteorológ | [doplniť] | svet (52%) |
| 3 | 521 | liga, zápas, gól, hráč, slovák, slovan, klub, prehrať, streliť, zdolať | [doplniť] | sport (99%) |
| 4 | 594 | zomrieť, dieťa, človek, film, svet, žena, slovensko, deň, cena, slovenský | [doplniť] | svet (21%) |
| 5 | 790 | strana, voľba, vláda, prezident, poslanec, kandidát, minúta, kisko, fico, komentár | [doplniť] | domov (58%) |
| 6 | 630 | polícia, súd, muž, vražda, väzenie, prípad, trest, kauza, trestný, policajt | [doplniť] | svet (54%) |
| 7 | 460 | auto, bratislava, doprava, mesto, dopravný, diaľnica, vozidlo, bratislavský, model, cesta | [doplniť] | ekonomika (37%) |
| 8 | 298 | podcast, hacker, google, vedec, internet, facebook, smartfón, dát, vesmír, vesmírny | [doplniť] | tech (57%) |
| 9 | 1184 | trump, prezident, únia, krajina, migrant, dohoda, usa, vláda, americký, irán | [doplniť] | svet (85%) |
| 10 | 350 | sagan, etap, vyhrať, slovenský, skončiť, získať, postúpiť, kolo, turnaj, finál | [doplniť] | sport (96%) |
| 11 | 600 | ministerstvo, zákon, škola, návrh, eur, dieťa, slovensko, učiteľ, školstvo, zdravotníctvo | [doplniť] | domov (47%) |

### me5-large-instruct + KMeans (k=2, silhouette)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 6349 | človek, slovensko, prezident, vláda, krajina, útok, štát, americký, usa, súd | [doplniť] | svet (43%) |
| 1 | 884 | liga, zápas, slovenský, vyhrať, gól, slovák, sagan, zdolať, prehrať, sezón | [doplniť] | sport (97%) |

### me5-large-instruct + UMAP + HDBSCAN (eom)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 103 | sagan, etap, tour, vyhrať, video, skončiť, preteky, prenos, onlin, cyklista | [doplniť] | sport (90%) |
| 1 | 42 | pápež, cirkev, kňaz, františek, biskup, katolícky, zneužívanie, sexuálny, katolícky cirkev, vatikán | [doplniť] | svet (86%) |
| 2 | 129 | migrant, utečenec, azyl, migrácia, more, taliansko, únia, migrant migrant, žiadateľ, loda | [doplniť] | svet (91%) |
| 3 | 37 | klimatický, klimatický zmena, klíma, zmena, ľadovec, hladina, topiť, antarktíd, vedec, konferencia | [doplniť] | svet (51%) |
| 4 | 23 | princ, kráľovná, harry, princezná, kráľovský, alžbeta, kráľovná alžbeta, britský, william, princ charles | [doplniť] | svet (65%) |
| 5 | 89 | ms, medaila, preteky, vlhová, získať, volko, zlato, slalom, kolo, slovenský | [doplniť] | sport (94%) |
| 6 | 24 | volejbalistka, slovenka, druhý zápas, prehrať, me, zápas, basketbalistka, volejba, slovenský, postup | [doplniť] | sport (100%) |
| 7 | 53 | požiar, výbuch, hasič, zraniť, človek, továreň, horieť, explózia, zraniť človek, príčina | [doplniť] | svet (77%) |
| 8 | 19 | požiar, lesný požiar, lesný, hasič, ostrov, bojovať, kaliforni, portugalsko, horúčava, evakuovať | [doplniť] | svet (95%) |
| 9 | 95 | nehoda, autobus, zraziť, auto, diaľnica, človek, nezvestný, havária, zrútiť, zahynúť | [doplniť] | svet (75%) |
| 10 | 29 | lietadlo, pilot, zrútiť, havarovať, vrtuľník, stroj, nehoda, stíhačka, pád, bell | [doplniť] | svet (83%) |
| 11 | 26 | manželstvo, homosexuálny, homosexuál, rodina, čečensko, pridať, hrdieť rodina, hrdieť, fotogaléria pridať, dúhový | [doplniť] | svet (73%) |
| 12 | 53 | postúpiť, cibulková, set, kužmová, slovenko, finál, rybáriková, vyradiť, wimbledon, cibulkový | [doplniť] | sport (100%) |
| 13 | 60 | tenista, turnaj, federer, slovenský tenista, postúpiť, djokovič, finál, kližan, atp, martin | [doplniť] | sport (98%) |
| 14 | 19 | uber, taxík, taxikár, taxislužba, ubera, alternatívny taxislužba, taxifa, alternatívny, spoločnosť, chorvátsko | [doplniť] | ekonomika (74%) |
| 15 | 72 | vesmír, vesmírny, zem, planéta, sonda, nasa, mesiac, hviezda, záber, asteroid | [doplniť] | tech (81%) |
| 16 | 49 | hurikán, obetie, tajfún, zasiahnuť, záplava, vyžiadať, cyklón, indii, dážď, zaplavený | [doplniť] | svet (98%) |
| 17 | 30 | zemetrasenie, otras, zasiahnuť, silný zemetrasenie, zasiahnuť zemetrasenie, sopka, pôda, filipín, hlásiť, silný | [doplniť] | svet (100%) |
| 18 | 39 | elektrárňa, energia, jadrový, elektrina, jadrový elektrárňa, obnoviteľný, elektráreň, zdroj, blok, zdroj energia | [doplniť] | ekonomika (56%) |
| 19 | 30 | škôlka, škola, dieťa, materský škola, materský, petržalka, predškolský, prvák, základný škola, kapacita | [doplniť] | domov (50%) |
| 20 | 88 | učiteľ, školstvo, škola, žiak, lubyová, plavčan, vzdelávanie, plat, vysoký škola, pedagóg | [doplniť] | domov (85%) |
| 21 | 23 | teplota, stupeň, celzia, stupeň celzia, horúčava, meteorológ, vlna horúčav, horúčav, vlna, teplotný | [doplniť] | domov (65%) |
| 22 | 47 | výstrah, stupeň, meteorológ, búrka, hmla, silný, vydať výstrah, vydať, výstraha, meteorológ varovať | [doplniť] | domov (77%) |
| 23 | 97 | holokausta, hrob, stopách, dávny, stopách dávny, socha, múzeum, československo, pamätník, vojna | [doplniť] | svet (52%) |
| 24 | 47 | smartfón, apple, technologický, mobil, prehľad, podcast, prehľad technologický, podcast klikklik, technologický správa, klikklik | [doplniť] | tech (87%) |
| 25 | 25 | airbus, boeing, letecký, spoločnosť, lietaľlo, kúp, lietadlo, stroj, lufthans, letecký spoločnosť | [doplniť] | ekonomika (84%) |
| 26 | 16 | plyn, plynovod, dodávka, ruský, výstavba plynovod, plynovod severný, západný firma, nord stream, nord, severný prúd | [doplniť] | ekonomika (94%) |
| 27 | 31 | facebook, používateľ, súkromie, sociálny sieť, údaj, domén, obsah, sociálny, internetový, sieť | [doplniť] | svet (39%) |
| 28 | 37 | hacker, dát, ukradnúť, ruský hacker, kybernetický, server, útok, počítač, ruský, kybernetický útok | [doplniť] | svet (41%) |
| 29 | 40 | zomrieť, koncert, speváčka, gitarista, spevák, hudobný, skupina, hudobník, hudba, rakovina | [doplniť] | kultura (62%) |
| 30 | 54 | zviera, detský, zoo, pes, chovateľ, cirkus, druh, ohrozený, mláďata, ornitológ | [doplniť] | svet (39%) |
| 31 | 116 | plastový, odpad, voda, životný prostredie, prales, prostredie, životný, ťažba, sólymos, les | [doplniť] | domov (33%) |
| 32 | 64 | zápas, slovák, ms, trest, slovensko, onlina, reprezentácia, prehrať, gól, wales | [doplniť] | sport (98%) |
| 33 | 17 | samospráva, rozvoj, mesto, inteligentný mesto, inteligentný, obec, zmena, príjem, financovanie samospráva, zmena financovanie | [doplniť] | ekonomika (41%) |
| 34 | 31 | rtvs, podcast, televízia, vysielanie, rezník, spravodajstvo, rada vysielanie, rádio, odoberať, počúvať | [doplniť] | domov (52%) |
| 35 | 114 | brexit, brexita, britský, británia, dohoda, únia, johnson, eú, rokovanie, mayová | [doplniť] | svet (71%) |
| 36 | 37 | dovolenka, turista, komerčný, hotel, tip, polovička, pobyt, destinácia, cestovanie, cestopis | [doplniť] | cestovanie (51%) |
| 37 | 33 | letisko, leta, ryanair, let, letecký, linka, cestujúci, lietať, letenka, bratislava | [doplniť] | ekonomika (61%) |
| 38 | 82 | potravina, mäso, výrobok, víno, kvalita potravina, alkohol, potravinár, masel, cena, kvalita | [doplniť] | ekonomika (74%) |
| 39 | 38 | ropa, cena, cena ropa, zlato, barel, ropa klesnúť, benzín, klesnúť, produkcia, rop | [doplniť] | ekonomika (100%) |
| 40 | 93 | zisk, spoločnosť, čistý zisk, firma, tržba, firmo, čistý, výrobca, klesnúť, percent | [doplniť] | ekonomika (90%) |
| 41 | 24 | dôchodok, penzia, dôchodkový, sociálny, dôchodec, dôchodkový vek, strop, poistenie, richter, sociálny služba | [doplniť] | ekonomika (79%) |
| 42 | 82 | mzda, práca, nezamestnanosť, minimálny mzda, minimálny, zamestnanec, pracovník, zvýšenie, percent, nezamestnaný | [doplniť] | ekonomika (85%) |
| 43 | 35 | film, herec, filmový, zomrieť, režisér, herečka, festival, zomrieť herec, filmový festival, cannes | [doplniť] | kultura (66%) |
| 44 | 35 | kniha, spisovateľka, čitateľ, literatúra, preklad, denník, knižnica, divadlo, kultúrny, zomrieť | [doplniť] | kultura (71%) |
| 45 | 29 | osýpok, chrípka, epidémia, očkovanie, zaznamenať, horúčka, prípad, zaznamenať prípad, dieťa, vírus | [doplniť] | svet (69%) |
| 46 | 16 | psa, výroba, auto, škoda, renault, auto obyvateľ, volvo, auto čín, presunúť nemecko, vauxhall | [doplniť] | ekonomika (94%) |
| 47 | 24 | dielo, umenie, výstava, fotograf, maľba, tvorba, galéria, súťaž, kultúrny, pamiatka | [doplniť] | kultura (38%) |
| 48 | 17 | bitcoin, bitcoina, kurz bitcoina, kurz, kryptomen, kryptomena, dolár, investor, krytý zlatý, kryptomieň | [doplniť] | ekonomika (94%) |
| 49 | 18 | hoax, hoaxy, šíriť, dezinformačný, starý, článok, prevziať, šíriteľ hoax, šíriteľ, dezinformačný web | [doplniť] | svet (89%) |
| 50 | 16 | auto, vozidlo, elektrický, elektrický auto, elektromobil, model, plugin, hybrida, hybridný, dotácia | [doplniť] | auto (44%) |
| 51 | 53 | model, auto, suv, autosalón, predstaviť, škoda, ford, jaguar, kôň, mercedes | [doplniť] | auto (92%) |
| 52 | 74 | námestie, mesto, mestský, bratislava, parkovací, park, bratislavský, centrum, ulica, developer | [doplniť] | bratislava (81%) |
| 53 | 146 | doprava, bratislava, dopravný, oprava, most, cesta, mhd, diaľnica, ciesto, električka | [doplniť] | bratislava (45%) |
| 54 | 86 | zdravotníctvo, nemocnica, lekár, drucker, zdravotný, starostlivosť, pacient, ambulancia, poisťovňa, ministerstvo zdravotníctvo | [doplniť] | domov (76%) |
| 55 | 22 | akciový, akciový trh, trh, burza, americký akciový, posilniť, trh usa, rásť, index, technologický | [doplniť] | ekonomika (95%) |
| 56 | 68 | daňový, daň, dph, zákon, priznanie, eurofond, úrad, firma, slovensko, elektronický | [doplniť] | ekonomika (82%) |
| 57 | 17 | dieťa, narodiť, pôrod, maternica, žena, pôrodný asistentka, pôrodný, mŕtvy darkyňa, antikoncepcia, maternica mŕtvy | [doplniť] | svet (53%) |
| 58 | 75 | mozog, vedec, srdce, rakovina, krv, choroba, biológia, výskumník, cukor, bunka | [doplniť] | primar (53%) |
| 59 | 50 | nhl, zápas, boston, hráč, zápas zápas, tatar, slovák, chár, hráč nhl, montreal | [doplniť] | sport (100%) |
| 60 | 70 | liga, gól, slovan, zápas, žilina, prehrať, streliť, bystrica, majster, trenčín | [doplniť] | sport (100%) |
| 61 | 25 | bývanie, hypoték, úver, byt, nehnuteľnosť, stavebný, úver bývanie, banka, novela, koniec augusta | [doplniť] | ekonomika (84%) |
| 62 | 39 | klub, hráč, pôsobiť, hosťovanie, trnava, slovan, slovana, posila, slovenský, slovák | [doplniť] | sport (100%) |
| 63 | 20 | rozpočet, rozpočtový, schodok, deficit, financie, návrh rozpočet, návrh, verejný, budúci, rozpočet deficit | [doplniť] | ekonomika (95%) |
| 64 | 17 | inflácia, cena, eurozón, inflácia eurozón, zrýchliť, spotrebiteľský cena, spotrebiteľský, inflačný, percent, rast | [doplniť] | ekonomika (100%) |
| 65 | 60 | liga, ligua, gól, výsledok, liverpool, český liga, zápas, juventus, liga majster, prevewa | [doplniť] | sport (100%) |
| 66 | 47 | manchester, united, arsenal, barcelon, bayerna, klub, prestup, manchester united, prestúpiť, pôsobiť | [doplniť] | sport (100%) |
| 67 | 30 | grécko, banka, európsky centrálny, eurozón, centrálny banka, centrálny, dlh, menový fond, grécky, fond | [doplniť] | ekonomika (90%) |
| 68 | 58 | irán, jadrový, iránsky, dohoda, jadrový dohoda, teherán, dohoda irán, arábia, usa, trump | [doplniť] | svet (91%) |
| 69 | 62 | ekonomika, rast, percent, klesnúť, vzrásť, štvrťrok, slovenský ekonomika, eurozón, nemecký, hospodársky | [doplniť] | ekonomika (100%) |
| 70 | 23 | banka, bankový, zisk, bankový sektor, sektor, úver, dosiahnuť koniec, zisk eur, eur, nebankovka | [doplniť] | ekonomika (96%) |
| 71 | 22 | banka, centrálny banka, centrálny, sadzba, úrokový sadzba, úrokový, kurz, menový, koruna, jüan | [doplniť] | ekonomika (100%) |
| 72 | 63 | korupcia, exprezident, väzenie, súd, korupčný, protikorupčný, vydať zatykač, zatykač, boj korupcia, silv | [doplniť] | svet (76%) |
| 73 | 26 | venezuel, guaidó, venezuelský, maduro, opozícia, venezuelský opozícia, humanitárny, prezident, zhromaždenie, madurov | [doplniť] | svet (96%) |
| 74 | 25 | hongkong, protest, hongkonský, demonštrant, čín, maska, taiwan, demonštrant hongkong, prodemokratický, čínsky | [doplniť] | svet (100%) |
| 75 | 21 | špionáž, ukrajinský, ruský, tajný služba, ruska, diplomat, obvinenie, poradca, assange, obvinený ruska | [doplniť] | svet (95%) |
| 76 | 74 | obchodný, clo, čín, usa, čínsky, čína, peking, obchod, dohoda, americký | [doplniť] | ekonomika (89%) |
| 77 | 81 | turecký, erdogan, tureck, turecko, novinár, súd, pokus, gülena, genocíd, prevrat | [doplniť] | svet (99%) |
| 78 | 94 | trump, trumpov, prezident, trumpa, americký prezident, americký, republikán, fbi, trumpový, kampaňa | [doplniť] | svet (97%) |
| 79 | 65 | severný, kim, kľdr, kórea, severný kórea, kim čongun, čongun, japonsko, kórei, južný | [doplniť] | svet (94%) |
| 80 | 77 | izrael, izraelský, palestínčan, pásmo, izraela, jeruzalem, palestínsky, gazy, izraelskí, pásmo gazy | [doplniť] | svet (99%) |
| 81 | 15 | srbsko, schengena, únia, vzťah, chorvátsko, členstvo, škripek, reparácia, členstvo únia, chorvátsky premiér | [doplniť] | svet (80%) |
| 82 | 39 | ruský, putin, putina, chodorkovský, protest, opozičný, putinov, demonštrácia, moskva, navaľný | [doplniť] | svet (97%) |
| 83 | 53 | eú, európsky, únia, juncker, európsky komisie, komisie, európa, leyenová, euroskupin, vyšehradský | [doplniť] | svet (60%) |
| 84 | 25 | katalánsky, puigdemont, španielsky, katalánska, nezávislosť, nezávislosť katalánska, katalánsky parlament, premiér, katalánsky premiér, súd | [doplniť] | svet (100%) |
| 85 | 24 | štrajk, protest, násilie, demonštrant, štrajka, demonštrácia, štrajkovať, francúzsky, paríž, nepokoj | [doplniť] | svet (71%) |
| 86 | 85 | trestný, kauza, súd, prokuratúra, oznámenie, obžalovaný, podať, trestný oznámenie, polícia, pojednávanie | [doplniť] | domov (89%) |
| 87 | 37 | ukrajina, donbas, ukrajinský, porošenko, ukrajine, ruský, ruska, rusko, zelenskyj, ukrajinský prezident | [doplniť] | svet (95%) |
| 88 | 16 | kočner, trnka, haščák, gorily, nahrávka, nahrávka gorily, gorila, čižnár, kočnerov, lučanský | [doplniť] | domov (94%) |
| 89 | 20 | policajný, policajt, policajný prezident, inšpekcia, polícia, fedor, kaliňák, lučanský, prezident, gašpar funkcia | [doplniť] | domov (70%) |
| 90 | 29 | nato, stoltenberg, základňa, severný macedónsko, rusko, macedónsko, aliancia, ruska, jens stoltenberg, jens | [doplniť] | svet (97%) |
| 91 | 33 | vražda, kuciak, vražda kuciak, prípad, novinára, zavraždiť, vyšetrovanie, rozhovor, miesto čin, novinár | [doplniť] | domov (64%) |
| 92 | 70 | obrana, vojenský, minister obrana, gajdoš, misia, vojak, minister, vojac, cvičenie, armáda | [doplniť] | domov (61%) |
| 93 | 18 | raketa, zmluva, rakto, likvidácia rakto, dolet, rusko, likvidácia, putin, rakto stredný, protiraketový | [doplniť] | svet (100%) |
| 94 | 23 | voľba, prezidentský, prezident, volieb, prezidentský voľba, výsledok, kenský, opakovaný, zložiť, sľub | [doplniť] | svet (96%) |
| 95 | 23 | le, penová, macron, penov, macronov, le penov, le penová, národný front, penov strana, penový | [doplniť] | svet (96%) |
| 96 | 50 | droga, drogový, kokaín, marihuan, trest smrť, pašovanie, trest, kilogram, smrť, cigareta | [doplniť] | svet (84%) |
| 97 | 22 | orbán, orbána, vláda, maďarsko, maďarský, poľský, jobbik, demokracia orbán, fidesz, voľba maďarsko | [doplniť] | svet (82%) |
| 98 | 31 | merkelová, kancelárka, merkelov, strana, voľba, kresťanskodický, populista, spd, väčšina nemec, kresťanskodický únia | [doplniť] | svet (94%) |
| 99 | 90 | sudca, ústavný, súd, súdny, ústavný súd, kandidát, ústavný sudca, justícia, spravodlivosť, súdny rada | [doplniť] | domov (80%) |
| 100 | 59 | sýrsky, sýria, turecký, sýrii, turecko, kurdský, dobyť, sila, ofenzív, mesto | [doplniť] | svet (97%) |
| 101 | 40 | poslanec, parlament, pléň, návrh, viskupič, rokovanie, schôdza, poslanec zvoliť, rokovací poriadok, výbor | [doplniť] | domov (90%) |
| 102 | 40 | islamský štát, islamský, štát, civilista, iracký, sýrii, nálet, bojovník, sýrsky, irak | [doplniť] | svet (100%) |
| 103 | 77 | útok, taliban, militant, afganistane, samovražedný, zahynúť, človek, zabiť, prihlásiť, vojak | [doplniť] | svet (100%) |
| 104 | 44 | útok, útočník, terorizmus, muž, teroristický, islamský, teroristický útok, islamský štát, bombový, bombový útok | [doplniť] | svet (100%) |
| 105 | 72 | streľba, zastreliť, útočník, muž, polícia, policajt, človek, nož, zraniť, incident | [doplniť] | svet (88%) |
| 106 | 44 | matovič, reakcia, fico, minúta, gašpar, minúta minúta, kaliňák, pellegrin, oľano, opozícia | [doplniť] | domov (82%) |
| 107 | 120 | strana, kandidát, voľba, kandidátka, kisko, smk, prieskum, smer, volieb, čaputový | [doplniť] | domov (83%) |
| 108 | 28 | babiš, zeman, vláda, čssd, ano, babiša, rokovať, vláda zeman, vymenovať, minister | [doplniť] | svet (71%) |
| -1 | 1969 | — | — | svet (38%) |

### me5-large-instruct + UMAP + HDBSCAN (leaf)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 103 | sagan, etap, tour, vyhrať, video, skončiť, preteky, prenos, cyklista, onlin | [doplniť] | sport (90%) |
| 1 | 42 | pápež, cirkev, kňaz, františek, biskup, katolícky, zneužívanie, sexuálny, katolícky cirkev, vatikán | [doplniť] | svet (86%) |
| 2 | 37 | klimatický, klimatický zmena, klíma, zmena, ľadovec, hladina, antarktíd, topiť, vedec, konferencia | [doplniť] | svet (51%) |
| 3 | 23 | princ, kráľovná, harry, princezná, kráľovský, kráľovná alžbeta, alžbeta, britský, princ harry, princ charles | [doplniť] | svet (65%) |
| 4 | 89 | ms, medaila, preteky, vlhová, získať, volko, slalom, zlato, kolo, slovenský | [doplniť] | sport (94%) |
| 5 | 24 | volejbalistka, slovenka, druhý zápas, me, prehrať, basketbalistka, volejba, zápas, slovenský, postup | [doplniť] | sport (100%) |
| 6 | 19 | požiar, lesný požiar, lesný, hasič, ostrov, bojovať, kaliforni, portugalsko, horúčava, evakuovať | [doplniť] | svet (95%) |
| 7 | 95 | nehoda, autobus, zraziť, auto, diaľnica, človek, nezvestný, havária, zrútiť, zahynúť | [doplniť] | svet (75%) |
| 8 | 29 | lietadlo, pilot, zrútiť, havarovať, vrtuľník, stroj, nehoda, stíhačka, bell, pád | [doplniť] | svet (83%) |
| 9 | 26 | manželstvo, homosexuálny, homosexuál, rodina, čečensko, pridať, fotogaléria pridať, hrdieť, hrdieť rodina, dúhový | [doplniť] | svet (73%) |
| 10 | 53 | postúpiť, cibulková, set, kužmová, slovenko, finál, rybáriková, vyradiť, wimbledon, halepová | [doplniť] | sport (100%) |
| 11 | 60 | tenista, turnaj, federer, slovenský tenista, djokovič, postúpiť, finál, kližan, atp, martin | [doplniť] | sport (98%) |
| 12 | 19 | uber, taxík, taxikár, taxislužba, ubera, alternatívny taxislužba, taxifa, alternatívny, spoločnosť, chorvátsko | [doplniť] | ekonomika (74%) |
| 13 | 17 | výbuch, továreň, zraniť, človek, budova, zraniť človek, zabiť človek, zabiť, výbuch cisterny, kodan | [doplniť] | svet (94%) |
| 14 | 19 | požiar, londýnsky, požiar londýnsky, obetie, nákupný, vypuknúť, požiar ruský, vežiak, grenfell, grenfell tower | [doplniť] | svet (95%) |
| 15 | 15 | migrant, polícia, zatkel, zadržať, kamióň, pašerák migrant, pašerák, panteón, kamióň migrant, migrant polícia | [doplniť] | svet (93%) |
| 16 | 49 | hurikán, obetie, tajfún, zasiahnuť, záplava, vyžiadať, cyklón, indii, dážď, zaplavený | [doplniť] | svet (98%) |
| 17 | 30 | zemetrasenie, otras, zasiahnuť, silný zemetrasenie, zasiahnuť zemetrasenie, pôda, sopka, filipín, hlásiť, ostrov | [doplniť] | svet (100%) |
| 18 | 39 | elektrárňa, energia, elektrina, jadrový, jadrový elektrárňa, obnoviteľný, elektráreň, zdroj, blok, obnoviteľný zdroj | [doplniť] | ekonomika (56%) |
| 19 | 30 | škôlka, škola, dieťa, materský škola, materský, petržalka, prvák, predškolský, základný škola, kapacita | [doplniť] | domov (50%) |
| 20 | 88 | učiteľ, školstvo, škola, žiak, plavčan, lubyová, vzdelávanie, plat, vysoký škola, pedagóg | [doplniť] | domov (85%) |
| 21 | 23 | teplota, stupeň, celzia, stupeň celzia, horúčava, meteorológ, vlna horúčav, horúčav, vlna, teplotný | [doplniť] | domov (65%) |
| 22 | 47 | výstrah, stupeň, meteorológ, búrka, hmla, vydať výstrah, silný, vydať, výstraha, meteorológ varovať | [doplniť] | domov (77%) |
| 23 | 97 | holokausta, hrob, stopách, stopách dávny, dávny, socha, múzeum, československo, pamätník, vojna | [doplniť] | svet (52%) |
| 24 | 29 | planéta, hviezda, teleskop, záber, sonda, mesiac, sústava, vybuchnúť, asteroid, zem | [doplniť] | tech (100%) |
| 25 | 22 | vesmír, iss, nasa, kozom, astronaut, leonov, obloha, družica, vypustiť, satelit | [doplniť] | tech (59%) |
| 26 | 47 | smartfón, apple, technologický, mobil, prehľad, prehľad technologický, technologický správa, samsung, podcast klikklik, klikklik | [doplniť] | tech (87%) |
| 27 | 25 | airbus, boeing, letecký, spoločnosť, lietaľlo, kúp, stroj, lietadlo, lufthans, letecký spoločnosť | [doplniť] | ekonomika (84%) |
| 28 | 16 | plyn, plynovod, dodávka, plniaci stanica, severný prúd, západný firma, výstavba plynovod, nord stream, žiga, nord | [doplniť] | ekonomika (94%) |
| 29 | 31 | facebook, používateľ, súkromie, sociálny sieť, údaj, domén, obsah, sociálny, internetový, sieť | [doplniť] | svet (39%) |
| 30 | 37 | hacker, dát, ukradnúť, ruský hacker, kybernetický, server, počítač, útok, kód, počítačový | [doplniť] | svet (41%) |
| 31 | 40 | zomrieť, koncert, speváčka, gitarista, hudobný, spevák, skupina, hudobník, hudba, rakovina | [doplniť] | kultura (62%) |
| 32 | 20 | migrant, more, loda, migrant migrant, stredozemný, loď, malta, stredozemný more, taliansky, taliansko | [doplniť] | svet (100%) |
| 33 | 24 | migrant, azyl, žiadateľ, utečenec, žiadateľ azyl, rakúsko, kvóta, migračný, počet, základ | [doplniť] | svet (88%) |
| 34 | 54 | zviera, detský, zoo, pes, cirkus, chovateľ, druh, ohrozený, mláďata, ornitológ | [doplniť] | svet (39%) |
| 35 | 116 | plastový, odpad, voda, životný prostredie, prales, životný, prostredie, ťažba, sólymos, les | [doplniť] | domov (33%) |
| 36 | 64 | zápas, slovák, ms, trest, slovensko, reprezentácia, onlina, prehrať, gól, wales | [doplniť] | sport (98%) |
| 37 | 17 | samospráva, rozvoj, mesto, inteligentný mesto, inteligentný, obec, zmena, príjem, financovanie samospráva, zmena financovanie | [doplniť] | ekonomika (41%) |
| 38 | 31 | rtvs, podcast, televízia, vysielanie, rada vysielanie, rezník, spravodajstvo, rádio, odoberať, rada | [doplniť] | domov (52%) |
| 39 | 114 | brexit, brexita, britský, británia, dohoda, únia, johnson, eú, rokovanie, mayová | [doplniť] | svet (71%) |
| 40 | 37 | dovolenka, turista, komerčný, hotel, tip, pobyt, polovička, destinácia, cestovanie, cestopis | [doplniť] | cestovanie (51%) |
| 41 | 33 | letisko, leta, ryanair, let, letecký, linka, cestujúci, lietať, letenka, bratislava | [doplniť] | ekonomika (61%) |
| 42 | 82 | potravina, mäso, výrobok, víno, kvalita potravina, alkohol, potravinár, masel, kvalita, cena | [doplniť] | ekonomika (74%) |
| 43 | 38 | ropa, cena, cena ropa, barel, zlato, ropa klesnúť, benzín, klesnúť, produkcia, rop | [doplniť] | ekonomika (100%) |
| 44 | 24 | dôchodok, penzia, dôchodkový, sociálny, dôchodec, dôchodkový vek, strop, poistenie, richter, starobný dôchodok | [doplniť] | ekonomika (79%) |
| 45 | 82 | mzda, práca, nezamestnanosť, minimálny mzda, minimálny, zamestnanec, pracovník, zvýšenie, percent, odborár | [doplniť] | ekonomika (85%) |
| 46 | 35 | film, herec, filmový, zomrieť, režisér, herečka, festival, zomrieť herec, cannes, filmový festival | [doplniť] | kultura (66%) |
| 47 | 35 | kniha, spisovateľka, čitateľ, literatúra, preklad, denník, divadlo, knižnica, kultúrny, zomrieť | [doplniť] | kultura (71%) |
| 48 | 29 | chrípka, osýpok, epidémia, zaznamenať, očkovanie, horúčka, prípad, zaznamenať prípad, dieťa, ochorenie | [doplniť] | svet (69%) |
| 49 | 16 | psa, výroba, auto, škoda, renault, závod, značka, auto čín, výroba presunúť, presunúť nemecko | [doplniť] | ekonomika (94%) |
| 50 | 24 | dielo, umenie, výstava, fotograf, maľba, galéria, tvorba, kultúrny, súťaž, pamiatka | [doplniť] | kultura (38%) |
| 51 | 17 | bitcoin, bitcoina, kurz bitcoina, kurz, kryptomen, kryptomena, dolár, kryptomieň, obísť, bublina | [doplniť] | ekonomika (94%) |
| 52 | 18 | hoax, hoaxy, šíriť, dezinformačný, starý, článok, prevziať, šíriteľ, šíriteľ hoax, vakcín | [doplniť] | svet (89%) |
| 53 | 16 | auto, vozidlo, elektrický, elektrický auto, elektromobil, model, plugin, hybrida, hybridný, stanica | [doplniť] | auto (44%) |
| 54 | 53 | model, auto, suv, autosalón, predstaviť, škoda, jaguar, ford, kôň, motor | [doplniť] | auto (92%) |
| 55 | 74 | námestie, mesto, bratislava, mestský, parkovací, park, bratislavský, ulica, centrum, developer | [doplniť] | bratislava (81%) |
| 56 | 86 | zdravotníctvo, nemocnica, lekár, drucker, zdravotný, starostlivosť, pacient, ambulancia, ministerstvo zdravotníctvo, poisťovňa | [doplniť] | domov (76%) |
| 57 | 22 | akciový, akciový trh, trh, burza, americký akciový, posilniť, trh usa, rásť, index, technologický | [doplniť] | ekonomika (95%) |
| 58 | 68 | daňový, daň, dph, zákon, priznanie, eurofond, firma, úrad, slovensko, elektronický | [doplniť] | ekonomika (82%) |
| 59 | 17 | dieťa, narodiť, pôrod, maternica, žena, pôrodný asistentka, pôrodnica, antikoncepcia, darkyňa, pôrodný | [doplniť] | svet (53%) |
| 60 | 75 | mozog, vedec, srdce, rakovina, krv, choroba, biológia, výskumník, cukor, bunka | [doplniť] | primar (53%) |
| 61 | 19 | zisk, čistý zisk, čistý, klesnúť, strata, percent, koncerná, klesnúť percent, automobilka, zaznamenať | [doplniť] | ekonomika (100%) |
| 62 | 19 | hračko, lego, nestlé, prevádzo, ikea, starbucks, čínsky, internetový, tržba, čín | [doplniť] | ekonomika (95%) |
| 63 | 50 | nhl, zápas, boston, hráč, zápas zápas, tatar, chár, slovák, hráč nhl, ahl | [doplniť] | sport (100%) |
| 64 | 70 | liga, gól, slovan, zápas, žilina, prehrať, streliť, bystrica, trenčín, majster | [doplniť] | sport (100%) |
| 65 | 25 | bývanie, hypoték, úver, byt, nehnuteľnosť, stavebný, úver bývanie, banka, novela, koniec augusta | [doplniť] | ekonomika (84%) |
| 66 | 31 | dopravný, dopravný hádanka, kolón, bratislava, vodič, hádanka, premávka, zdržanie, križovatka, doprava | [doplniť] | auto (42%) |
| 67 | 39 | klub, hráč, pôsobiť, hosťovanie, trnava, slovan, slovana, posila, slovenský, slovák | [doplniť] | sport (100%) |
| 68 | 20 | rozpočet, rozpočtový, schodok, deficit, financie, návrh rozpočet, návrh, verejný, budúci, rozpočet deficit | [doplniť] | ekonomika (95%) |
| 69 | 37 | mhd, električka, linka, doprava, trolejbus, námestie, cestovný, bratislavský, bratislava, cestovný poriadok | [doplniť] | bratislava (81%) |
| 70 | 20 | érsek, obchvat, výstavba, diaľnica, minister doprava, ciesto, infraštruktúra, koncesionár, doprava, trat | [doplniť] | ekonomika (80%) |
| 71 | 17 | inflácia, cena, eurozón, inflácia eurozón, zrýchliť, spotrebiteľský cena, spotrebiteľský, inflačný, percent, rast | [doplniť] | ekonomika (100%) |
| 72 | 60 | liga, ligua, gól, výsledok, liverpool, český liga, zápas, juventus, liga majster, prevewa | [doplniť] | sport (100%) |
| 73 | 47 | manchester, united, arsenal, barcelon, bayerna, klub, prestup, manchester united, prestúpiť, pôsobiť | [doplniť] | sport (100%) |
| 74 | 30 | grécko, banka, európsky centrálny, eurozón, centrálny banka, dlh, centrálny, grécky, menový fond, fond | [doplniť] | ekonomika (90%) |
| 75 | 58 | irán, jadrový, iránsky, dohoda, jadrový dohoda, teherán, dohoda irán, arábia, usa, trump | [doplniť] | svet (91%) |
| 76 | 62 | ekonomika, rast, percent, klesnúť, vzrásť, štvrťrok, slovenský ekonomika, eurozón, nemecký, hospodársky | [doplniť] | ekonomika (100%) |
| 77 | 23 | banka, bankový, zisk, bankový sektor, sektor, úver, zisk eur, dosiahnuť koniec, eur, čistý | [doplniť] | ekonomika (96%) |
| 78 | 22 | banka, centrálny banka, centrálny, sadzba, úrokový sadzba, úrokový, kurz, menový, mena, koruna | [doplniť] | ekonomika (100%) |
| 79 | 63 | korupcia, exprezident, súd, väzenie, korupčný, protikorupčný, vydať zatykač, zatykač, silv, boj korupcia | [doplniť] | svet (76%) |
| 80 | 26 | venezuel, guaidó, venezuelský, maduro, opozícia, venezuelský opozícia, humanitárny, zhromaždenie, prezident, prezident venezuel | [doplniť] | svet (96%) |
| 81 | 25 | hongkong, protest, hongkonský, demonštrant, čín, demonštrant hongkong, maska, prodemokratický, taiwan, čínsky | [doplniť] | svet (100%) |
| 82 | 21 | špionáž, ukrajinský, ruský, tajný služba, diplomat, ruska, obvinenie, poradca, suščenko, malofejev | [doplniť] | svet (95%) |
| 83 | 74 | obchodný, clo, čín, usa, čínsky, čína, peking, obchod, dohoda, americký | [doplniť] | ekonomika (89%) |
| 84 | 81 | turecký, tureck, erdogan, turecko, súd, novinár, pokus, gülena, genocíd, prevrat | [doplniť] | svet (99%) |
| 85 | 94 | trump, trumpov, trumpa, prezident, americký prezident, americký, republikán, fbi, trumpový, kampaňa | [doplniť] | svet (97%) |
| 86 | 65 | severný, kim, kľdr, kórea, severný kórea, čongun, kim čongun, japonsko, kórei, južný | [doplniť] | svet (94%) |
| 87 | 77 | izrael, izraelský, palestínčan, izraela, pásmo, jeruzalem, palestínsky, gazy, pásmo gazy, izraelskí | [doplniť] | svet (99%) |
| 88 | 15 | srbsko, schengena, únia, vzťah, chorvátsko, členstvo, vstup, merkelová, členstvo únia, chorvátsky premiér | [doplniť] | svet (80%) |
| 89 | 39 | ruský, putin, putina, chodorkovský, protest, opozičný, putinov, demonštrácia, ruský polícia, navaľný | [doplniť] | svet (97%) |
| 90 | 53 | eú, európsky, únia, juncker, európsky komisie, komisie, európa, leyenová, vyšehradský, euroskupin | [doplniť] | svet (60%) |
| 91 | 25 | katalánsky, puigdemont, španielsky, katalánska, nezávislosť, nezávislosť katalánska, katalánsky parlament, premiér, katalánsky premiér, súd | [doplniť] | svet (100%) |
| 92 | 24 | štrajk, protest, násilie, štrajka, demonštrant, demonštrácia, štrajkovať, francúzsky, nepokoj, paríž | [doplniť] | svet (71%) |
| 93 | 85 | trestný, kauza, súd, prokuratúra, oznámenie, obžalovaný, podať, trestný oznámenie, pojednávanie, polícia | [doplniť] | domov (89%) |
| 94 | 37 | ukrajina, donbas, ukrajinský, porošenko, ukrajine, ruský, ruska, rusko, zelenskyj, ukrajinský prezident | [doplniť] | svet (95%) |
| 95 | 16 | kočner, trnka, haščák, gorily, nahrávka, nahrávka gorily, gorila, čižnár, kočnerov, lučanský | [doplniť] | domov (94%) |
| 96 | 20 | policajný, policajt, policajný prezident, inšpekcia, polícia, fedor, kaliňák, lučanský, prezident, gašpar funkcia | [doplniť] | domov (70%) |
| 97 | 29 | nato, stoltenberg, základňa, severný macedónsko, rusko, macedónsko, aliancia, jens stoltenberg, jens, šéf nato | [doplniť] | svet (97%) |
| 98 | 33 | vražda, kuciak, vražda kuciak, novinára, prípad, zavraždiť, vyšetrovanie, rozhovor, miesto čin, novinár | [doplniť] | domov (64%) |
| 99 | 70 | obrana, vojenský, minister obrana, gajdoš, misia, vojak, vojac, minister, cvičenie, armáda | [doplniť] | domov (61%) |
| 100 | 18 | raketa, zmluva, rakto, likvidácia rakto, dolet, rusko, likvidácia, rakto stredný, putin, protiraketový | [doplniť] | svet (100%) |
| 101 | 23 | voľba, prezidentský, prezident, volieb, prezidentský voľba, výsledok, opakovaný, kenský, zložiť, sľub | [doplniť] | svet (96%) |
| 102 | 23 | le, penová, macron, penov, macronov, le penov, le penová, národný front, penov strana, penový | [doplniť] | svet (96%) |
| 103 | 50 | droga, drogový, kokaín, marihuan, trest smrť, pašovanie, trest, kilogram, smrť, cigareta | [doplniť] | svet (84%) |
| 104 | 22 | orbán, orbána, maďarsko, vláda, maďarský, poľský, jobbik, fidesz, seehofer, morawiecki | [doplniť] | svet (82%) |
| 105 | 31 | merkelová, kancelárka, merkelov, strana, voľba, spd, populista, väčšina nemec, kresťanskodický únia, kresťanskodický | [doplniť] | svet (94%) |
| 106 | 59 | sýrsky, sýria, turecký, sýrii, turecko, kurdský, dobyť, sila, ofenzív, mesto | [doplniť] | svet (97%) |
| 107 | 40 | poslanec, parlament, pléň, návrh, viskupič, rokovanie, schôdza, rokovací poriadok, poslanec zvoliť, výbor | [doplniť] | domov (90%) |
| 108 | 40 | islamský štát, islamský, štát, civilista, iracký, nálet, sýrii, bojovník, sýrsky, irak | [doplniť] | svet (100%) |
| 109 | 19 | ústavný, súd, sudca, ústavný súd, kandidát, ústavný sudca, kandidát ústavný, profil, poslanec kandidát, voliť | [doplniť] | domov (89%) |
| 110 | 29 | sudca, súdny, súdny rada, rada, disciplinárny, justícia, gál, súd, spravodlivosť, súdny rád | [doplniť] | domov (100%) |
| 111 | 24 | útok, nigéria, militant, ozbrojenec, kostol, človek, samovražedný, prežiť, vyžiadať, blízkosť | [doplniť] | svet (100%) |
| 112 | 31 | taliban, afganistane, afganský, afganistan, útok, americký vojak, vojak, prihlásiť, kábuť, operácia | [doplniť] | svet (100%) |
| 113 | 44 | útok, útočník, terorizmus, muž, teroristický, teroristický útok, islamský, islamský štát, bombový, bombový útok | [doplniť] | svet (100%) |
| 114 | 72 | streľba, útočník, zastreliť, muž, polícia, policajt, človek, nož, zraniť, incident | [doplniť] | svet (88%) |
| 115 | 44 | matovič, reakcia, fico, minúta, gašpar, minúta minúta, kaliňák, pellegrin, oľano, danko | [doplniť] | domov (82%) |
| 116 | 120 | strana, kandidát, voľba, kandidátka, kisko, smk, prieskum, smer, volieb, čaputový | [doplniť] | domov (83%) |
| 117 | 28 | babiš, zeman, vláda, čssd, ano, babiša, rokovať, vláda zeman, vymenovať, minister | [doplniť] | svet (71%) |
| -1 | 2254 | — | — | svet (38%) |

## Citlivosť UMAP + HDBSCAN (Sekcia 4)

|   n_neighbors | selection   |   min_cluster_size |   n_clusters |   noise_share |   v_measure |   ari |   v_measure_no_noise |   ari_no_noise |
|--------------:|:------------|-------------------:|-------------:|--------------:|------------:|------:|---------------------:|---------------:|
|             5 | eom         |                 15 |           86 |         0.355 |       0.333 | 0.109 |                0.421 |          0.232 |
|             5 | eom         |                 40 |            2 |         0.000 |       0.285 | 0.130 |                0.285 |          0.130 |
|             5 | eom         |                100 |            2 |         0.000 |       0.285 | 0.130 |                0.285 |          0.130 |
|             5 | leaf        |                 15 |          102 |         0.453 |       0.273 | 0.015 |                0.390 |          0.053 |
|             5 | leaf        |                 40 |           34 |         0.492 |       0.275 | 0.062 |                0.426 |          0.136 |
|             5 | leaf        |                100 |           11 |         0.483 |       0.249 | 0.082 |                0.409 |          0.275 |
|            15 | eom         |                 15 |           56 |         0.426 |       0.363 | 0.132 |                0.487 |          0.278 |
|            15 | eom         |                 40 |            2 |         0.000 |       0.294 | 0.132 |                0.294 |          0.132 |
|            15 | eom         |                100 |            2 |         0.000 |       0.294 | 0.132 |                0.294 |          0.132 |
|            15 | leaf        |                 15 |           70 |         0.544 |       0.294 | 0.027 |                0.469 |          0.093 |
|            15 | leaf        |                 40 |           28 |         0.521 |       0.295 | 0.067 |                0.472 |          0.168 |
|            15 | leaf        |                100 |           12 |         0.571 |       0.375 | 0.208 |                0.582 |          0.581 |
|            50 | eom         |                 15 |            2 |         0.000 |       0.296 | 0.131 |                0.296 |          0.131 |
|            50 | eom         |                 40 |            2 |         0.000 |       0.296 | 0.131 |                0.296 |          0.131 |
|            50 | eom         |                100 |            2 |         0.000 |       0.296 | 0.131 |                0.296 |          0.131 |
|            50 | leaf        |                 15 |           56 |         0.625 |       0.269 | 0.010 |                0.488 |          0.113 |
|            50 | leaf        |                 40 |           25 |         0.579 |       0.302 | 0.093 |                0.515 |          0.237 |
|            50 | leaf        |                100 |           10 |         0.534 |       0.379 | 0.185 |                0.604 |          0.564 |

## Prefix embeddingového modelu (Sekcia 4)

| model             | prefix    |   v_measure_mean |   v_measure_std |
|:------------------|:----------|-----------------:|----------------:|
| e5-sk-small       | ''        |           0.3590 |          0.0085 |
| e5-sk-small-query | 'query: ' |           0.3503 |          0.0053 |
