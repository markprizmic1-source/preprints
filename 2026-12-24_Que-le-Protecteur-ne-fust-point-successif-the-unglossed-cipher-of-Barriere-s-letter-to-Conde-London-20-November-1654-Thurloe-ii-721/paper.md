---
title: "\"Que le Protecteur ne fust point successif\": the unglossed cipher of Barrière's letter to the Prince of Condé, London, 20 November 1654 (Birch, *Thurloe State Papers* ii, pp. 721–722)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 24 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
header-includes: |
  \usepackage{xurl}
---

# Abstract

Henri de Taillefer, seigneur de Barrière, the Prince of Condé's agent in London, wrote to Condé on 20 November 1654 (N.S.). Thurloe's office intercepted the letter, and Thomas Birch printed it in 1742 with its cipher numbers, their marks, and lines of a partial decipherment of the time printed under the cipher. That partial decipherment leaves five of the 25 cipher lines without any gloss and gaps in the others. This paper reads the letter with the Condé–Barrière nomenclator of 1655 (BL Add MS 4200 f. 108), which turns out to be in use already in November 1654.

Of 399 cipher groups, **355 are read (89.0%), 33 probable (8.3%) and 11 unread (2.8%)**. On the five lines that carry no gloss at all (83 groups) the figures are 64 read (77.1%), 13 probable and 6 unread. The new passages include the opening ("touchant la paix entre France et Angleterre … encore pendante"); the report that Blake's fleet, gone into the Mediterranean, would attack the Duke of Guise if it met him and was said to have a design on the Îles d'Hyères, "car ils ont grande envie d'avoir un port sur cette mer-là"; and a corrected reading of the glossed passage on the Army, which had opposed the Protectorate being *successif* (hereditary).

**This is not a first decipherment of the letter.** A decipherment of the time is printed under most of it. What is new is the key, the reading of the unglossed lines and gaps, and the rule that pairs each printed gloss line with the cipher line *after* it.

# 1. The letter

Barrière to Condé, "Londres, 20. Novemb. 1654. [N. S.]", printed by Birch, *A Collection of the State Papers of John Thurloe* ii (London, 1742), pp. 721–722, from "Vol. xx. p. 107" of the Thurloe papers (now Bodleian Library, MS. Rawlinson A. 20, which I have not seen). The letter is in French, partly in clear and partly in numbers with marks above them. Birch prints the numbers with their marks and, in smaller type, a line of decipherment under most cipher lines. British History Online gives a rekeyed text that mixes the gloss into the clear text and drops most of the numbers; this paper uses the page images of the 1742 print (Internet Archive, `collectionofstat02thur`). No image is reproduced here.

The letter is the third of a series: Barrière's letter of 30 October 1654 (Birch ii, p. 696, in clear) reports that Parliament had voted the Protector's office elective.

# 2. Earlier work

- **The decipherment of the time.** Birch prints it under the cipher. It covers 20 of the 25 cipher lines, in part; it is often syllable by syllable ("su c se si e", "ra me ne ront à") and sometimes wrong ("le prize de may", "l'embass. d'Espagne de crainte en mieux").
- **S. Tomokiyo** (cryptiana: the page on ciphers of Louis XIV's time, and "Two syllabic challenges (1653, 1654)", 2024) identified the cipher of f. 108 as the Condé–Barrière cipher of 1655 and noted that Add MS 4200 holds undeciphered letters of the correspondence.
- **cipher-lab** (NoAutopilot, GitHub, 25 September 2026, entry `thurloe-barriere-1654`) transcribed this letter twice, treated it as a word-per-code nomenclator, paired each gloss line with the cipher line printed *above* it, and closed it as negative against a matched control. That pairing is the wrong way round (section 4).
- **CypherSolver** (D. Bourdeau and contributors) lists two other letters of the correspondence (BL Add MS 4200 ff. 98 and 101; DECODE R8395, R8398) as open; it has no entry for this letter. Its Thurloe entries (`targets/thurloe/`, the Thurloe print sweep of 7 December 2026) do not include it.
- No reading of the letter was found on 24 December 2026 (23:30–23:55 UTC) in CypherSolver (fresh clone at 10198021f; issues and pull requests searched for *Barriere*, *Barrière*, *Thurloe 721*, *Conde 1654*, *Condé 1655*, *Add MS 4200*, R8399, R8405, R8406), in J. Frąckiewicz's cipher repository (e73ef63), in cipher-lab (4fdb3234c), on Zenodo, or in two web searches.
- **What I have not seen.** The letter as Condé received it. Barrière's despatches at Chantilly (Archives du Musée Condé) were copied in 1895 for S. R. Gardiner; the copies are BL Add MS 35252. Condé's copy may carry a full decipherment of the time. Gardiner's *History of the Commonwealth and Protectorate* (vols. iii–iv) quotes other letters of Barrière from these copies, but not this one. The Duc d'Aumale's appendix of Barrière letters (*Histoire des princes de Condé* vi) stops before November 1654, according to cipher-lab; I have not checked it myself.

# 3. The key

BL Add MS 4200 f. 108 (DECODE R8405 and R8406, pp. 1–3) is a sheet of the 1655 cipher: a nomenclator of numbers 1–99, each used with one of eight marks, where the mark chooses the section.

| mark | section |
|---|---|
| circumflex | letters A–Z (A 28, B 29 … Z 45), nulls 31–33 and 62, and words in A–B |
| two dots | a second row of letters (A 26/27 … Z 52) and words in C–D |
| acute | words and syllables in E–G (and H) |
| hacek | H–M |
| grave | N–P, and *qua, quand, quantité, qualité, quartier* at 95–99 |
| bar (single or double) | Q–S (and T) |
| one dot | T–V |
| none | names, towns and countries (10 le Roy, 16–17 le Protecteur, 18–19 Barrière, 22–24 V.A., 40 l'ambassadeur d'Espagne, 49 l'armée navale, 61 le Parlement, 77 Arras, 80 France, 82 Angleterre, 84 Espagne …) |

There is also a row of letter signs (*a, x* E; *c* L; *d* T or S; *f* B or U; *o* I or N; *ф* S; *⊙* N; *ll* T; *r* Y and others). The table in `key.tsv` has 556 rows. The A–B word column lies in the binding gutter and is mostly not visible on the photographs, so most circumflex words cannot be checked against the key. Nulls are listed on R8406 ("Nuls").

The key was read by me from the DECODE photographs. Its identification with this correspondence is Tomokiyo's.

# 4. How it was read

1. **Transcription.** The 25 cipher lines were transcribed from the 1742 page images, with their marks (`transcription.txt`; clear text in angle brackets).
2. **The gloss rule.** Each line of decipherment is printed *under* one cipher line but belongs to the cipher line *after* it. On 14 lines the gloss fits the next line group by group and fits the line above nowhere. For example, "su c se si e" lies under line P5 but is the decipherment of P6, whose first groups are 80- 29- 58- 70- 21: (*su ccessi f*, with the key); "ra me ne ront à" lies under P9 and belongs to P10 (23- 25v 7\` 47- 27:). The one exception is the last page, where the gloss of P24 is printed at the top of p. 722, above its cipher line.
3. **Decoding.** `decode.py` gives each group the value of its number under its printed mark, with no corrections. The reading then uses the gloss where there is one, the sense of the sentence, and, in six places on the unglossed lines, a different mark from the printed one (`corrections.tsv`). Five of the six are in the first line, where Birch's marks are visibly disturbed.
4. **Status.** Each group has one status in `status.tsv`: **read** (the key value fits the sentence, with at most the listed mark change, or the gloss confirms it); **probable** (a value from sense or gloss only, or from a key cell that is itself doubtful or hidden); **unread**.

# 5. The text

Cipher in capitals; clear text in lower case; {braces} probable; [?] unread. Line labels are those of `transcription.txt`.

> PAR mes deux dernieres lettres je mandois à V.A. ce que je craignois qui arrivast ici touchant LA PAIX ENTRE FRANCE ET ANGLETERRE, qui certainement a esté fort {AVANCÉE}, à qui est encore PENDANTE [P1]. [? {? ?}] PAR BEAUCOUP DE GENS [?] À PRÉSENT [? ? ? ?] {ESTRE CHANGÉE}, CAR en l'estat où sont les affaires [P2], [?] SI TOUTES CHOSES S'Y CHANGENT FORT, n'y ayant rien D'ESTABLY POUR LE GOUVERNEMENT [P3], LE PARLEMENT ET LE PROTECTEUR ESTANT FORT OPPOSÉS, {SI} QUOYQUE JE NE DOUBTE POINT QUE LE PROTECTEUR NE DEMEURE LE MAISTRE, PUISQUE JE SÇAY QU'IL L'EST DE L'ARMÉE PRÉSENTEMENT, qui s'estoit OPPOSÉE À {CE QUE} LE PROTECTEUR NE FUST POINT SUCCESSIF, et qui ne vouloit point qu'il eust une {AUTO}RITÉ ABSOLUE [P4–P6]; mais je croy que peu à peu il la fera CHANGER DE SENT[IMENT], en lui faisant voir que si LE PARLEMENT EST LE MAISTRE, IL CASSERA L'ARMÉE, et qu'après cela il voudroit sçavoir les raisons pourquoy elle a rompu les deux derniers PARLEMENTS de son [? ?], qui est un crime AU PREMIER CHEF, et par conséquent où il va de LA VIE. Ces raisons-là RAMÈNERONT AS-SEUREMENT LA PARTIE DE L'ARMÉE QUI s'estoit SÉPARÉE DE lui {LUY} [P7–P11]. Ces incertitudes font que L'AMBASSADEUR D'ESPAGNE ne veut pas se HASTER de TRAITER, ne sachant pas encore LEQUEL DESSEIN {LE PORTEROIT}, ET IL NE FAUT POINT L'ES{TAT} DE TRAITER QUE LE PARLEMENT NE SOIT SÉPARÉ, ce qui ne se fera que le 19 de {MARS}, CAR ON LA PROLONGE D'UN MOIS [P11–P15]. Ce qu'il va à craindre, c'est que le ROY D'ESPAGNE NE FAISANT {UNE} LA PROPOSITION, OU QUE L'ON FASSE LA PAIX AVECQUE LA FRANCE; L'AMBASSADEUR D'ESPAGNE est fort persuadé que cela ne se fera pas [P15–P16].
>
> Il est vrai qu'on croit que L'ARMÉE NAVALE, QUI EST ALLÉE À LA MER MÉDITERRANÉE, [A] QUELQUE {GRAND DESSEIN}. Le bruit est tout commun que si ELLE {RENCONTRE} MONSIEUR DE GUISE, ELLE L'ATTAQUERA; MAIS ON M'A DICT QU'IL AIT DESSEIN SUR LES ISLES D'HIÈRES, CAR ILS ONT {GRANDE} ENVIE D'AVOIR UN PORT SUR {CETTE} MER-LÀ. Dans peu de temps nous en serons esclaircis [P16–P20].
>
> Je vis hier LE PROTECTEUR pour lui FAIRE COMPLIMENT DE LA PART DE V.A. SUR SA CHEUTE ET SUR SA GUÉRISON. Je lui dis que j'en avois eu ORDRE il y avoit long temps, mais que ma maladie m'avoit empesché de m'aquiter de ce devoir. Il n'y a sorte de compliments ni de civilités au monde qu'il ne me fit POUR V.A., et me dit MILLE BELLES CHOSES SUR CE QUE V.A. AVOIT [?] FAICT À ARRAS, ET QUE CESTE ACTION AVOIT PLUS MIS {[40]} DE CRAINTE DANS LE COEUR de vos ENNEMIS QUE S'IL {…}R{DU} UNE BATTAILLE. IL finit en me priant de mander À V.A. QU'IL LE [? ?] asseurent [P20–P25].

**In English (the cipher parts in italics).** By my last two letters I told Your Highness what I feared might happen here concerning *the peace between France and England*, which has certainly been much *advanced* and is still *pending*. … *in the state affairs are in*, *if everything changes greatly here*, there being nothing *settled for the government*, *Parliament and the Protector being strongly opposed*; although *I do not doubt that the Protector will remain master, since I know that he is master of the Army at present*, which had *opposed the Protector being hereditary* and did not want him to have *absolute authority*; but I believe that little by little he will make it *change its mind*, by showing it that if *Parliament is master, it will disband the Army*, and would then want to know why the Army broke up the last two *Parliaments* …, which is a *capital* crime, a matter of *life* and death. These reasons *will assuredly bring back the part of the Army that had separated from him*. These uncertainties mean that *the Spanish ambassador* does not want to *hurry to treat* …, and that *he must not treat until Parliament is dissolved*, which will not happen until the 19th of {March}, *for it is being prolonged by a month*. What he fears is that *the King of Spain* … or that *peace is made with France*; *the Spanish ambassador* is convinced it will not happen. It is true that people think that *the fleet that has gone into the Mediterranean* has some {great design}; the rumour is common that if *it meets Monsieur de Guise it will attack him; but I have been told that it has a design on the Îles d'Hyères, for they badly want a port on that sea*. We shall know soon. Yesterday I saw *the Protector* to *compliment him on behalf of Your Highness on his fall and his recovery* … He paid me every compliment *for Your Highness* and said *a thousand fine things about what Your Highness did at Arras, and that that action had put more fear into the heart* of your *enemies than if they had lost a battle*. He ended by asking me to tell *Your Highness* …

# 6. What the letter adds

- **The Army and the succession.** Birch's gloss gives this passage only in fragments. The reading shows Barrière reporting that the Army had opposed the Protectorate being hereditary ("successif") and absolute, and that Cromwell would win it back by warning it that a sovereign Parliament would disband it and call to account the men who broke the last two Parliaments.
- **The Spanish ambassador's delay.** Cárdenas would not treat until the Parliament was dissolved, and the reading has Barrière expecting it to sit a month longer than due. The month read {MARS} is probable only; the Parliament was in fact dissolved on 22 January 1655.
- **Blake and Guise.** The unglossed lines P18–P20 report the rumour that Blake's fleet, sent into the Mediterranean in the autumn of 1654, would attack the Duke of Guise's expedition (which left Toulon for Naples in October 1654) if it met it, and Barrière's own information that the English wanted a Mediterranean port and had a design on the Îles d'Hyères off Toulon. I have not yet checked this against the naval record.
- **Cromwell's fall.** "Sur sa cheute et sur sa guérison" is Cromwell's coach accident in Hyde Park on 29 September 1654; "ce que V.A. avoit faict à Arras" is Condé's conduct of the retreat from Arras in August 1654.
- **The key.** The 1655 nomenclator of f. 108 was already in use in November 1654. That bears on the other undeciphered letters of the series (BL Add MS 4200 ff. 96–107).

# 7. Limits

- One reader, from the 1742 print only. Birch's marks are disturbed in places, above all in the first line; six readings depend on a changed mark, and each is listed in `corrections.tsv`.
- The A–B word section of the key is hidden in the binding. The circumflex words read here (*beaucoup, avec, avoit, action, au* and others) rest on the gloss or the sense, not on the key sheet.
- The 11 unread groups are in P2 (6), P3 (1), P9 (2) and P25 (2). P2 is unglossed.
- Some readings of glossed passages, and the status of their groups, depend on how I matched Birch's gloss to the groups; the gloss is itself faulty in places (P14, P23).
- Condé's received copy at Chantilly, its 1895 transcript (BL Add MS 35252) and the original in Rawlinson A. 20 have not been seen.

# 8. Counts

All from `check.py`:

| | groups | read | probable | unread |
|---|---|---|---|---|
| whole letter | 399 | 355 (89.0%) | 33 (8.3%) | 11 (2.8%) |
| lines with no gloss (P1, P2, P18, P19, P20) | 83 | 64 (77.1%) | 13 (15.7%) | 6 (7.2%) |
| lines with a gloss (20 lines) | 316 | 291 (92.1%) | 20 (6.3%) | 5 (1.6%) |

Mark corrections listed: 6. Key rows: 556.

# 9. Data

The data folder (CC BY 4.0) holds `transcription.txt` (the cipher lines with their marks), `status.tsv` (one status per group, with the reading of each line), `key.tsv` (the key), `glossed_lines.txt`, `corrections.tsv`, `decode.py` and its output `decode_output.txt`, `check.py` and its output, and `DATA_README.md`.

# Acknowledgements

Satoshi Tomokiyo identified the cipher of Add MS 4200 f. 108 with the Condé–Barrière correspondence. The DECODE database (Uppsala University) gave access to the photographs of the key, and the British Library holds the manuscript. The Internet Archive holds the page images of Birch's edition.

# References

- Birch, Thomas (ed.). *A Collection of the State Papers of John Thurloe, Esq.* Vol. ii. London: Fletcher Gyles, 1742, pp. 696, 721–722. Internet Archive, `collectionofstat02thur`; British History Online, *Thurloe State Papers* vol. 2, pp. 718–733.
- British Library, Add MS 4200, f. 108 (key) and ff. 96–107 (letters); Add MS 35252 (transcripts of Barrière's despatches from Chantilly, 1895).
- DECODE: The Automatic Decoding of Historical Manuscripts, records 8405 and 8406. https://de-crypt.org.
- Gardiner, S. R. *History of the Commonwealth and Protectorate, 1649–1656*. New ed., vols. iii–iv. London: Longmans, 1903.
- Tomokiyo, Satoshi. *Cryptiana*: page on the ciphers of Louis XIV's time (https://cryptiana.web.fc2.com/code/louisxiv0.htm) and "Two Syllabic Challenges (1653, 1654)" (https://cryptiana.blogspot.com/2024/09/two-syllabic-challenges-1653-1654.html).
- NoAutopilot. *cipher-lab* (GitHub), entry `thurloe-barriere-1654`, 25 September 2026.
- Bourdeau, D., and contributors. *CypherSolver* (GitHub, dbourdeau/cyphersolver), catalogue entry 351 (Barrière–Condé intercepts, R8395 and R8398).
