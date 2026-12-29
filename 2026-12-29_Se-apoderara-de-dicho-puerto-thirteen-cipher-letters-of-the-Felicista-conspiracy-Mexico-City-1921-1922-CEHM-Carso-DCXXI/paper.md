---
title: "\"Se apoderará de dicho puerto\": thirteen cipher letters of the Felicista conspiracy, Mexico City, November 1921 – July 1922 (CEHM-Carso, Fondo DCXXI, Archivo de Félix Díaz)"
author: 'Mark Vladimir Prizmic`\\`{=latex}`\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029'
header-includes:
  - \usepackage{xurl}
  - \usepackage{longtable}
date: "Working paper, version 1, 29 December 2026"
geometry: margin=2cm
fontsize: 10pt
mainfont: DejaVu Serif
---

## Summary

The papers of General Félix Díaz in the Centro de Estudios de Historia de México Carso (CEHM-Carso, Fondo DCXXI) hold the reports that his agents in Mexico City sent to him in exile in New Orleans. The letters are typed in clear Spanish, with names, places, numbers and the telling words enciphered. This paper gives the full texts of the cipher passages of thirteen of them: eleven letters of Pablo Ariza ("José Mina", president of the Felicista Junta in Mexico City) of 2 November 1921 to 15 May 1922, one letter of "E." of 14 July [1922] in the "Clave E" table, and one letter of Javier Lozano of 2 January 1922. None carries a decipherment of its time on any page seen (two have pencil run numbers in the margin, see Limits). Together they hold 417 cipher runs (965 words). 416 are read, 43 of them with a typist's slip corrected and marked; one is unread.

**These are not first decipherments.** All three keys come from the CypherSolver project and its contributors (agp1p7, Brice Dudout, Daniel Bourdeau): the Ariza key is `targets/mina1922`, the "E." key is `targets/servin1923`, and the Lozano table is in its research lane `mexico5`. CypherSolver lists these letters as read with those keys, or as not yet read, but prints no text for them [1, 2]. What is new is the first full published text of each, and some values that complete the Ariza key (below).

## The letters and their keys

| Shelfmark | Date | From, to | Runs | Read | Slips | Unread |
|--------------------|-------------|--------------------------------|----:|----:|----:|----:|
| DCXXI.3.256.2 | 2 Nov 1921 | Ariza ("José Mina") → "Mr. J. Jackson" | 16 | 15 | 1 | 0 |
| DCXXI.3.263.1 | 8 Nov 1921 | Mina → "Mr. J. Jackson" | 25 | 24 | 1 | 0 |
| DCXXI.3.278.1 | 30 Nov 1921 | Mina → "Mr. R. W. Greer" | 30 | 25 | 5 | 0 |
| DCXXI.3.298.1 | 27 Dec 1921 | Mina → Greer | 7 | 7 | 0 | 0 |
| DCXXI.3.307.2 | 2 Jan 1922 | Javier Lozano → "P. H. Suárez" | 10 | 8 | 1 | 1 |
| DCXXI.4.360.2 | 5 Feb 1922 | Mina → Greer | 33 | 31 | 2 | 0 |
| DCXXI.4.376.2 | 27 Feb 1922 | Mina → Greer | 41 | 39 | 2 | 0 |
| DCXXI.4.420.2 | 21 Mar 1922 | Mina → Greer | 18 | 16 | 2 | 0 |
| DCXXI.5.431.2 | 31 Mar 1922 | Mina → Greer | 52 | 48 | 4 | 0 |
| DCXXI.5.439.2 | 5 Apr 1922 | Mina → Greer | 20 | 18 | 2 | 0 |
| DCXXI.5.470.2 | 5 May 1922 | Mina → Greer | 61 | 48 | 13 | 0 |
| DCXXI.5.481.1 | 15 May 1922 | Mina → Greer | 73 | 65 | 8 | 0 |
| DCXXI.1.117.2 | 14 Jul [1922] | "E." → "W." | 31 | 29 | 2 | 0 |
| **Total** | | | **417** | **373** | **43** | **1** |

The Ariza letters are addressed to "Mr. J. Jackson" (November 1921) and then to "Mr. R. W. Greer" (from 30 November), New Orleans. CypherSolver identifies Greer as Félix Díaz [1]; the content of the Jackson letters shows the same addressee. Lozano writes to "P. H. Suárez", "E." to "W." (Guillermo Rosas), both of Díaz's circle [2].

## The Ariza key, completed

The key is a circle of 37 places: a b c d e, then f to n, ñ, o to z, then the ten digits. Ariza writes each place in one of several ways:

- *a–e*: 33–37, or the capitals E D C B A (E = a … A = e);
- *f–n*: one digit running down (9 = f … 1 = n), or two digits running up (01 = f … 09 = n);
- *ñ, o–z*: 10–22 (10 = ñ, 11 = o … 22 = z);
- *the digits 0–9*: 23–32 (23 = 0 … 32 = 9), so that 28-23-23 is 500 and 25-28 … 26-24 is "25 al 31";
- *o–z also as capitals counted back from Z*: Z = o, … W = r, V = s, U = t, T = u, S = v, … P = y.

The values 33–37, 1–9, 04–09, 11–22, A–E, V, W and Z are in CypherSolver's key files [1]. **Added here, each seen in these letters:** 01, 02, 03 (f, g, h), 10 (ñ), 23–28, 31 and 32 (digits), P (y), S (v), T (u), U (t), X (q), and once K (4, in "40 toneladas"). T and U are common (62 uses); without them a word such as *nuestra* (1-T-A-15-U-W-33) does not read. The capitals that would stand for the digits (Ñ … F) are inferred from K only. `key_mina.tsv` marks each value by source.

The "E." letter uses the "Clave E" table of `servin1923` with its value 84 = *enviado* [2]. The Lozano letter uses the Amaya–Lozano homophone table of lane mexico5 [3]; thirteen values that table leaves open are filled here from the context (64 and 74 *su*, 36 and $6 *de*, 66 *mente*, 44 *para*, 71 *y*, 85 and 95 *q*, 38 *p*, 56 *por*, 48 *con*, 98 *se*). They are the weakest part of this paper.

## Method and counts

The groups were copied from the archive's public images and decoded with the keys unchanged. Each run is counted as *read* when the key gives the word as it stands, *emended* when one sign is a typist's slip (an overtyped figure, one figure for its neighbour, a dropped hyphen) and the word is certain from the rest, and *unread* when a sign has no value. Corrections are shown {as typed/as read}; letters supplied are in [ ]. `check.py` decodes the transcription again, checks every run against `readings.tsv` and recounts the table above. It also scores the Ariza runs with Spanish four-letter counts against 1,000 shuffled keys: the key scores −4.71 per letter, the best shuffled key −7.09; none comes near it.

## What the letters say

Below, each letter is summarised, then every cipher run is given with the clear words just before it. Readings are lower case, without accents, as the cipher writes them.

### DCXXI.3.256.2: 2 November 1921. Ariza to "Mr. J. Jackson".

Miguel Gómez has died that morning in the street (clear). The writer is now secretary of the Junta and holds its archive. He names the members who have stayed together for six years: Arturo Enríquez de Rivera, Antonio Cordero, Guillermo Casas, Ramón Mana and Pomposo Álvarez; its advisers, Colonel Antonio Tovar and General Miguel Morales, and the lawyers Demetrio Sodi and Manuel Marrón Aguirre. General Servín, vice-president of the Junta, has done nothing for a year, made a motion before the government and holds a government post, so he will not be asked to lead. The doctor is Jesús D. Ibarra. Mail is to go to "Lisboa", and the writer will sign "José Mina". He signs, in cipher, "Pablo Ariza".

| p. | clear words before | reading |
|----|------------------------------|------------------------------|
| p1 | Estoy, como | secretario de la junta |
| p1 | en posesión del | {e/a}rchivo &c. |
| p1 | en estos momentos de | organizacion |
| p1 | son | arturo enriquez de rivera antonio cordero guillermo casas ramon mana |
| p1 | y | pomposo alvarez |
| p1 | consejeros al | coronel antonio tovar |
| p1 | y al | general miguel morales |
| p1 | los licenciados | demetrio sodi y manuel marron aguirre |
| p1 | Aunque el | general servin |
| p1 | es el | vicepresidente de la junta |
| p1 | ante | el gobierno |
| p1 | un empleo | del gobierno |
| p1 | el galeno es | jesus d ibarra |
| p1 | á | lisboa |
| p1 | el nombre de | jose mina |
| p2 | firma | pablo ariza |

### DCXXI.3.263.1: 8 November 1921. Mina to "Mr. J. Jackson".

Gómez's last word on the man who misuses Díaz's letters: it is Escobar, who calls himself Díaz's representative. Escobar's nephew Adolfo Acosta, back ill with malaria from Díaz's camp, and a general Castillo of Chiapas, whom Escobar kept away from the Junta; Castillo's chief of staff told a Junta member. Gabriel Carballo has risen at Tlacotalpan. New men in the State of Mexico (Fernando Martínez, 500 men, well connected among landowners); Ferrer Vega cannot work in Tabasco because Díaz named Torruco, though Villar's men are with Ferrer Vega; Luis Fernández Campos, a founder; rumours that García Cuéllar, the Partido Católico and others are joining Díaz.

| p. | clear words before | reading |
|----|------------------------------|------------------------------|
| p1 | amigo el | coronel antonio tovar |
| p1 | nuestro amigo | escobar |
| p1 | enfermo de paludismo | adolfo acosta |
| p1 | entorpece las labores de | la junta |
| p1 | un general | castillo |
| p1 | buscando | a la junta |
| p1 | el citado | castillo |
| p1 | un miembro | de la junta |
| p1 | que resultó ser | jefe de estado m{0/a}yor de castillo |
| p1 | ninguno de los | miembros de la junta |
| p1 | que | gabriel carballo |
| p2 | adquirimos nuevos | elementos en el estado de mexico |
| p2 | un conocido mío | fernando martinez |
| p2 | cuenta con | 500 hombres |
| p2 | relaciones entre | los hacendados |
| p2 | conversación con | ferrer vega |
| p2 | está de acuerdo | con pineda |
| p2 | había designado | a torruco |
| p2 | sin lastimar | a torruco |
| p2 | los elementos conscientes | de villar |
| p2 | están | con ferrer vega |
| p2 | subordinarlos | a torruco |
| p2 | los nombres de los | miembros de la junta |
| p2 | nuestro buen amigo | luis fernandez campos |
| p2 | vienen unidos Vd. | partido catolico |

### DCXXI.3.278.1: 30 November 1921. Mina to "Mr. R. W. Greer".

The Junta met on the 26th and made the writer its president. Manuel Sales Díaz of Campeche puts at Díaz's disposal, in the port of Campeche, the schooner "Cuatro Hermanos" (100 tons register) and the motor canoes "Amada Díaz" (40 tons) and "Delia" (32 tons); the password is "lo envía Manuel del Valle", and the contact Eduardo Rovira, head of the customs guards. "Berber" has brought in Crisóforo Ocampo of Guerrero, a brigadier, whom the Junta named chief of operations provisionally. Not Carballo but one of his captains rose at Tlacotalpan. The air flotilla is with them; a password is needed so that the airmen can recognise the ground forces. Thirty well-armed men have risen in Guanajuato; risings in opposite zones are proposed to divide the enemy.

| p. | clear words before | reading |
|----|------------------------------|------------------------------|
| p1 | el cargo | de preside[nte] |
| p1 | El señor | manue{q/l} sales d{l/i}az |
| p1 | vecino de | campeche |
| p1 | es dueño del | pailebot cuatro hermanos de cien toneladas de registro |
| p1 | y de la | canoa motora "amada diaz" de 40 toneladas |
| p1 | y de | la canoa "delia" de 32 toneladas |
| p1 | y que tanto | embarcaciones |
| p1 | las pone a disposición de Vd. en | el puerto de campeche |
| p1 | que lo envía | manuel del valle |
| p1 | se dirija | eduardo rovira cabo de celadores de la aduana |
| p1 | nos presentó a | crisoforo ocampo |
| p1 | del Estado | de guerrero |
| p1 | contesté que | la junta |
| p1 | convenimos en que | la junta |
| p2 | No fue | gabriel carballo |
| p2 | — | nuestros elementos |
| p2 | deseosos de | entrar en accion |
| p2 | fueran | conocidos sus propositos |
| p2 | No olvide que la | flotilla de aviacion |
| p2 | está | con nosotros |
| p2 | en alguna | contraseña |
| p2 | desde | la altura |
| p2 | reconocer a las | fuerzas de tierra |
| p2 | debe ser | la contraseña |
| p2 | comunicarla | a todos los jefes |
| p2 | observar con | el partido catolico |
| p2 | Vd. lance | un ma{t/n}i esto a la nacion |
| p2 | los elementos | 30 hombres bien armados |
| p2 | se hagan varios | movimientos en zonas opuestas |
| p2-3 | con objeto de | distraer las fuerzas enemigas |

### DCXXI.3.298.1: 27 December 1921. Mina to Greer.

A representative of General Larraga, who controls the Huasteca potosina; General Caraveo; Escobar is beside Díaz; Guillermo Pous, José Gream Pons (reading of the name uncertain) and the lawyer Ferrer MacGregor asked for money for a journey.

| p. | clear words before | reading |
|----|------------------------------|------------------------------|
| p1 | el representante del | general larraga |
| p1-2 | controla la | huasteca potosina |
| p2 | ha hablado con el | general caraveo |
| p2 | nuestro amigo | escobar |
| p2 | dos personas | don guillermo pous |
| p2 | y Don | jose gream pons |
| p2 | el Lic. | ferrer macgregor |

### DCXXI.3.307.2: 2 January 1922. Javier Lozano to "P. H. Suárez".

General Barrios and General Rivadeneyra await orders; Edmundo Castaños has gone to Nautla and counts on Cuéllar Penilla; the father of Sabino Moreno has a hacienda towards La Malinche with men, and Chucho Benítez will join with his.

| p. | clear words before | reading |
|----|------------------------------|------------------------------|
| p1 | visitado por | el gral barrios |
| p1 | asegurándome | barrios |
| p1-2 | los tres están ansiosos | de recibir sus ordenes |
| p2 | en compañía del | gral rivadeneyra |
| p2 | dispuesto para recibir | y obedecer inmediatamente sus ordenes |
| p2 | Vino a verme | edmundo castaños |
| p2 | lo siguiente: que | salia para nautla en donde esperaba ordenes de [?] que cuenta con cuellar penilla *(unread)* |
| p2 | que | estos tienen gente y que a ordenarles pago le suplican sea por mi conducto |
| p2 | un señor llamado | sabino moreno |
| p2 | su padre tiene | por el rumbo o la malinche una hacienda que alli tienen gente con la que se pue{o/de} contar y que ademas chucho benites con su gente estara en el asunto |

### DCXXI.4.360.2: 5 February 1922. Mina to Greer.

Ferrer Vega has gone to Tabasco, short of arms and ammunition. A man with men and arms goes to Guerrero to act with the chiefs of Michoacán. Edmundo Castaños reports on Jalacingo and Misantla. The doctor of Guanajuato asks whether Díaz has named a governor. A donor, Ramón González Loza. Three landowners of the State of Mexico have their defensas sociales but need ammunition; Guanajuato and Zacatecas lack arms. Isauro López, a General Fernández and Pozos on the Puebla movement: 5,000 men in the Sierra, but no artillery or machine guns, and the city is defended by artillery. The police searched the house of a daughter of Don Miguel. Lic. José Raspe was reading Murguía's manifesto, sent to him to be printed, when Luis Cabrera came in.

| p. | clear words before | reading |
|----|------------------------------|------------------------------|
| p1 | Nuestro buen amigo | ferrer vega |
| p1 | salió para | tabasco |
| p1 | escaso de | armas y parque |
| p1 | mandaremos á | guerrero |
| p1 | que tiene gente | y armas |
| p1 | en combinación con | jefes |
| p1 | de | michoacan |
| p1 | Estuvo con nosotros | {a/e}dmundo castaños |
| p1 | la región de | jalacingo |
| p1 | por | jalacingo |
| p1 | y | misantla |
| p1 | El galeno de | guanajuato |
| p1 | había designado ya | gobernador |
| p2 | Se llama | ramon gonzalez loza |
| p2 | En el Estado | de mexico |
| p2 | tres | hacendados |
| p2 | que tienen las | defensas sociales |
| p2 | necesitarán | parque |
| p2 | También en | guanajuato |
| p2 | En | zacatecas |
| p2 | allí faltan | armas y parque |
| p2 | entrevista con | isauro lopez |
| p2 | un | gral fernandez |
| p2 | y | pozos |
| p2 | detalles completos sobre el | movimiento de puebla |
| p2 | contingente | de la sierra |
| p2 | asciende á | cinco mil hombres |
| p2 | les falta algo de | artilleria y ametrall{e/a}doras |
| p2 | la población | esta artillada |
| p2 | detiene | el movimiento |
| p2 | Hoy | catearon la casa de una hija |
| p2 | n/querido amigo | don miguel |
| p2 | El Lic. | jose raspe |

### DCXXI.4.376.2: 27 February 1922. Mina to Greer.

Díaz's order to "enter into activity" has been passed on (to Ferrer Vega and to Isauro López, back in Puebla). The man of the Puebla work is Félix Pérez. A group goes to Guerrero under General Jiménez. Murguía y Montes invited the doctor of Guanajuato to a conference. Argumedo, through Colonel López, a subordinate of Berber, had the movements in Guanajuato stopped; the writer will ask the chief in Guanajuato to hold back. Lic. Verea, Lic. Pimentel; 900 men ready in Oaxaca. Donors and money (Aristeo Pérez, owner of bakeries; Argumedo is said to have received 1,500 pesos for his journey to Díaz); the father of Enríquez de Rivera has died; Gaudencio de la Llave has 400 men; Lic. Mena; "my sister Virginia".

| p. | clear words before | reading |
|----|------------------------------|------------------------------|
| p1 | para entrar | en actividad |
| p1 | estaremos en | actividad |
| p1 | nuestro buen amigo | ferrer vega |
| p1 | indicación de entrar | en actividad |
| p1 | — | ysauro lopez |
| p1 | regresó | a puebla |
| p1 | por conducto de | guillermo pous |
| p1 | los trabajos | de puebla |
| p1 | Es | felix perez |
| p1 | un grupo | a guerrero |
| p1 | encabezado por | {uo/el} gral jimenez |
| p1 | El amigo | {l/m}anuel mallen |
| p1 | viaje de los | de guerrero |
| p1 | invitado por | murguia y montes |
| p1 | para entrar | en actividad |
| p1 | quienes son los | jefes de operaciones |
| p1 | Vd. | argumedo |
| p1 | para hacerse | de fondos |
| p2 | Ayer | argumedo |
| p2 | habló con él | coronel lopez |
| p2 | suspendieran los | movimientos en guanajuato |
| p2 | convencieron á | argumedo |
| p2 | los trabajos | de guanajuato |
| p2 | al Jefe | en guanajuato |
| p2 | tranquilidad en toda | la linea ferrea |
| p2 | nuestro amigo | argumedo |
| p2 | hablé con el | lic verea |
| p2 | hablé largamente con el | lic pimentel |
| p2 | algunos elementos | de oaxaca |
| p2 | tener listos | 900 hombres en oaxaca |
| p3 | el señor | aristeo perez |
| p3 | dueño de | panaderias |
| p3 | que | la junta |
| p3 | que | argumedo |
| p3 | en contacto con | la junta |
| p3 | ya el señor | ramon gonzalez loza |
| p3 | nuestro buen amigo y compañero | enriquez de rivera |
| p3 | Nuestro querido amigo el | coronel tovar |
| p3 | — | gaudencio de la llave |
| p3 | nuestro compañero el | lic mena |
| p3 | Mi | hermana virginia |

### DCXXI.4.420.2: 21 March 1922. Mina to Greer.

Through General Félix López: Colonel Severino Leal, second in command of the Tampico garrison, will between the 25th and 31st take his chief prisoner and seize the port in Díaz's name. The Pánuco movement (Daniel Martínez Herrera, José Acuña Pardo, Francisco Díaz Hernández, Alex Chao) will second it. "Don Pancho" will see to the railways. A proclamation has been sent to Pánuco, based on the Plan de Tierra Colorada.

| p. | clear words before | reading |
|----|------------------------------|------------------------------|
| p1 | amigo el | gral felix lopez |
| p1 | que el | coronel severino leal |
| p1 | segundo | en jefe |
| p1 | de la | guarnicion de tampico |
| p1 | del | 25 al 31 |
| p1 | haciendo | prisionero al jefe |
| p1 | se apoderará de | dicho puerto |
| p1 | Secundarán | el movimiento panuncio |
| p1 | , | daniel martinezherrera |
| p1 | , | jose acu{0/ñ}a pardo |
| p1 | , | francisco diaz hernandez |
| p1 | y | alex chao |
| p1 | de acuerdo á | don pancho |
| p1 | prestar | los ferrocarriles |
| p1 | una | proclama |
| p1 | Se le envió | a panuncio |
| p1 | basada en el | plan de tierr{e/a} colorada |
| p1 | y algunos | movimientos |

### DCXXI.5.431.2: 31 March 1922. Mina to Greer.

The Tampico movement has been put off to 5 April. Don Pancho González goes north to cut the railway to Ciudad Victoria and the line Tampico–San Luis. Ismael Hernández has the means in Monterrey for the northern movement. South Puebla needs money (Fidencio and Isauro López); Hidalgo and Tlaxcala with Generals Agustín Ramírez and Roberto Martínez y Martínez; Dr de la Fuente in the State of Mexico. In Tabasco the groups of Ferrer Vega, Pineda and Cástulo Pérez; Mario Ferrer, out of a sanatorium, leaves for Oaxaca; David de la Fuente goes to Chihuahua to treat with Almazán; money from Lic. Enrique Orozco and Aristeo Pérez. Don Pancho brings word that Díaz has an agreement with the American government: if his forces take two ports, belligerency will be recognised; and another with bankers.

| p. | clear words before | reading |
|----|------------------------------|------------------------------|
| p1 | la noticia del | movimiento |
| p1 | debía haber | estallado |
| p1 | este mes | en tampico |
| p1 | para el | dia cinco |
| p1 | hablé con | don pancho gonzalez |
| p1 | saliera para | el norte |
| p1 | la interrupción | del trafico ffcc |
| p1 | de la vía de | c victoria |
| p1 | mandaran | fuerzas a batir |
| p1 | la otra | via de tampico a san luis |
| p1 | con | i{v/s}mael hernandez |
| p1 | obtuvo en | monterrey |
| p1 | aseguran el | movimiento del norte |
| p1 | secundado | a tampico |
| p1 | la parte | sur de puebla |
| p1 | conmigo | fidencio lopez |
| p1 | Llamé á | isauro l[o]pez |
| p1 | con | fidencio |
| p1 | el movimiento de | hidalgo y tlaxcala |
| p1 | con los | grales agustin ramirez y roberto martinez y martinez |
| p1 | En el | estado de mexico |
| p1 | con el | doctor de la fuente |
| p1 | El galeno de | guanajuato |
| p2 | En | tabasco |
| p2 | grupos de | ferrer vega |
| p2 | á | pineda |
| p2 | así como á | castulo perez |
| p2 | elementos de | veracruz |
| p2 | el segundo de | pineda |
| p2 | y | castulo perez |
| p2 | hablado con | carlos arellano |
| p2 | acaba de salir | de un sanatorio mario ferrer |
| p2 | salió hoy para | oaxaca |
| p2 | el | lic pineda |
| p2 | — | caraveo y gabay |
| p2 | hablado con | david de la fuente |
| p2 | saldría á | chihuahua |
| p2 | tratará con | almazan |
| p2 | El | lic enrique or{r}ozco |
| p2 | conducto del | dr castillo |
| p2 | y | aristeo perez |
| p2 | dimos á | don pancho |
| p2 | — | argumedo |
| p2 | su ayudante | montaño |
| p2 | y | don pancho |
| p2 | acuerdo con el | gobierno americano |
| p2 | tomaran | dos p{8/l}azas |
| p2 | reconocida | gabeligerancia |
| p2 | algunos | banqueros |
| p2 | ir á | guatemala |
| p3 | En | tabasco |
| p3 | el segundo | de pineda |

### DCXXI.5.439.2: 5 April 1922. Mina to Greer.

General Servín has spoken with Generals Arnoldo Caso López, Demaure, Jiménez Castro and Antonio Golea, ready to go to Michoacán, the State of Mexico, Puebla and Morelos; may they be named chiefs of operations? The men of Raúl Ruiz have left; Isauro López has influenza; Lubín González, through Lic. Ávila, gave 1,000 pesos; help for Lic. Pimentel and Lic. Mena, so that the paper "Nuevo Día" can reappear; Juan Barrios.

| p. | clear words before | reading |
|----|------------------------------|------------------------------|
| p1 | el movimiento de | tampico |
| p1 | El | gral servin |
| p1 | con los | grales ar{on/no}ldo caso lopez |
| p1 | , | de maure |
| p1 | , | jimenez castro |
| p1 | y | antonio golea |
| p1 | ir á | operar |
| p1 | se trata de | divisionarios |
| p1 | nombrárseles | jefes de operaciones |
| p1 | la gente de | raul ruiz |
| p1 | el segundo | de castulo perez |
| p1 | El | lic pimentel |
| p1 | — | isauro lopez |
| p1 | los elementos | de puebla |
| p1 | El señor | lubin gonzalez |
| p1 | amigo el | lic avila |
| p1 | ayudado al | lic pimentel |
| p1 | dar al | lic mena |
| p1 | reaparezca | nuevo dia peri[o]dico |
| p1 | una cantidad á | juan barrios |

### DCXXI.5.470.2: 5 May 1922. Mina to Greer.

Díaz has named Cintora for Michoacán. The Tampico movement went off only in part (Gorozave and Rabatte, subordinates of Martínez Herrera): the chief of the port went out after Larraga, and Guadalupe Sánchez's forces arrived. Severino Leal still waits. Chao and Martínez Herrera were detained in the capital. The oil companies have promised help; the press reports on the El Águila camps were false; the Pánuco forces seized five vessels. Donors approached (Pous, Dr Castillo, Lic. Ávila, Salvador Bárcena, Espino Barros, Enríquez de Rivera, Antonio Cordero, Vicente Vértiz, Luis García Pimentel, Felipe Barrios, Fernando Teresa). Berber is to take a town in Michoacán and force a loan. General Ricardo Morales took Teocelo; General Echagaray near Jalapa; Isauro López's men attacked the train near Puebla, to the writer's disgust. Larraga, who has invaded the Huasteca veracruzana, asks to be chief of operations of San Luis Potosí, where Caraveo is.

| p. | clear words before | reading |
|----|------------------------------|------------------------------|
| p1 | nombramientos de | jefes {b/d}e operaciones |
| p1 | nombró á | cintora |
| p1 | El movimiento de | tampico |
| p1 | pues | gorozave |
| p1 | y | rabatte |
| p1 | subalternos de | martinezherrera |
| p1 | salió con | las fuerzas |
| p1 | perseguir á | larraga |
| p1 | llegó antier | delpuerto |
| p1 | amigo | felix lopez |
| p1 | que | severino leal |
| p1 | las fuerzas de | gpe sanchez |
| p1 | llamaron á | chao |
| p1 | y á | martinezherrera |
| p1 | para | e l puerto |
| p1 | las | comp petroleras |
| p1 | campamentos de | e l aguila |
| p1 | fuerzas de | panuncio |
| p1 | los elementos | comprometidos |
| p1 | entre otros | pous dr castillo lic avila salvador barcena espino barros en{s}riquez de rivera antonio cordero |
| p1 | he visto á | vicente vertiz luisgarcia piment[e]l felipe {d/b}arrios fernando teresa |
| p2 | dispone | en mich[oacan]oacan |
| p2 | movimiento de | ismael hernandez |
| p2 | apellido | pon{2/s} |
| p2 | El | gral ricardo morales |
| p2 | tomando á | teocelo |
| p2 | El | gral echagaray |
| p2 | región | de jalapa |
| p2 | llamé á | isauro |
| p2 | y á | fidencio lopez |
| p2 | de | puebla |
| p2 | límites de (Oax. con Pue.) | oax[.] [con] pue[.] |
| p2 | lanzó | isauro |
| p2 | verdad.- [run 13] debe moverse ya | castulo perez |
| p2 | por | minatitlan |
| p2 | Don | rafael pimentel |
| p2 | — | ju[a]n barrios |
| p2 | rumbo á | jalapa |
| p2 | está | isidro fuen{u/t}es sosa |
| p2 | de | mich[oacan] |
| p3 | El Estado | d{a/e} mexico |
| p3 | el de | mich[oacan]oacan |
| p3 | El de | guanajuato |
| p3 | está | hidalgo |
| p3 | y | tlaxcala |
| p3 | cerca de | pachuca |
| p3 | dirección de | ferrer vega |
| p3 | la misma de | pineda |
| p3 | el nombre de | manuel garcia |
| p3 | El | gral larraga |
| p3 | en la | huasteca potosina |
| p3 | invadió también la | veracruzana |
| p3 | J. de Op. de | san luis potosi |
| p3 | está | caraveo |
| p3 | nombramiento de | larraga |
| p3 | representante de | lar{s/r}aga |
| p3 | cuñado de | manuel ma{4/l}len |
| p3 | el Lic. | ceniceros y villarreal |
| p3 | del P. | catolico |
| p3 | referido | pelaez |
| p3 | con el | gral fernando gonzalez |

### DCXXI.5.481.1: 15 May 1922. Mina to Greer.

Lic. de la Hoz and Escobar have made peace with the writer. Guillermo Pous: Michoacán and Veracruz have men but need arms and ammunition; 6,000 to 10,000 carbines, machine guns and cartridges should be sent; a seaman can bring the ship. Ferrer Vega reports the Felicista movement in Tabasco: Green holds San Pedro, and when Pineda rises Green will have to join; Pineda, Puig, Solís and Mireles; Pineda would hold the ports of Tabasco and bring war material for Campeche and Yucatán, Veracruz and Chiapas with an entry for the arms by way of Guatemala. Some federals who seemed friends were betraying them. Rumours of agreements with Murguía, Cantú, Blanco and the Partido Republicano; Amaro is being beaten in the north.

| p. | clear words before | reading |
|----|------------------------------|------------------------------|
| p1 | [1] nuestro amigo | mena |
| p1 | [2] que el | lic de la hoz |
| p1 | [2] y | escobar |
| p1 | [3] para | la junta |
| p1 | [4]  | don guillermo pous |
| p1 | [5] elementos importantes en | mich[oacan] |
| p1 | [5] y | veracruz |
| p1 | [6] faltan | armas |
| p1 | [6] y | municiones |
| p1 | [7] de 6 á 10 | mil carabinas |
| p1 | [8] algunas | ametralladoras |
| p1 | [8] y | parque |
| p1 | [9] un | marino |
| p1 | [10] trajera | el bu{a/q}ue |
| p1 | [11] en | veracruz |
| p1 | [12] conquistar | a guadalupe sanchez |
| p1 | [13] ir á | mich[oacan] |
| p1 | [14] El asunto | de puebla |
| p1 | [15] Aquí está | isauro lopez |
| p1 | [16] se hagan | movimientos |
| p1 | [17] Por el | estado de veracruz |
| p1 | [18] surgiendo | levantamientos |
| p1 | [19] están | escasos de parque |
| p1 | nuestro amigo | ferrer vega |
| p1 | [20] que el | movimiento felicista en tabasco |
| p1 | [21] Estado; | green |
| p1 | [21] la de | san pedro |
| p1 | [22] adherirse al | mo{t/v}imiento felicista |
| p1 | [23] ir | a tabasco |
| p1 | [23] pidió á | torruco |
| p2 | [24] porque al | rebelarse pineda |
| p2 | [25] forzosamente | green |
| p2 | [25] pasará á ser | nuestra |
| p2 | [26] llamarse | revolucionaria |
| p2 | [27] sigue | green |
| p2 | [27] hombres en | san pedro |
| p2 | [27] ; | felicistas |
| p2 | [28] 400 á 500; | regionales |
| p2 | [28] combaten | a green |
| p2 | [28] y son | nuestros |
| p2 | [29] la hora | de pineda |
| p2 | [29] 400 | armados |
| p2 | [30] y | municionados |
| p2 | [30] al mando | de pineda |
| p2 | [31] al mando | de puig |
| p2 | [31] y | solis |
| p2 | [31] 3 ó 400 | arm{e/a}s |
| p2 | [32] y | mireles |
| p2 | [32] el jefe de | las operaciones |
| p2 | [33] seguramente al | sublevarse pineda |
| p2 | [34] seguirlo con 1000 | hombres |
| p2 | [34] tiene a | su mando |
| p2 | [35] reconoce | el grado que |
| p2 | [36] contará con | los puertos |
| p2 | [37] de | tabasco |
| p2 | [37] elementos | de guerra |
| p2 | [38] para | campeche y yucatan |
| p2 | [39] parte de | veracruz y chiap{e/a}s |
| p2 | [39] el segundo | de pineda |
| p2 | [40] no es | levantado en chiap[a]s |
| p2 | [41] operar con | guatemala |
| p2 | [42] entrada | del armamento |
| p2 | [42] se | perderia |
| p2 | nuestro amigo | ferrer vega |
| p2 | [43] varios | federales |
| p2 | [43] nos | vendian |
| p2 | [44] de acuerdo | con murguia |
| p2 | [44] , | con cantu blanco |
| p2 | [44] con el | partido republicano |
| p2 | [45] siendo | batido |
| p2 | [46] momentos | amaro |
| p2 | [46] ocho | carros con tropas |
| p2 | [46] y | artilleria |

### DCXXI.1.117.2: 14 July [1922]. "E." to "W." (Guillermo Rosas).

"E." was introduced to Hermilo Carpizo of Campeche, a rich man devoted to the cause; they discussed the movement of Castilla Brito; Carpizo will send the chief an envoy and perhaps a boat to fetch arms and ammunition, and a password is agreed; the coming "substitution" of the crafty Pimentel, prompted by his brother and by Rabasa; money for Mario; the entry of the chief will produce "una estruendosa convulsión". The year is the CEHM's; the clear text speaks of the Partido Cooperatista and the elections to Congress.

| p. | clear words before | reading |
|----|------------------------------|------------------------------|
| p1 | presentado al Señor | hermilo carpizo de campeche |
| p1 | honor | able acaudalado que |
| p1 | demuestra | gran a{la/d}hesion |
| p1 | á | la causa |
| p1 | Discutimos sobre el | movimiento de castilla brito |
| p1 | mandarían | al jefe un enviado |
| p1 | y posiblemente | una embarcacion para |
| p1 | recibir | armas y municiones |
| p1 | así también | para ultimar |
| p1 | Como | contra |
| p1 | se | ña |
| p1 | Anoche | salio carpizo |
| p1 | nota de los | perfidos |
| p1 | Avisaré la | substitucion |
| p1 | del mañoso | de pimentel |
| p1 | por | rabasa |
| p1 | Espero | las dos cartas que le |
| p1 | felicitación | por mi |
| p1 | pequeño | esfuerzo |
| p1 | hemos | conseguido para mario un |
| p1 | poco | de dinero |
| p1 | Libertad. | la entrad{d/a} del jefe |
| p1 | producirá una | estruendosa convulsion |
| p2 | si esto se prolonga | la gente del campo no |
| p2 | podrá | sostenerse por |
| p2 | falta | de elementos |
| p2 | Qué pasa con | ismael |
| p2 | su promesa de | abrazarnos pronto |
| p2 | saludar á | pepe |
| p2 | su amable | tarjetita |
| p2 | abrazo para | el jefe |


## Limits

- **One reader.** The groups were copied from the CEHM viewer's images by one reader and checked against the images where the decoding faltered; no second person has compared them with the scans. Clear text is quoted only as context and was not transcribed in full.
- **Pencil run numbers.** DCXXI.5.470.2 and 5.481.1 have pencil figures (1–18, 1–46) beside the cipher runs, as if someone had worked through them, perhaps on a separate sheet. No such sheet was found in these items or in their neighbours (5.469.2, 5.470.1, 5.481.2, 5.482.1). If one exists, these two letters were deciphered at the time.
- **The Lozano letter** depends on thirteen values inferred from context, and one run is left unread.
- **Names.** A few names are read as the cipher gives them where the person was not identified (Ramón Mana, José Gream Pons, Demaure, Golea). Typist slips in names are corrected only where the name occurs correctly elsewhere in these letters or is well known.
- **Images.** The CEHM-Carso reserves its rights in the images; none is reproduced here. Each letter can be seen at `https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/<box>/<folio>/<sub>/DCXXI.<box>.<folio>.<sub>.0001.jpg`.

## Search for earlier readings (29 December 2026, 09:30–10:00 UTC)

- **CypherSolver** at commit b493608 (06:44 UTC): every file under `targets/` grepped for the thirteen shelfmarks. None has a reading. DCXXI.3.256.2 is named in `mina1922` and `duhart1921` as not worked; 3.263.1 and 3.278.1 stand in catalogue entry 1445 as "none deciphered"; the others appear only in the lists of research lanes. Its issues and pull requests were searched by the shelfmarks and by Mina, Ariza, Greer, Lozano, Felicista and Félix Díaz. The open pull requests on this fonds (#4959, #4977, A. Beling, 29 December) treat other letters.
- **Zenodo**, by shelfmark, archive, writers' names, places and solvers' names: nothing on these letters. B. Montalvo's record of Mexican army telegrams (10.5281/zenodo.25734115) treats another archive.
- **GitHub repositories** of five other solvers (OrjanLax345, y22t19053, KubaFracek, D. Oranchak, NoAutopilot): no DCXXI shelfmark or these names. GitHub-wide code search could not be run.
- **The AI Decipherment Register** (full JSON): only Argumedo's two letters of this fonds.
- **Print.** R. Narváez's article on Mexican cryptosystems of 1907–1921 [4] treats only Argumedo's letters (DCXXI.3.244.1, 3.250.2) and the Wellington letter. Not searched: Narváez's book of 2019, and the histories of the Felicista exile, which may quote these letters in clear.

## Sources

1. CypherSolver (D. Bourdeau and contributors), `targets/mina1922` (agp1p7, PR #2860, 20 Dec 2026; B. Dudout, `ariza_letters`, PR #3299, and PRs #4019, #4427), <https://github.com/dbourdeau/cyphersolver>.
2. CypherSolver, `targets/servin1923` (Clave E; B. Dudout and others), and lane `research/hunt_2026-12-23/mexico5`, `held.json`.
3. CypherSolver, lane `research/hunt_2026-12-23/mexico5`, `felicista_keys.py` and `attach.json` (catalogue group 1445), D. Bourdeau, 23–24 Dec 2026.
4. R. Narváez, "Sobre algunos criptosistemas mexicanos de principios del siglo XX", *Documenta & Instrumenta* 13 (2015), pp. 107–132, doi:10.5209/rev_DOCU.2015.v13.49742.
5. P. V. N. Henderson and H. L. Zarauz López, "Félix Díaz y el exilio mexicano", for the setting.
6. Centro de Estudios de Historia de México Carso, Mexico City, Fondo DCXXI, Archivo de Félix Díaz: DCXXI.1.117.2, 3.256.2, 3.263.1, 3.278.1, 3.298.1, 3.307.2, 4.360.2, 4.376.2, 4.420.2, 5.431.2, 5.439.2, 5.470.2, 5.481.1 (public viewer, seen 29 Dec 2026).

Data: transcription, keys, readings and `check.py` are in the accompanying data file.
