---
title: "Jesús Carranza to Pablo González, Matamoros, 17 November 1913: a telegram in Clave Extra 3 (CEHM-Carso LXVIII-1.7.819.1)"
author: "Mark Vladimir Prizmic`\\\\`{=latex}`\\small`{=latex} Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029"
header-includes:
  - \usepackage{xurl}
date: "Working paper, version 1, 29 December 2026"
geometry: margin=2.2cm
fontsize: 11pt
mainfont: DejaVu Serif
---

## Abstract

A telegram of General Jesús Carranza, written at Matamoros on 17 November 1913 to General Pablo González, is kept in the archive of the Centro de Estudios de Historia de México (CEHM-Carso), fonds LXVIII-1, as item 7.819.1. Most of it is in clear; one passage of fourteen words is in figures. The figures read with "Clave Extra 3", a number key whose values were recovered by B. Dudout in the CypherSolver project. The passage asks that, once the place is taken, Colonel Ricaut be sent to Matamoros to secure operations there. Thirteen of the fourteen cipher words decode exactly; one, *garantizar*, lacks one figure.

## 1. Source and prior work

The telegram is CEHM-Carso, LXVIII-1.7.819.1, shown as page images in the archive's online viewer.[^1] It was read from those images, figure by figure from enlargements, before the key was applied. A second transcription of every figure was then made blind, from the same images, by a reader who had not seen the key or the reading; the two agree in every figure. No images are reproduced here.

[^1]: <https://visor.cehm.org.mx/assets/docx/fondos/jzd/LXVIII-1/7/819/1/LXVIII-1.7.819.1.0001.jpg> and the images that follow.

The key is CypherSolver's target `murguia1914` (B. Dudout).[^2] The project's research lane `research/hunt_2026-12-21/cehm` (`held.json`) lists this telegram as readable with that key, without a reading.

[^2]: <https://github.com/dbourdeau/cyphersolver>, commit b493608 (29 December 2026).

Searches made on 29 December 2026 found no reading of the telegram: the CypherSolver repository, catalogue, issues and pull requests; Zenodo (B. Montalvo's large record of Mexican cipher telegrams does not include this item); the AI Decipherment Register; and the web. "First full published reading" below means first as far as these searches go.

## 2. Key

Figures to plain, for the values used here: 10=a, 20=a, 12=i, 16=e, 26=e, 18=c, 24=g, 27=d, 32=r, 42=r, 40=l, 44=p, 45=o, 47=n, 48=m, 50=s, 60=s, 59=t, 69=t, 63=z, 68=u; word codes 87=para, 91=la, 99=que. Several letters have more than one figure. The figures are written in a row joined by hyphens, with no word division.

## 3. The telegram

Cipher words are in italics; the rest is in clear on the form.

**Spanish.** Ayer salieron autos conduciendo mercancías á que se refiere el Gral. Caballero. Ya sigo agenciando con los proveedores tener una existencia de la misma para seguir haciendo remisiones. Espero, como me dice en su mensaje de anoche, tener hoy la grata nueva de la toma de esa plaza para hacerlo saber á nuestro primer Jefe. Conviene *que al tomar* la *plaza* se sirva ordenarme la salida *para esta* el coronel *Ricaut* para *poder garantizar las operaciones en este lugar*. Póngame mensaje inmediatamente sobre si lo espero en esta para mandarle auto ó ir á encontrarlo. Buenos amigos desean acompañarme. Salúdalo afectuosamente.

**English.** Yesterday the cars left carrying the goods General Caballero refers to. I am still arranging with the suppliers to hold a stock of them so as to go on sending consignments. I hope, as you tell me in your message of last night, to have today the good news of the taking of that place, so as to let our First Chief know. It would be well that, on taking the place, you order Colonel Ricaut to leave for here, so that he can secure operations in this place. Wire me at once whether I should wait for him here to send him a car, or go to meet him. Good friends wish to come with me. Greet him warmly.

The fourteen cipher words are: 99 *que*; 20-40 *al*; 69-45-48-10-42 *tomar*; 44-40-10-63-10 *plaza*; 87 *para*; 26-60-69-10 *esta*; 42-12-18-10-68-59 *Ricaut*; 44-45-27-16-32 *poder*; 24-10-42-20-47-69-12-63-42 *garantizr*, with the *a* before the last *r* missing; 91-60 *las*; 45-44-16-42-10-18-12-45-47-16-50 *operaciones*; 16-47 *en*; 26-60-69-16 *este*; 40-68-24-10-42 *lugar*.

## 4. Data

`data.txt` gives every cipher word with its figures and reading. `check.py` decodes each word and prints the counts (`python3 check.py`; output in `check_output.txt`). The files are in the data archive of this record and at <https://github.com/markprizmic1-source/preprints>.

## References

1. CEHM-Carso, fonds LXVIII-1, item 7.819.1 (see note 1).
2. CypherSolver, target `murguia1914` (B. Dudout) and research lane `research/hunt_2026-12-21/cehm`, <https://github.com/dbourdeau/cyphersolver>, commit b493608.
3. B. Montalvo, *Mexican cipher telegrams transcribed and read (1878–1920)*, Zenodo record 25734115 (version of 29 December 2026); consulted for overlap.
