---
title: "\"Guadalupe Sánchez … se lanzará a la revolución\": two cipher letters of the Felicista Junta of Orizaba, April 1923 (CEHM-Carso, Fondo DCXXI, Archivo de Félix Díaz)"
author: 'Mark Vladimir Prizmic`\\`{=latex}`\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029'
header-includes:
  - \usepackage{xurl}
date: "Working paper, version 1, 29 December 2026"
geometry: margin=2.2cm
fontsize: 10.5pt
mainfont: DejaVu Serif
---

## Summary

Two letters of the "H. Junta Revolucionaria" of Orizaba to General Félix Díaz in New Orleans, signed by its president Benito Pérez and secretary Pascual Juárez, are given here in full: DCXXI.8.808.2 of 5 April [1923] and DCXXI.9.832.1 of 26 April [1923]. They are typed in clear Spanish with names, places and the telling words in numbers. All 44 cipher runs (27 and 17) are read; one carries a typist's slip, corrected and marked. Apart from the writer's address at the foot of 8.808.2, which is pencilled in clear, no decipherment of the time stands on either letter.

The first letter reports that the chief of military operations in Veracruz, General Guadalupe Sánchez, would rise against the government with all the forces under him "tan pronto como se acaudille el movimiento", and asks Díaz for a proclamation to the army. Sánchez did rebel, with Adolfo de la Huerta, in December 1923.

**These are not first decipherments.** The system is that of CypherSolver's target `perez1923`, and the rule that sets its key, the day of the month, was found by Daniel Bourdeau in CypherSolver's lane mexico5, which lists both letters and quotes four phrases of 8.808.2 [1, 2]. What is new is the first full published text of each, as far as checked.

## The key

The alphabet has 25 letters (no K or W; Ñ counted), numbered in order from a starting number and wrapping after 25. The starting number, the value of A, is the day of the month; for days above 25 it is the sum of the day's two digits [2]. So on 5 April A = 5 (a 5, b 6 … u 25, v 1 … z 4), and on 26 April A = 2 + 6 = 8. `check.py` scores each letter under all 25 possible starts with Spanish four-letter counts: the start given by the date is best both times, by a wide margin (8.808.2: −4.37 against −7.45 for the next best; 9.832.1: −4.70 against −7.22).

## DCXXI.8.808.2: Pérez and Juárez to Díaz, 5 April [1923]

Through an intermediary the Junta has assurances that Guadalupe Sánchez, chief of operations of the State, with all the forces in his charge, would come over and rise against the government, which is harassing him, as soon as someone leads the movement. The army in general is demoralised; several chiefs with troops are so discontented that, the writer says, a proclamation to the army and an appeal to dignify it would turn the institution to their side, since the "Bolshevik" government has degraded it. The writer has been to Paso del Macho to see Don Celestino González, a Spanish merchant, whom he has commissioned to visit Díaz with funds. He is going to Mexico City to meet other discontented officers, "para seguir minando el ejército", the best way to fight the government "sirviéndose hasta de sus mismos elementos para destruirlo por su base". The address in cipher at the foot is "Avenida Hidalgo número treinta y tres, Orizaba, Ver.", with a pencil gloss of the time.

| clear words before | reading |
|---|---|
| el actual | jefe de operaciones del estado guadalupe sanchez |
| todos los | elementos que estan a su cargo |
| y se | lanzara a la revolucion |
| contra | el gobierno |
| porque lo | estan hostilizando mucho |
| tan pronto como se | acaudille el movimiento |
| En general el | ejercito |
| varios | jefes con mando de fuerza |
| asegurar a Ud. | convertiriamos |
| la institución en | nuestro |
| lanzándole una | proclama |
| le hiciera un | llamamiento |
| porque el | gobierno bolchevique |
| Esta | proclama |
| con la que se | lance a la nacion |
| este | jefe de operaciones |
| tal vez los | contingentes de piel roja |
| estuve en | paso del macho |
| a ver a don | celestino gonzalez comerciante español |
| voy a | me{y/j}ico |
| entrevistar otros | jefes militares descontentos |
| para seguir | minando el ejercito |
| eficaz de | combatir a este gobierno |
| sirviéndose hasta de | sus mismos elementos |
| para | destruirlo por su base |
| y que | cifrado cito al calce que es donde tengo establecido mi consultorio medico |
| la H. | junta |

The run "contingentes de piel roja" ("red-skinned contingents", probably the native troops of the State) is read as it stands.

## DCXXI.9.832.1: Pérez to Díaz, 26 April [1923]

Back in Orizaba, Pérez asked Don Celestino González of Paso del Macho for his report on the fund-raising that Díaz had ordered on 12 March for the project of General A[quilino] Juárez in Tabasco. González answered (the reply is copied) that the people he approached would not pay, and returned the receipts. Pérez then learned that González had turned against him, under the influence of Nicolás Valerio Lara, who was using a forged letter of Díaz to turn the Felicistas against Pérez. A letter of Dr A. T. Acevedo, signed "A. Medeano", is mentioned. Pérez copies his reply to González of 25 April, and ends: Guadalupe Sánchez, all agree, is a dangerous man capable of any baseness.

| clear words before | reading |
|---|---|
| regresé aquí a | orizaba |
| al Sr. don | celestino gonzalez |
| de | paso |
| del | macho |
| proyecto del Sr. | gral a juarez |
| en | tabasco |
| Sr. Dr. | a t acevedo |
| (place) | orizaba |
| un Sr. que anda | operando |
| Firmado: A. | medeano |
| don | celestino gonzalez |
| del Sr. | nicolas valerio lara |
| este Sr. | lara |
| dirigir a | don celestino |
| Sr. don | celestino gonzalez paso del macho |
| Firmado | benito perez |
| el asunto de | guadalupe sanchez |

The signature "medeano" is read as it stands; it may be a slip for *Medrano*. "Acevedo" is probably the Dr A. del Toro Acevedo whose newspaper portrait is filed in DCXXI.9.846.1.

## Limits

One reader copied the groups from the CEHM viewer's images; no second person has checked them. Only the cipher runs and the clear words before them are given. The year 1923 is the CEHM's and fits the content. No images are reproduced (the CEHM-Carso reserves its rights): `https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/8/808/2/DCXXI.8.808.2.0001.jpg` and `…/9/832/1/DCXXI.9.832.1.0001.jpg`.

## Search for earlier readings (29 December 2026, 10:10–10:20 UTC)

CypherSolver at b493608: no target cites either shelfmark; lane mexico5 lists both and quotes four phrases of 8.808.2. Its pull requests (by shelfmark, perez1923, Orizaba) and issues: none on these letters. Zenodo (shelfmarks, Benito Pérez, Celestino González, Junta Revolucionaria, Orizaba): nothing but the author's own paper on other letters of the fonds [3]. The fuller sweep of the same day for that paper (other solvers' repositories, the AI Decipherment Register, Narváez 2015) found nothing on this fonds beyond Argumedo and Wellington. Not searched: Narváez's book of 2019 and histories of the Felicista exile.

## Sources

1. CypherSolver (D. Bourdeau and contributors), `targets/perez1923`, <https://github.com/dbourdeau/cyphersolver>.
2. CypherSolver, lane `research/hunt_2026-12-23/mexico5`, `held.json` (the date rule; D. Bourdeau, 23–24 Dec 2026).
3. M. V. Prizmic, "Se apoderará de dicho puerto": thirteen cipher letters of the Felicista conspiracy, Mexico City, 1921–1922, working paper, 2026, doi:10.5281/zenodo.25749032.
4. Centro de Estudios de Historia de México Carso, Mexico City, Fondo DCXXI, Archivo de Félix Díaz, DCXXI.8.808.2 and DCXXI.9.832.1 (public viewer, seen 29 Dec 2026).

Data: transcription, readings and `check.py` are in the accompanying data file.
