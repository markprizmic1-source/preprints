# PARTIAL: two places in General Rocha's code, signs 371 and 355 (7 January 1873)

Mark Vladimir Prizmic, 29 December 2026. A note, not a paper. **Neither sign is proved.**

On 7 January 1873 General Sóstenes Rocha telegraphed from Durango to the President (AHSEDENA, Operaciones Militares, XI/481.4/10907, PDF pp. 23-29). The Governor of Zacatecas, he says, has written to him that a new revolution will break out, "ramificada con [371] y [355]": connected with two places whose code words are not known. The rest of the telegram is read in "Twenty-two cipher telegrams of the Mexican War Ministry, 1868-1880", <https://doi.org/10.5281/zenodo.25750148>.

| Sign | First guess | Estimated odds | Rivals |
|---|---|---|---|
| 371 | Tepic | 50% | Veracruz 30%, another place 20% |
| 355 | Guanajuato | 35% | Jalisco or Guadalajara 30%, Guerrero 10%, another place 25% |

## What is known
- The end of the word list has places in alphabetical order. 360 is *Morelia* and 366 *Sinaloa* (both from decipherments of the time). So 371 is a place in *s* to *z* and 355 one before *Morelia*.
- The list mixes towns with states, so counting along it gives no single answer. If only states followed Sinaloa, 371 would be Veracruz. With one or two towns among them it can be Tepic.

## Why Tepic is put first
- Manuel Lozada's people proclaimed their Plan Libertador in the Tepic district on 17 January 1873, ten days after the telegram.
- Rocha had just been ordered to send his men towards Mazatlán, on that side of the country (10907, pp. 14-20).
- Tepic borders on the country where Rocha and the Governor of Zacatecas were. Nothing found in the files for that month points to Veracruz.

## How the odds were made
`place_model.py` draws many possible alphabetical lists, keeps those in which Morelia and Sinaloa stand at their known numbers, and weighs the names by how well they fit the history. **The chances and weights in it are my own judgement.** The odds are a way of stating a guess, not evidence. By position alone the model favours Veracruz for 371 (`place_model_output.txt`).

## What was searched
No other telegram with either code: files 9597-9796 (9,921 pages, by a page detector that can miss short or faint cipher), the files listed in the paper, and the transcriptions in CypherSolver. The ministry's own summary of file 10907 and the Zacatecas file for the same week (10908) do not name the places.

## What would settle it
One more telegram that uses 371 or 355 beside a clear copy, or the code book itself.

Work done with Claude (Anthropic) under the author's direction. Licence CC BY 4.0.
