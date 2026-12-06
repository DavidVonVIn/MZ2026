# Výsledky · 20ng

## Dáta (Sekcia 3)

| Vlastnosť | Hodnota |
|---|---|
| Počet dokumentov | 18174 |
| Počet skutočných kategórií | 20 |
| Priemerná dĺžka dokumentu (slová) | 187.6 |
| Medián dĺžky dokumentu (slová) | 86 |
| Zdroj a licencia | public domain (scikit-learn fetch_20newsgroups) |

Rozdelenie kategórií: soc.religion.christian 974, rec.sport.hockey 970, rec.motorcycles 963, sci.crypt 960, comp.sys.ibm.pc.hardware 959, comp.windows.x 954, sci.med 954, sci.electronics 952, sci.space 950, comp.graphics 949, rec.sport.baseball 945, comp.os.ms-windows.misc 938, misc.forsale 934, rec.autos 924, comp.sys.mac.hardware 923, talk.politics.mideast 912, talk.politics.guns 884, alt.atheism 776, talk.politics.misc 754, talk.religion.misc 599

## Predspracovanie (Sekcia 3)

Pred: 18846, prázdne: 515, krátke: 91, duplicitné: 66, po: 18174.

- Pôvodný: ------------ Part 14 of 14 ------------ M<1D9&;"P4U/M[>V+BXN+-#0T-#0TQ33%Q6=G9V=G#P\/#P\/9V?%Q<7%Q30T M-#0T-#0TBXOM[>WM4U.PL+"P&1D9&1D9&1D9&1D9&1D9&1D9&1D9<7%Q<7$9 M&7%Q<7%Q<=+2TCT]/9F9F0,#7EY>N[N[*BHJ>GIZW]_?W]_?W]]'1T='I:6E MI4='I:6E"PL+"V9FQ,0Q,8>'AX>'AX>'AX>'AX>'AX>'AX>'AX>'AS$Q,<3$ MQ&9F9F9F"PL+"PL+I:6EI:6EI4='1T='1T='W]_?>GIZ*BJ[N[N[NUY>`P.9 MF3W2<1D9&;"P4U/M[8N+-#0T-#0T-#0T-#0T-#0T-,7%Q<7%9
- TF-IDF vetva: bxn tq tbxom wm pl tct ey bhj gizw mi pl fq ax ax ax ax ax ax ax mq pl pl ei ei giz bj nuy mf tq nrizwt mf ax ax ax ax ax ax max ax ax ax ax ax ax ax ax ax ax ax ax ax ax max ax ax ax ax ax ax ax ax ax ax ax ax ax ax max ax ax ax ax ax ax ax ax ax ax ax ax ax ax max ax ax ax ax ax ax ax ax ax ax ax ax ax ax max ax ax ax ax ax ax ax ax qq pl wwk mw giz km tm uy yf mf nrhj mf qax ax ax ax ax ax ax a
- Embeddingová vetva: ------------ Part 14 of 14 ------------ M<1D9&;"P4U/M[>V+BXN+-#0T-#0TQ33%Q6=G9V=G#P\/#P\/9V?%Q<7%Q30T M-#0T-#0TBXOM[>WM4U.PL+"P&1D9&1D9&1D9&1D9&1D9&1D9&1D9<7%Q<7$9 M&7%Q<7%Q<=+2TCT]/9F9F0,#7EY>N[N[*BHJ>GIZW]_?W]_?W]]'1T='I:6E MI4='I:6E"PL+"V9FQ,0Q,8>'AX>'AX>'AX>'AX>'AX>'AX>'AX>'AS$Q,<3$ MQ&9F9F9F"PL+"PL+I:6EI:6EI4='1T='1T='W]_?>GIZ*BJ[N[N[NUY>`P.9 MF3W2<1D9&;"P4U/M[8N+-#0T-#0T-#0T-#0T-#0T-,7%Q<7%9

## Vyhodnotenie (Sekcia 4)

| Metrika | tfidf + KMeans (k=20, známe) | tfidf + KMeans (k=28, silhouette) | e5-sk-small + KMeans (k=20, známe) | e5-sk-small + KMeans (k=2, silhouette) | e5-sk-small + UMAP + HDBSCAN (eom) | e5-sk-small + UMAP + HDBSCAN (leaf) |
|---|---|---|---|---|---|---|
| Počet zhlukov | 20 | 28 | 20 | 2 | 91 | 148 |
| Podiel šumu | 0.0% | 0.0% | 0.0% | 0.0% | 36.3% | 63.5% |
| V-measure | 0.410 | 0.411 | 0.533 | 0.224 | 0.504 | 0.331 |
| V-measure bez šumu | — | — | — | — | 0.675 | 0.624 |
| Homogeneity | 0.399 | 0.423 | 0.531 | 0.138 | 0.494 | 0.297 |
| Homogeneity bez šumu | — | — | — | — | 0.737 | 0.810 |
| Completeness | 0.422 | 0.400 | 0.535 | 0.598 | 0.515 | 0.373 |
| Completeness bez šumu | — | — | — | — | 0.622 | 0.508 |
| ARI | 0.209 | 0.210 | 0.385 | 0.065 | 0.154 | 0.006 |
| ARI bez šumu | — | — | — | — | 0.553 | 0.243 |
| Silhouette (kosínus, vlastný priestor) | 0.095 | 0.108 | 0.042 | 0.084 | 0.018 | 0.067 |
| Davies-Bouldin (vlastný priestor) | 3.699 | 3.390 | 5.015 | 4.632 | 3.596 | 3.489 |
| V-measure, priemer 10 seedov | 0.407 | 0.400 | 0.532 | 0.224 | 0.504 | 0.333 |
| Stabilita: priemerné ARI medzi seedmi | 0.581 | 0.557 | 0.770 | 0.999 | 0.611 | 0.576 |
| Nové dokumenty: podiel priradených | 100.0% | 100.0% | 100.0% | 100.0% | 61.9% | 28.4% |
| Nové dokumenty: ARI | 0.225 | 0.213 | 0.382 | 0.065 | 0.145 | 0.003 |
| Čas reprezentácie (s) | 3.928 | 3.928 | 181.288 | 181.288 | 181.288 | 181.288 |
| Čas zhlukovania (s) | 1.279 | 1.178 | 2.791 | 0.355 | 7.952 | 8.149 |

## Popis zhlukov (Sekcia 4)

### tfidf + KMeans (k=20, známe)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 569 | does, does know, know, thanks, does anybody, anybody, like, anybody know, information, use | [doplniť] | comp.graphics (11%) |
| 1 | 1015 | god, jesus, christ, bible, church, people, faith, christian, believe, christians | [doplniť] | soc.religion.christian (63%) |
| 2 | 411 | israel, israeli, jews, arab, jewish, arabs, palestinian, palestinians, people, state | [doplniť] | talk.politics.mideast (91%) |
| 3 | 794 | thanks, advance, thanks advance, hi, mail, know, looking, help, like, email | [doplniť] | comp.graphics (18%) |
| 4 | 645 | windows, dos, dos dos, file, microsoft, ms, os, files, use, run | [doplniť] | comp.os.ms-windows.misc (64%) |
| 5 | 779 | game, team, hockey, play, games, season, period, pit, la, nhl | [doplniť] | rec.sport.hockey (90%) |
| 6 | 1096 | gun, people, government, president, fbi, think, law, right, don, said | [doplniť] | talk.politics.guns (50%) |
| 7 | 918 | don, know, don know, think, just, like, don think, people, want, ve | [doplniť] | alt.atheism (9%) |
| 8 | 629 | space, nasa, launch, earth, shuttle, orbit, mission, solar, satellite, spacecraft | [doplniť] | sci.space (81%) |
| 9 | 609 | edu, com, cs, university, send, apr, os, gordon banks, geb, pitt edu | [doplniť] | sci.med (18%) |
| 10 | 546 | key, encryption, clipper, chip, keys, government, security, escrow, privacy, des | [doplniť] | sci.crypt (94%) |
| 11 | 603 | sale, shipping, offer, new, condition, price, asking, excellent, sell, wolverine | [doplniť] | misc.forsale (87%) |
| 12 | 1640 | people, like, think, don, just, know, say, time, health, point | [doplniť] | sci.med (29%) |
| 13 | 3241 | ax, ax ax, max, max ax, ax max, pl, ei, di, cx, tm | [doplniť] | sci.electronics (12%) |
| 14 | 1118 | card, mhz, monitor, mb, bit, video, mac, bus, apple, use | [doplniť] | comp.sys.mac.hardware (36%) |
| 15 | 644 | year, team, game, hit, games, players, baseball, won, league, good | [doplniť] | rec.sport.baseball (88%) |
| 16 | 526 | drive, scsi, disk, drives, hard, ide, controller, mb, floppy, hard drive | [doplniť] | comp.sys.ibm.pc.hardware (43%) |
| 17 | 997 | car, bike, engine, cars, just, like, good, miles, ride, new | [doplniť] | rec.autos (49%) |
| 18 | 1147 | file, image, edu, use, program, jpeg, window, available, files, ftp | [doplniť] | comp.windows.x (51%) |
| 19 | 247 | armenian, armenians, turkish, armenia, turkey, people, turks, genocide, azerbaijan, russian | [doplniť] | talk.politics.mideast (94%) |

### tfidf + KMeans (k=28, silhouette)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 505 | key, encryption, clipper, chip, keys, government, escrow, security, des, algorithm | [doplniť] | sci.crypt (95%) |
| 1 | 532 | year, hit, team, players, game, won, runs, league, good, pitching | [doplniť] | rec.sport.baseball (91%) |
| 2 | 860 | gun, people, government, president, mr, law, right, think, don, state | [doplniť] | talk.politics.guns (37%) |
| 3 | 385 | com, edu, os, irq, netcom com, netcom, cs, corp, ibm, modem | [doplniť] | talk.politics.guns (14%) |
| 4 | 524 | drive, scsi, drives, disk, hard, ide, controller, mb, floppy, hard drive | [doplniť] | comp.sys.ibm.pc.hardware (43%) |
| 5 | 788 | windows, file, dos, files, use, os, program, ms, run, win | [doplniť] | comp.os.ms-windows.misc (57%) |
| 6 | 472 | team, pit, hockey, play, season, period, det, la, pts, bos | [doplniť] | rec.sport.hockey (94%) |
| 7 | 235 | armenian, armenians, turkish, armenia, turkey, turks, people, genocide, azerbaijan, russian | [doplniť] | talk.politics.mideast (96%) |
| 8 | 507 | does, does know, know, thanks, does anybody, anybody, anybody know, like, help, mail | [doplniť] | comp.graphics (12%) |
| 9 | 2590 | ax, ax ax, max, max ax, ax max, pl, ei, di, cx, tm | [doplniť] | comp.graphics (8%) |
| 10 | 380 | fbi, koresh, batf, compound, did, gas, children, people, president, agents | [doplniť] | talk.politics.guns (61%) |
| 11 | 684 | like, just, sounds, don, know, sounds like, looks, people, looks like, good | [doplniť] | rec.motorcycles (10%) |
| 12 | 837 | god, jesus, christ, bible, church, lord, faith, sin, christian, people | [doplniť] | soc.religion.christian (64%) |
| 13 | 416 | bike, dod, ride, riding, bikes, motorcycle, just, helmet, road, like | [doplniť] | rec.motorcycles (95%) |
| 14 | 732 | card, mhz, video, mb, bus, monitor, bit, dx, ram, cards | [doplniť] | comp.sys.ibm.pc.hardware (34%) |
| 15 | 581 | sale, offer, shipping, condition, price, new, asking, excellent, sell, best offer | [doplniť] | misc.forsale (87%) |
| 16 | 273 | heard, ve heard, ve, know, just, like, people, said, think, good | [doplniť] | rec.autos (11%) |
| 17 | 622 | medical, health, cancer, disease, patients, hiv, people, said, doctor, treatment | [doplniť] | sci.med (78%) |
| 18 | 583 | think, don, don think, just, people, good, know, like, right, time | [doplniť] | alt.atheism (10%) |
| 19 | 1071 | people, don, say, believe, evidence, does, just, religion, think, god | [doplniť] | alt.atheism (29%) |
| 20 | 521 | space, nasa, launch, earth, orbit, shuttle, mission, solar, moon, satellite | [doplniť] | sci.space (88%) |
| 21 | 81 | geb, gordon banks, pitt edu, dsl pitt, edu shameful, geb cadre, cadre dsl, surrender soon, intellect geb, dsl | [doplniť] | sci.med (94%) |
| 22 | 560 | car, cars, engine, oil, ford, dealer, just, miles, new, like | [doplniť] | rec.autos (81%) |
| 23 | 397 | game, games, espn, hockey, baseball, night, don, fans, play, time | [doplniť] | rec.sport.hockey (67%) |
| 24 | 394 | israel, israeli, jews, arab, jewish, arabs, palestinian, palestinians, people, state | [doplniť] | talk.politics.mideast (92%) |
| 25 | 813 | file, image, window, edu, jpeg, available, program, server, ftp, use | [doplniť] | comp.windows.x (69%) |
| 26 | 752 | thanks, advance, thanks advance, mail, hi, know, help, looking, info, email | [doplniť] | comp.graphics (19%) |
| 27 | 1079 | use, power, used, just, wire, don, circuit, need, ground, problem | [doplniť] | sci.electronics (40%) |

### e5-sk-small + KMeans (k=20, známe)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 818 | vitamin, doctor, patients, medical, msg, don, disease, like, food, know | [doplniť] | sci.med (88%) |
| 1 | 923 | gun, fbi, people, guns, batf, koresh, did, law, weapons, right | [doplniť] | talk.politics.guns (62%) |
| 2 | 994 | thanks, windows, program, graphics, file, know, files, like, does, looking | [doplniť] | comp.graphics (46%) |
| 3 | 1075 | just, suck, don, cubs suck, suck cubs, cubs, like, think, said, say | [doplniť] | rec.motorcycles (12%) |
| 4 | 825 | thanks, mail, know, address, list, email, does, like, send, edu | [doplniť] | sci.electronics (11%) |
| 5 | 740 | ax, ax ax, max, max ax, ax max, edu, file, pl, com, information | [doplniť] | sci.space (11%) |
| 6 | 1343 | car, bike, engine, just, cars, like, don, good, know, new | [doplniť] | rec.autos (50%) |
| 7 | 781 | windows, just, use, software, like, don, computer, dos, time, os | [doplniť] | comp.os.ms-windows.misc (24%) |
| 8 | 869 | sale, shipping, new, price, offer, condition, asking, st, sell, wolverine | [doplniť] | misc.forsale (76%) |
| 9 | 784 | drive, windows, disk, dos, scsi, problem, drives, controller, hard, bios | [doplniť] | comp.sys.ibm.pc.hardware (37%) |
| 10 | 737 | wire, use, power, circuit, ground, voltage, wiring, battery, like, current | [doplniť] | sci.electronics (62%) |
| 11 | 1533 | god, jesus, people, bible, christ, church, christian, believe, christians, say | [doplniť] | soc.religion.christian (53%) |
| 12 | 837 | game, team, hockey, play, season, games, period, pit, nhl, la | [doplniť] | rec.sport.hockey (96%) |
| 13 | 673 | window, db, db db, widget, display, use, server, file, image, lib | [doplniť] | comp.windows.x (83%) |
| 14 | 1253 | people, don, think, government, just, right, like, say, make, know | [doplniť] | talk.politics.misc (34%) |
| 15 | 590 | key, encryption, clipper, chip, keys, government, escrow, nsa, algorithm, clipper chip | [doplniť] | sci.crypt (94%) |
| 16 | 773 | armenian, armenians, israel, people, turkish, jews, said, israeli, war, jewish | [doplniť] | talk.politics.mideast (86%) |
| 17 | 1020 | card, mhz, mb, scsi, bit, video, monitor, bus, board, does | [doplniť] | comp.sys.ibm.pc.hardware (35%) |
| 18 | 821 | space, orbit, nasa, earth, shuttle, like, moon, time, just, launch | [doplniť] | sci.space (78%) |
| 19 | 785 | year, game, baseball, team, hit, games, players, good, won, runs | [doplniť] | rec.sport.baseball (93%) |

### e5-sk-small + KMeans (k=2, silhouette)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 9984 | people, don, just, think, like, god, know, time, said, did | [doplniť] | soc.religion.christian (10%) |
| 1 | 8190 | ax, ax ax, max, max ax, ax max, use, edu, file, like, windows | [doplniť] | comp.sys.ibm.pc.hardware (12%) |

### e5-sk-small + UMAP + HDBSCAN (eom)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 1712 | game, team, games, year, season, hockey, play, players, league, win | [doplniť] | rec.sport.hockey (51%) |
| 1 | 806 | medical, cancer, disease, patients, health, hiv, treatment, doctor, vitamin, food | [doplniť] | sci.med (94%) |
| 2 | 216 | armenian, armenians, turkish, turkey, said, people, armenia, azerbaijan, turks, genocide | [doplniť] | talk.politics.mideast (98%) |
| 3 | 565 | israel, israeli, jews, arab, jewish, arabs, palestinian, war, kuwait, people | [doplniť] | talk.politics.mideast (89%) |
| 4 | 1683 | car, bike, engine, cars, just, like, dod, miles, good, ride | [doplniť] | rec.motorcycles (46%) |
| 5 | 713 | key, clipper, encryption, chip, government, keys, escrow, nsa, clipper chip, security | [doplniť] | sci.crypt (90%) |
| 6 | 41 | photography, kirlian, kirlian photography, leaf, pictures, krillean, fields, object, carl, energy | [doplniť] | sci.med (90%) |
| 7 | 18 | water, cooling, steam, towers, plants, cooling towers, nuclear, plant, fossil, tower | [doplniť] | sci.electronics (83%) |
| 8 | 29 | hotel, voucher, package, vacation, ticket, nights, offer, days nights, price, round trip | [doplniť] | misc.forsale (97%) |
| 9 | 37 | dialing, phone, tone, dial, number, germany, wall, sweden, tone dialing, al | [doplniť] | sci.electronics (81%) |
| 10 | 63 | space, launch, earth, venus, spacecraft, satellite, nasa, mars, solar, lunar | [doplniť] | sci.space (98%) |
| 11 | 17 | bob beauchaine, said queens, bobbe, bobbe vice, blew bronx, queens, queens stay, bronx away, ico tek, beauchaine | [doplniť] | alt.atheism (100%) |
| 12 | 24 | insurance, health, private, health insurance, health care, care, canada, canadian, private insurance, doctors | [doplniť] | talk.politics.misc (92%) |
| 13 | 21 | ax, ax ax, max, max ax, ax max, pl, ei, di, tm, wm | [doplniť] | comp.os.ms-windows.misc (76%) |
| 14 | 227 | space, shuttle, orbit, launch, moon, hst, nasa, cost, dc, mission | [doplniť] | sci.space (98%) |
| 15 | 31 | mission, orbit, spacecraft, pluto, solar, probes, mother ship, drag, sail, drag free | [doplniť] | sci.space (100%) |
| 16 | 82 | oort, gamma, oort cloud, cloud, distribution, energy, grbs, galaxy, gamma ray, pluto | [doplniť] | sci.space (85%) |
| 17 | 550 | fbi, koresh, batf, compound, gas, did, children, people, atf, agents | [doplniť] | talk.politics.guns (62%) |
| 18 | 30 | president, stephanopoulos, mr stephanopoulos, mr, ms myers, myers, ms, think, going, jobs | [doplniť] | talk.politics.misc (93%) |
| 19 | 29 | celp, voice, speech, gsm, compression, audio, dsp, svs, kbps, info | [doplniť] | sci.crypt (86%) |
| 20 | 85 | image, jpeg, edu, graphics, dos, file, ftp, dos dos, pub, available | [doplniť] | comp.graphics (56%) |
| 21 | 22 | key, ripem, des, cryptography, rsa, crypt, pgp, cipher, public, public key | [doplniť] | sci.crypt (95%) |
| 22 | 17 | graphics, comp, comp graphics, aspects graphics, group, liefting, aspects, groups, newsgroup, split | [doplniť] | comp.graphics (82%) |
| 23 | 30 | drugs, drug, drug users, drug use, marijuana, cocaine, war drugs, use, users, illegal | [doplniť] | talk.politics.misc (87%) |
| 24 | 27 | fonts, font, truetype, tt, atm, tt fonts, windows, type, truetype fonts, characters | [doplniť] | comp.os.ms-windows.misc (89%) |
| 25 | 87 | printer, print, hp, deskjet, ink, laser, printers, printing, postscript, bj | [doplniť] | comp.os.ms-windows.misc (43%) |
| 26 | 26 | monitor, computer, power, turn, electricity, computers, consumption, hours, turning, power consumption | [doplniť] | comp.sys.mac.hardware (81%) |
| 27 | 19 | wolverine, st, appears, art, comics, hulk, sabretooth, liefeld, man, cover | [doplniť] | misc.forsale (100%) |
| 28 | 39 | ye, lord, god, unto, shall, shalt, thou, drink, thee, love | [doplniť] | soc.religion.christian (51%) |
| 29 | 157 | gay, men, homosexual, sex, sexual, kinsey, homosexuals, cramer, clayton, people | [doplniť] | talk.politics.misc (92%) |
| 30 | 45 | death penalty, penalty, death, punishment, cruel, blacks, african, crime, crimes, society | [doplniť] | alt.atheism (51%) |
| 31 | 28 | eprom, phone, thanks, hc, manual, calculator, number, computer, does, washburn | [doplniť] | comp.sys.ibm.pc.hardware (32%) |
| 32 | 30 | government, libertarians, libertarian, party, regulation, libertarianism, society, parties, coercion, case | [doplniť] | talk.politics.misc (87%) |
| 33 | 33 | tax, taxes, clinton, deficit, vat, spending, bush, reagan, term, congress | [doplniť] | talk.politics.misc (94%) |
| 34 | 49 | militia, amendment, arms, bear arms, right, second amendment, bear, regulated, right people, constitution | [doplniť] | talk.politics.guns (76%) |
| 35 | 51 | irq, com, port, modem, interrupt, ports, mouse, lpt, card, com irq | [doplniť] | comp.sys.ibm.pc.hardware (78%) |
| 36 | 23 | revolver, semi, semi auto, gun, auto, kratz, safety, glock, trigger, revolvers | [doplniť] | talk.politics.guns (100%) |
| 37 | 109 | gun, guns, crime, firearms, gun control, control, homicide, rate, deaths, handguns | [doplniť] | talk.politics.guns (94%) |
| 38 | 29 | fan, cpu, heat, heat sink, sink, fans, cpu fan, dx, cpu fans, cooling | [doplniť] | comp.sys.ibm.pc.hardware (66%) |
| 39 | 68 | islam, qur, rushdie, islamic, muslims, muslim, muhammad, book, allah, khomeini | [doplniť] | alt.atheism (79%) |
| 40 | 47 | modem, bis, fax, modems, courier, bps, baud, fax modem, hst, sportster | [doplniť] | misc.forsale (40%) |
| 41 | 154 | post, don, just, say, posts, jim, joke, read, context, article | [doplniť] | talk.politics.mideast (18%) |
| 42 | 34 | radar, detector, detectors, radar detector, radar detectors, ka, valentine, car, throttle, illegal | [doplniť] | rec.autos (50%) |
| 43 | 44 | dx, mhz, dlc, speed, bus, motherboard, cyrix, cache, clock, faster | [doplniť] | comp.sys.ibm.pc.hardware (84%) |
| 44 | 22 | weick, dana weick, phone, dana, cpu, address, number, mail, send, cod | [doplniť] | misc.forsale (27%) |
| 45 | 197 | card, drivers, diamond, video, ati, driver, vesa, mode, cards, windows | [doplniť] | comp.sys.ibm.pc.hardware (36%) |
| 46 | 61 | bit, image, xv, color, images, colour, display, colors, bit image, screen | [doplniť] | comp.graphics (52%) |
| 47 | 623 | window, motif, widget, lib, sun, openwindows, server, xterm, display, use | [doplniť] | comp.windows.x (93%) |
| 48 | 23 | blue, boards, leds, green, solder, uv, led, blue leds, light, solder mask | [doplniť] | sci.electronics (96%) |
| 49 | 16 | monitor, problem, apple, screen, lcd, months, monitors, apple color, monitor power, power switch | [doplniť] | comp.sys.mac.hardware (50%) |
| 50 | 26 | copy, copy protection, program, protection, software, disk, pirates, schemes, pirating, users | [doplniť] | sci.electronics (100%) |
| 51 | 23 | nanao, trinitron, tube, viewsonic, monitor, sony, monitors, trinitron tube, nec, fg | [doplniť] | comp.sys.ibm.pc.hardware (96%) |
| 52 | 56 | monitor, vga, video, sync, apple, adapter, mac, monitors, cable, lc | [doplniť] | comp.sys.mac.hardware (66%) |
| 53 | 15 | pins, pin, connector, port, loopback, connect, serial, uart, loopback connector, serial port | [doplniť] | comp.sys.ibm.pc.hardware (67%) |
| 54 | 20 | article, edu, apr, quoting, article apr, com, ca, sktb demon, sage cc, sktb | [doplniť] | sci.crypt (25%) |
| 55 | 121 | mail, address, list, thanks, mailing, mailing list, mail address, com, send, email | [doplniť] | rec.sport.baseball (17%) |
| 56 | 20 | duo, apple, dock, powerbook, ram, problem, memory, machine, refreshing, software | [doplniť] | comp.sys.mac.hardware (100%) |
| 57 | 232 | feustel, koan, jimmy crack, crack koan, koan don, sorry, thanks, post, narrative, dear | [doplniť] | rec.sport.baseball (10%) |
| 58 | 22 | post, deleted, pleasure, thanks, seek, deleted easy, large capitals, flyers stall, evolution thanks, maybe post | [doplniť] | alt.atheism (14%) |
| 59 | 34 | cd, drive, drives, toshiba, cd rom, rom, nec, scsi, mb, rom drive | [doplniť] | comp.sys.mac.hardware (50%) |
| 60 | 21 | ms, microsoft, users, product, unix, innovative, marketing, survey, msdos, computer | [doplniť] | comp.os.ms-windows.misc (95%) |
| 61 | 44 | os, windows, apps, nt, dos, run, unix, windows apps, run windows, dos windows | [doplniť] | comp.os.ms-windows.misc (91%) |
| 62 | 39 | simms, simm, vram, mb, ns, memory, meg, bit, bit wide, vram simms | [doplniť] | comp.sys.mac.hardware (87%) |
| 63 | 22 | pds, nubus, slot, lc, card, lciii, pds slot, iisi, asante, cards | [doplniť] | comp.sys.mac.hardware (100%) |
| 64 | 27 | fpu, centris, apple, lc, coprocessor, mhz, option, iivx, math coprocessor, mac | [doplniť] | comp.sys.mac.hardware (96%) |
| 65 | 26 | dos, stacker, path, disk, doublespace, microsoft, doubledisk, dblspace, drive, windows | [doplniť] | comp.os.ms-windows.misc (65%) |
| 66 | 81 | windows, allocation, dos, memory, allocation unit, linked allocation, cross linked, emm, swap file, swap | [doplniť] | comp.os.ms-windows.misc (81%) |
| 67 | 23 | bus, isa, dma, isa bus, ide, eisa, mhz, sec, controller, transfer | [doplniť] | comp.sys.ibm.pc.hardware (91%) |
| 68 | 19 | tempest, equipment, emissions, electromagnetic, monitor, low radiation, laptops, phosphor, pick, radiation | [doplniť] | sci.crypt (84%) |
| 69 | 235 | voltage, output, circuit, power, input, current, use, signal, supply, amp | [doplniť] | sci.electronics (94%) |
| 70 | 51 | zip, cica, windows, workspace, pc win, pub pc, cica indiana, ftp cica, indiana edu, indiana | [doplniť] | comp.os.ms-windows.misc (86%) |
| 71 | 26 | ftp, know ftp, ftp sites, ftp site, thanks, site, renderman, sites, advance, din | [doplniť] | comp.graphics (46%) |
| 72 | 16 | shirts, shipping, folders, stamps, sell shirts, sell, willing sell, pay shipping, geneva, prices | [doplniť] | misc.forsale (69%) |
| 73 | 17 | disk, drive, internal, scsi, hard disk, hard, external, mac, cable, quantum | [doplniť] | comp.sys.mac.hardware (88%) |
| 74 | 139 | scsi, drive, ide, controller, mb, drives, slave, master, disk, jumper | [doplniť] | comp.sys.ibm.pc.hardware (83%) |
| 75 | 25 | science, methodology, scientific, rational, theory, hypotheses, empirical, pasteur, results, experiment | [doplniť] | sci.med (88%) |
| 76 | 78 | moral, objective, morality, immoral, subjective, morals, values, animals, science, thing | [doplniť] | alt.atheism (69%) |
| 77 | 22 | lens, camera, nikon, mm, zoom, bag, pouch, flash, plus, af | [doplniť] | misc.forsale (100%) |
| 78 | 83 | condition, asking, shipping, sale, offer, stereo, speakers, best offer, amp, remote | [doplniť] | misc.forsale (99%) |
| 79 | 42 | mary, god, sin, bernadette, maria, priest, christ, conception, blessed, church | [doplniť] | soc.religion.christian (90%) |
| 80 | 49 | games, sega, cd, genesis, sale, game, games sale, snes, trade, offer | [doplniť] | misc.forsale (98%) |
| 81 | 43 | picture sleeve, sleeve, picture, cds, cd, dk, sale, promo, clv, contains | [doplniť] | misc.forsale (100%) |
| 82 | 54 | marriage, homosexuality, god, homosexual, sex, married, paul, church, sin, christians | [doplniť] | soc.religion.christian (96%) |
| 83 | 54 | drive, meg, motherboard, mb, ram, monitor, floppy, sale, card, dx | [doplniť] | misc.forsale (83%) |
| 84 | 35 | sale, list sale, price, windows, manuals, disks, original, software, drive, working | [doplniť] | misc.forsale (94%) |
| 85 | 96 | tiff, format, gif, files, convert, file, formats, program, bmp, pcx | [doplniť] | comp.graphics (83%) |
| 86 | 87 | den, points, polygon, radius, den den, line, algorithm, edge, sphere, xxxx | [doplniť] | comp.graphics (94%) |
| 87 | 20 | code, image processing, processing, hidden, need, source code, hidden line, source, image, package | [doplniť] | comp.graphics (90%) |
| 88 | 234 | god, believe, religion, atheism, faith, existence, exist, belief, atheists, atheist | [doplniť] | alt.atheism (52%) |
| 89 | 87 | jesus, bible, matthew, books, scripture, text, prophecy, church, god, canon | [doplniť] | soc.religion.christian (63%) |
| 90 | 119 | god, jesus, christ, faith, law, sin, lord, bible, shall, heaven | [doplniť] | soc.religion.christian (82%) |
| -1 | 6602 | — | — | comp.sys.mac.hardware (9%) |

### e5-sk-small + UMAP + HDBSCAN (leaf)

| Zhluk | Veľkosť | Top slová | Názov | Dominantná kategória |
|---|---|---|---|---|
| 0 | 35 | greek, greece, turkish, greeks, turks, cyprus, aiu, minority, salonica, jews | [doplniť] | talk.politics.mideast (97%) |
| 1 | 93 | armenian, armenians, turkish, genocide, turkey, istanbul, armenia, russian, turks, ottoman | [doplniť] | talk.politics.mideast (98%) |
| 2 | 18 | azerbaijan, armenia, azeri, armenians, baku, karabakh, armenian, azeris, turan, russian | [doplniť] | talk.politics.mideast (100%) |
| 3 | 19 | health, cancer, hiv, medical, disease, aids, newsletter, medical newsletter, number april, volume number | [doplniť] | sci.med (100%) |
| 4 | 63 | muslims, serbs, bosnian, bosnia, croats, serbian, bosnian muslims, muslim, yugoslavia, war | [doplniť] | talk.politics.mideast (90%) |
| 5 | 21 | kuwait, iraq, sheikh, iran, al, arabia, sabah, saudi, kuwaiti, gulf | [doplniť] | talk.politics.mideast (71%) |
| 6 | 41 | photography, kirlian, kirlian photography, leaf, pictures, krillean, fields, carl, object, aura | [doplniť] | sci.med (90%) |
| 7 | 121 | espn, game, hockey, abc, baseball, games, coverage, devils, fans, tv | [doplniť] | rec.sport.hockey (96%) |
| 8 | 29 | tickets, games, game, ticket, sports, scores, toronto, july, hernandez, wip | [doplniť] | rec.sport.baseball (79%) |
| 9 | 25 | yassin, irgun, deir, deir yassin, killed, arab, arabs, village, dir yassin, dir | [doplniť] | talk.politics.mideast (100%) |
| 10 | 117 | israel, israeli, jews, arab, jewish, arabs, ed, palestinian, gaza, palestinians | [doplniť] | talk.politics.mideast (100%) |
| 11 | 30 | israel, lebanese, lebanon, israeli, attacks, civilians, guerillas, shelling, villages, peace | [doplniť] | talk.politics.mideast (100%) |
| 12 | 41 | jxp, jxp skepticism, skepticism chastity, dsl pitt, dsl, banks jxp, intellect geb, cadre dsl, shameful surrender, chastity intellect | [doplniť] | sci.med (100%) |
| 13 | 20 | jewish, stanky, hank, staub, meyerle, fingers, dave kingman, greenberg, koufax, pitcher | [doplniť] | rec.sport.baseball (100%) |
| 14 | 40 | players, nhl, finland, teams, finnish, team, hockey, sweden, european, canadian | [doplniť] | rec.sport.hockey (100%) |
| 15 | 22 | team, nhl, hockey, minnesota, milwaukee, stars, franchise, north stars, admirals, arena | [doplniť] | rec.sport.hockey (100%) |
| 16 | 75 | msg, food, chinese, foods, eat, glutamate, diet, reaction, taste, corn | [doplniť] | sci.med (96%) |
| 17 | 17 | captain, traded, cyt, captain trivia, captaincy, captains, season, trivia, captain traded, buffalo | [doplniť] | rec.sport.hockey (100%) |
| 18 | 22 | doctor, quack, doctors, quacks, medical, medicine, treatment, patient, treatments, jb | [doplniť] | sci.med (100%) |
| 19 | 54 | pit, det, period, bos, tor, chi, nyr, nyi, buf, que | [doplniť] | rec.sport.hockey (100%) |
| 20 | 29 | dl, pitch, franco, wetteland, injury, day, tonight, arm, lankford, today | [doplniť] | rec.sport.baseball (100%) |
| 21 | 51 | candida, vitamin, retinol, infection, yeast, bacteria, liver, vaginal, infections, blooms | [doplniť] | sci.med (98%) |
| 22 | 45 | gant, game, baseball, hirschbeck, umpire, games, umpires, strike, cox, ball | [doplniť] | rec.sport.baseball (100%) |
| 23 | 37 | sleep, doctor, antihistamines, effect, nasal, antihistamine, astemizole, thyroid, ringing, drug | [doplniť] | sci.med (100%) |
| 24 | 28 | pain, surgery, cancer, doctor, lung, doctors, kidney, ultrasound, procedure, arm | [doplniť] | sci.med (100%) |
| 25 | 20 | murray, gm, sharks, team, quinn, fleury, coach, stanley cup, stanley, playoffs | [doplniť] | rec.sport.hockey (100%) |
| 26 | 36 | ulf, cherry, player, hockey, don cherry, game, players, don, cheap, cheap shot | [doplniť] | rec.sport.hockey (100%) |
| 27 | 41 | battery, batteries, concrete, acid, discharge, lead, lead acid, temperature, reaction, heat | [doplniť] | sci.electronics (88%) |
| 28 | 34 | ticket, court, driving, dwi, judge, cop, drunk, traffic, speeding, sticker | [doplniť] | rec.motorcycles (76%) |
| 29 | 40 | leafs, game, roy, gilmour, toronto, goal, team, wings, detroit, montreal | [doplniť] | rec.sport.hockey (100%) |
| 30 | 23 | bruins, buffalo, sabres, boston, game, games, fuhr, pens, hawks, winning | [doplniť] | rec.sport.hockey (100%) |
| 31 | 42 | key, bits, des, block, chip, bit, encrypted, message, serial number, serial | [doplniť] | sci.crypt (98%) |
| 32 | 66 | year, players, average, career, good, numbers, season, hit, league, player | [doplniť] | rec.sport.baseball (100%) |
| 33 | 16 | morris, jays, viola, clemens, year, innings, era, won, team, pitcher | [doplniť] | rec.sport.baseball (100%) |
| 34 | 36 | dog, dogs, bike, chase, mph, trained, riding, road, dog match, advantages | [doplniť] | rec.motorcycles (97%) |
| 35 | 24 | chips, chip, algorithm, key, escrow, secret, keys, design, nsa, programmed | [doplniť] | sci.crypt (96%) |
| 36 | 20 | wax, plastic, car, paint, scratches, finish, rotor, polish, oil, remove | [doplniť] | rec.autos (55%) |
| 37 | 15 | nsa, encryption, privacy, paranoia, clipper, eff, cryptography, government, strong, runners | [doplniť] | sci.crypt (100%) |
| 38 | 16 | shaft, wheelie, wheelies, shaft drive, drive, possible wheelie, wheelie motorcycle, motorcycle shaft, shaft effect, motorcycle | [doplniť] | rec.motorcycles (100%) |
| 39 | 41 | miles, condition, fm, power, cassette, sale, toyota, excellent, excellent condition, car | [doplniť] | misc.forsale (71%) |
| 40 | 18 | water, cooling, steam, towers, plants, cooling towers, nuclear, plant, fossil, tower | [doplniť] | sci.electronics (83%) |
| 41 | 16 | warrant, phone, police, tap, escrow, wiretap, key, archiving, state police, clipper | [doplniť] | sci.crypt (94%) |
| 42 | 22 | phones, clipper, crypto, cellular, chip, phone, privacy, clipper chip, strong, encryption | [doplniť] | sci.crypt (100%) |
| 43 | 156 | bike, bikes, helmet, motorcycle, dod, ride, honda, fairing, engine, bmw | [doplniť] | rec.motorcycles (99%) |
| 44 | 29 | hotel, voucher, package, vacation, ticket, nights, offer, days nights, round trip, price | [doplniť] | misc.forsale (97%) |
| 45 | 24 | gears, shift, gear, transmission, shifting, auto, automatic, clutch, manual, autos | [doplniť] | rec.autos (100%) |
| 46 | 25 | wave, bikers, harley, waving, riders, harley riders, riding, ride, bike, waves | [doplniť] | rec.motorcycles (100%) |
| 47 | 28 | oil, fluid, indicators, miles, service, fuel, indicator, lights, clutch, master cylinder | [doplniť] | rec.autos (93%) |
| 48 | 21 | lane, traffic, jerk, mirrors, car, bike, pass, stop, lanes, ahead | [doplniť] | rec.motorcycles (86%) |
| 49 | 49 | countersteering, bike, riding, passenger, rider, ride, turn, lean, motorcycle, left | [doplniť] | rec.motorcycles (100%) |
| 50 | 37 | dialing, phone, tone, dial, germany, wall, number, sweden, tone dialing, al | [doplniť] | sci.electronics (81%) |
| 51 | 210 | car, cars, ford, engine, mustang, toyota, sho, like, new, gt | [doplniť] | rec.autos (99%) |
| 52 | 19 | dealer, saturn, price, car, dealership, sales, service, dealers, profit, truck | [doplniť] | rec.autos (95%) |
| 53 | 63 | space, launch, earth, venus, spacecraft, satellite, mars, nasa, lunar, solar | [doplniť] | sci.space (98%) |
| 54 | 17 | stay blew, sank manhattan, queens stay, beauchaine bobbe, beauchaine, queens, bob beauchaine, bobbe vice, vice ico, bobbe | [doplniť] | alt.atheism (100%) |
| 55 | 24 | insurance, private, health, health insurance, care, canada, health care, canadian, doctors, private insurance | [doplniť] | talk.politics.misc (92%) |
| 56 | 21 | ax, ax ax, max, max ax, ax max, pl, ei, di, tm, wm | [doplniť] | comp.os.ms-windows.misc (76%) |
| 57 | 31 | mission, orbit, spacecraft, pluto, solar, probes, drag, mother ship, sail, drag free | [doplniť] | sci.space (100%) |
| 58 | 82 | oort, gamma, oort cloud, cloud, distribution, galaxy, energy, grbs, gamma ray, pluto | [doplniť] | sci.space (85%) |
| 59 | 30 | president, stephanopoulos, mr stephanopoulos, mr, ms myers, myers, ms, think, going, jobs | [doplniť] | talk.politics.misc (93%) |
| 60 | 37 | space, moon, sky, advertising, idea, billboards, billboard, spaceflight, earth, age | [doplniť] | sci.space (100%) |
| 61 | 29 | celp, voice, speech, gsm, compression, dsp, audio, svs, kbps, info | [doplniť] | sci.crypt (86%) |
| 62 | 35 | dc, shuttle, space, sdio, cost, launch, douglas, mcdonnell, mcdonnell douglas, ssto | [doplniť] | sci.space (100%) |
| 63 | 40 | hst, shuttle, boost, mission, orbit, reboost, arrays, servicing, boost hst, oms | [doplniť] | sci.space (100%) |
| 64 | 85 | image, jpeg, edu, graphics, file, dos, ftp, available, dos dos, pub | [doplniť] | comp.graphics (56%) |
| 65 | 22 | key, ripem, des, cryptography, rsa, pgp, crypt, encryption, cipher, public key | [doplniť] | sci.crypt (95%) |
| 66 | 17 | graphics, comp, comp graphics, group, aspects graphics, liefting, aspects, groups, newsgroup, split | [doplniť] | comp.graphics (82%) |
| 67 | 25 | gas, tear gas, tear, cs, maybe, fbi, explosion, toxic, canister, feds | [doplniť] | talk.politics.guns (80%) |
| 68 | 30 | drugs, drug, drug users, drug use, marijuana, cocaine, war drugs, illegal, users, use | [doplniť] | talk.politics.misc (87%) |
| 69 | 27 | fonts, font, truetype, tt, atm, tt fonts, type, windows, truetype fonts, characters | [doplniť] | comp.os.ms-windows.misc (89%) |
| 70 | 87 | printer, print, hp, deskjet, ink, laser, printers, printing, postscript, bj | [doplniť] | comp.os.ms-windows.misc (43%) |
| 71 | 34 | batf, warrant, assault, waco, fbi, atf, serve, weapons, raid, overturn | [doplniť] | talk.politics.guns (62%) |
| 72 | 26 | monitor, computer, power, turn, electricity, computers, consumption, hours, turning, saver | [doplniť] | comp.sys.mac.hardware (81%) |
| 73 | 19 | wolverine, st, appears, art, comics, hulk, sabretooth, liefeld, man, cover | [doplniť] | misc.forsale (100%) |
| 74 | 49 | fbi, bd, started, gas, building, compound, davidians, fires, tanks, burning | [doplniť] | talk.politics.guns (76%) |
| 75 | 38 | koresh, atf, compound, fbi, bd, agents, tim, children, warrant, fbi atf | [doplniť] | talk.politics.guns (61%) |
| 76 | 39 | ye, lord, unto, god, shalt, shall, thou, drink, thou shalt, love | [doplniť] | soc.religion.christian (51%) |
| 77 | 157 | gay, men, sex, homosexual, sexual, kinsey, homosexuals, cramer, clayton, people | [doplniť] | talk.politics.misc (92%) |
| 78 | 45 | death penalty, penalty, death, punishment, cruel, blacks, crime, african, crimes, society | [doplniť] | alt.atheism (51%) |
| 79 | 28 | eprom, phone, calculator, manual, thanks, hc, number, washburn, computer, company | [doplniť] | comp.sys.ibm.pc.hardware (32%) |
| 80 | 30 | government, libertarians, libertarian, party, regulation, libertarianism, society, coercion, parties, government regulation | [doplniť] | talk.politics.misc (87%) |
| 81 | 33 | tax, taxes, clinton, deficit, vat, spending, bush, reagan, congress, term | [doplniť] | talk.politics.misc (94%) |
| 82 | 49 | militia, amendment, arms, right, bear arms, bear, second amendment, regulated, right people, constitution | [doplniť] | talk.politics.guns (76%) |
| 83 | 51 | irq, com, port, interrupt, modem, ports, mouse, lpt, card, com irq | [doplniť] | comp.sys.ibm.pc.hardware (78%) |
| 84 | 23 | revolver, semi, gun, semi auto, auto, kratz, safety, glock, trigger, autos | [doplniť] | talk.politics.guns (100%) |
| 85 | 29 | fan, cpu, heat, heat sink, sink, fans, cpu fan, chip, dx, cpu fans | [doplniť] | comp.sys.ibm.pc.hardware (66%) |
| 86 | 68 | islam, qur, rushdie, islamic, muslims, muslim, muhammad, book, allah, religion | [doplniť] | alt.atheism (79%) |
| 87 | 47 | modem, bis, fax, modems, courier, bps, fax modem, baud, hst, sportster | [doplniť] | misc.forsale (40%) |
| 88 | 29 | gun, knife, homicides, handgun, guns, homicide, deaths, seattle, gun control, self | [doplniť] | talk.politics.guns (100%) |
| 89 | 16 | gun, guns, weapons, crime, violent, criminals, norway, crimes, gun control, criminal | [doplniť] | talk.politics.guns (94%) |
| 90 | 154 | post, don, just, posts, say, jim, joke, read, context, article | [doplniť] | talk.politics.mideast (18%) |
| 91 | 34 | radar, detector, detectors, radar detector, radar detectors, ka, valentine, car, illegal, throttle | [doplniť] | rec.autos (50%) |
| 92 | 44 | dx, mhz, speed, dlc, bus, cyrix, motherboard, cache, clock, chip | [doplniť] | comp.sys.ibm.pc.hardware (84%) |
| 93 | 22 | weick, phone, dana weick, dana, address, cpu, number, mail, send, reply | [doplniť] | misc.forsale (27%) |
| 94 | 61 | bit, xv, image, color, colour, images, colors, display, bit image, screen | [doplniť] | comp.graphics (52%) |
| 95 | 23 | blue, boards, leds, green, solder, led, mask, uv, blue leds, light | [doplniť] | sci.electronics (96%) |
| 96 | 16 | monitor, problem, screen, apple, months, lcd, monitors, apple color, monitor power, power switch | [doplniť] | comp.sys.mac.hardware (50%) |
| 97 | 26 | copy, copy protection, protection, program, software, pirates, disk, schemes, pirating, legitimate | [doplniť] | sci.electronics (100%) |
| 98 | 23 | nanao, trinitron, tube, viewsonic, monitor, sony, monitors, trinitron tube, nec, fg | [doplniť] | comp.sys.ibm.pc.hardware (96%) |
| 99 | 56 | monitor, vga, video, sync, apple, adapter, mac, monitors, cable, lc | [doplniť] | comp.sys.mac.hardware (66%) |
| 100 | 15 | pins, pin, connector, loopback, port, connect, serial, uart, loopback connector, serial port | [doplniť] | comp.sys.ibm.pc.hardware (67%) |
| 101 | 20 | article, apr, edu, quoting, article apr, com, ca, sktb, sage cc, com jorge | [doplniť] | sci.crypt (25%) |
| 102 | 20 | duo, apple, dock, powerbook, ram, problem, refreshing, machine, memory, wake | [doplniť] | comp.sys.mac.hardware (100%) |
| 103 | 232 | feustel, crack koan, koan, koan don, jimmy crack, sorry, myi, loser, narrative, myi feustel | [doplniť] | rec.sport.baseball (10%) |
| 104 | 22 | post, deleted, pleasure, thanks, seek, young earth, brought like, sigh believe, interested theories, big mad | [doplniť] | alt.atheism (14%) |
| 105 | 34 | cd, drive, toshiba, drives, cd rom, rom, nec, scsi, rom drive, mb | [doplniť] | comp.sys.mac.hardware (50%) |
| 106 | 21 | ms, microsoft, product, innovative, users, marketing, unix, survey, msdos, computer users | [doplniť] | comp.os.ms-windows.misc (95%) |
| 107 | 44 | os, windows, apps, nt, dos, run, unix, windows apps, run windows, dos windows | [doplniť] | comp.os.ms-windows.misc (91%) |
| 108 | 39 | simms, simm, vram, ns, mb, memory, meg, bit, bit wide, vram simms | [doplniť] | comp.sys.mac.hardware (87%) |
| 109 | 22 | pds, nubus, slot, lc, card, lciii, pds slot, cards, asante, iisi | [doplniť] | comp.sys.mac.hardware (100%) |
| 110 | 27 | fpu, centris, apple, lc, coprocessor, mhz, option, iivx, math coprocessor, chip | [doplniť] | comp.sys.mac.hardware (96%) |
| 111 | 26 | dos, stacker, path, disk, doublespace, doubledisk, microsoft, dblspace, drive, windows | [doplniť] | comp.os.ms-windows.misc (65%) |
| 112 | 81 | windows, allocation, memory, dos, allocation unit, cross linked, linked allocation, emm, swap file, swap | [doplniť] | comp.os.ms-windows.misc (81%) |
| 113 | 23 | bus, isa, dma, isa bus, ide, eisa, mhz, sec, transfer, controller | [doplniť] | comp.sys.ibm.pc.hardware (91%) |
| 114 | 19 | tempest, equipment, emissions, electromagnetic, low radiation, pick, laptops, monitor, phosphor, radiation | [doplniť] | sci.crypt (84%) |
| 115 | 235 | voltage, output, circuit, power, input, current, use, signal, chip, supply | [doplniť] | sci.electronics (94%) |
| 116 | 30 | mail, address, mail address, thanks, com, addresses, loma linda, loma, ca, address mail | [doplniť] | sci.med (20%) |
| 117 | 23 | mailing list, mailing, list, thanks, mail, address, list thanks, mail list, thanks advance, dick detweiler | [doplniť] | rec.sport.baseball (65%) |
| 118 | 51 | zip, cica, workspace, windows, pc win, pub pc, cica indiana, ftp cica, indiana edu, indiana | [doplniť] | comp.os.ms-windows.misc (86%) |
| 119 | 26 | ftp, know ftp, ftp sites, ftp site, thanks, site, renderman, sites, does know, advance | [doplniť] | comp.graphics (46%) |
| 120 | 15 | drivers, diamond, card, driver, gateway, windows, latest drivers, latest, mouse cursor, drivers windows | [doplniť] | comp.os.ms-windows.misc (60%) |
| 121 | 55 | card, vlb, ati, cards, stealth, video, winbench, diamond, drivers, orchid | [doplniť] | comp.sys.ibm.pc.hardware (49%) |
| 122 | 16 | shirts, shipping, folders, stamps, sell shirts, sell, willing sell, pay shipping, geneva, buffalo | [doplniť] | misc.forsale (69%) |
| 123 | 17 | disk, drive, internal, scsi, hard disk, hard, external, mac, cable, quantum | [doplniť] | comp.sys.mac.hardware (88%) |
| 124 | 139 | scsi, drive, ide, controller, drives, mb, slave, master, jumper, disk | [doplniť] | comp.sys.ibm.pc.hardware (83%) |
| 125 | 25 | science, methodology, scientific, rational, theory, hypotheses, empirical, pasteur, results, thinking | [doplniť] | sci.med (88%) |
| 126 | 78 | moral, objective, morality, immoral, subjective, morals, values, animals, thing, think | [doplniť] | alt.atheism (69%) |
| 127 | 22 | lens, camera, nikon, mm, zoom, bag, pouch, flash, plus, af | [doplniť] | misc.forsale (100%) |
| 128 | 83 | condition, asking, shipping, offer, sale, stereo, speakers, best offer, amp, excellent | [doplniť] | misc.forsale (99%) |
| 129 | 42 | mary, god, sin, bernadette, maria, christ, priest, conception, blessed, church | [doplniť] | soc.religion.christian (90%) |
| 130 | 49 | games, sega, genesis, cd, game, sale, games sale, trade, snes, offer | [doplniť] | misc.forsale (98%) |
| 131 | 43 | picture sleeve, sleeve, picture, cds, cd, dk, promo, sale, clv, contains | [doplniť] | misc.forsale (100%) |
| 132 | 24 | motif, xview, ftp, free, openwindows, open look, contact, olit, notes, interviews | [doplniť] | comp.windows.x (100%) |
| 133 | 54 | marriage, god, homosexuality, homosexual, married, paul, sex, church, sin, christians | [doplniť] | soc.religion.christian (96%) |
| 134 | 54 | meg, drive, motherboard, ram, monitor, mb, floppy, sale, card, serial | [doplniť] | misc.forsale (83%) |
| 135 | 35 | sale, list sale, price, manuals, windows, disks, original, working, norton, software | [doplniť] | misc.forsale (94%) |
| 136 | 96 | tiff, format, gif, files, convert, formats, file, pcx, bmp, program | [doplniť] | comp.graphics (83%) |
| 137 | 87 | points, den, radius, polygon, algorithm, den den, edge, line, sphere, xxxx | [doplniť] | comp.graphics (94%) |
| 138 | 20 | code, hidden, image processing, processing, need, source code, hidden line, source, pascal, ansi | [doplniť] | comp.graphics (90%) |
| 139 | 144 | lib, usr, xterm, ndet, error, ndet loop, libxmu, xmu, lib xmu, loop | [doplniť] | comp.windows.x (99%) |
| 140 | 25 | dpy, lut, colormap, color, green, xclrp, window, blue, red, lut index | [doplniť] | comp.windows.x (100%) |
| 141 | 21 | window, window manager, manager, xsizehints, position, popup, xv, frame, olwm, wccreate | [doplniť] | comp.windows.x (100%) |
| 142 | 31 | widget, window, win, event, win win, null, model init, args, main win, application | [doplniť] | comp.windows.x (94%) |
| 143 | 87 | jesus, bible, matthew, books, scripture, text, prophecy, church, god, texts | [doplniť] | soc.religion.christian (63%) |
| 144 | 16 | atheism, atheists, question, alt, atheist, religious, alt atheism, beliefs, context question, answer | [doplniť] | alt.atheism (69%) |
| 145 | 102 | god, existence, exist, faith, believe, belief, religion, atheism, christianity, exists | [doplniť] | alt.atheism (48%) |
| 146 | 22 | god, jesus, sin, salvation, faith, father, does, heaven, spirit, heaven hell | [doplniť] | soc.religion.christian (77%) |
| 147 | 27 | jesus, aaron, law, baptism, god, faith, sin, paul, christ, grace | [doplniť] | soc.religion.christian (89%) |
| -1 | 11547 | — | — | sci.crypt (6%) |

## Citlivosť UMAP + HDBSCAN (Sekcia 4)

|   n_neighbors | selection   |   min_cluster_size |   n_clusters |   noise_share |   v_measure |   ari |   v_measure_no_noise |   ari_no_noise |
|--------------:|:------------|-------------------:|-------------:|--------------:|------------:|------:|---------------------:|---------------:|
|             5 | eom         |                 15 |          155 |         0.358 |       0.454 | 0.115 |                0.599 |          0.488 |
|             5 | eom         |                 40 |           37 |         0.229 |       0.506 | 0.250 |                0.617 |          0.484 |
|             5 | eom         |                100 |           13 |         0.089 |       0.520 | 0.247 |                0.567 |          0.264 |
|             5 | leaf        |                 15 |          213 |         0.536 |       0.348 | 0.007 |                0.556 |          0.149 |
|             5 | leaf        |                 40 |           70 |         0.563 |       0.359 | 0.024 |                0.622 |          0.458 |
|             5 | leaf        |                100 |           27 |         0.454 |       0.434 | 0.081 |                0.665 |          0.575 |
|            15 | eom         |                 15 |           91 |         0.363 |       0.504 | 0.154 |                0.675 |          0.553 |
|            15 | eom         |                 40 |           32 |         0.291 |       0.541 | 0.226 |                0.702 |          0.585 |
|            15 | eom         |                100 |           13 |         0.129 |       0.533 | 0.258 |                0.613 |          0.297 |
|            15 | leaf        |                 15 |          148 |         0.635 |       0.331 | 0.006 |                0.624 |          0.243 |
|            15 | leaf        |                 40 |           51 |         0.526 |       0.416 | 0.044 |                0.692 |          0.560 |
|            15 | leaf        |                100 |           24 |         0.405 |       0.505 | 0.132 |                0.732 |          0.630 |
|            50 | eom         |                 15 |           63 |         0.354 |       0.518 | 0.156 |                0.712 |          0.584 |
|            50 | eom         |                 40 |           19 |         0.189 |       0.522 | 0.236 |                0.631 |          0.308 |
|            50 | eom         |                100 |           14 |         0.195 |       0.528 | 0.240 |                0.650 |          0.322 |
|            50 | leaf        |                 15 |          105 |         0.683 |       0.310 | 0.008 |                0.650 |          0.357 |
|            50 | leaf        |                 40 |           43 |         0.563 |       0.397 | 0.041 |                0.693 |          0.564 |
|            50 | leaf        |                100 |           23 |         0.442 |       0.496 | 0.114 |                0.754 |          0.653 |

## Prefix embeddingového modelu (Sekcia 4)

| model             | prefix    |   v_measure_mean |   v_measure_std |
|:------------------|:----------|-----------------:|----------------:|
| e5-sk-small       | ''        |           0.5320 |          0.0039 |
| e5-sk-small-query | 'query: ' |           0.4970 |          0.0080 |
