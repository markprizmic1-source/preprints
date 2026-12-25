---
title: "DRAFT. \"Rien qu'il n'aye nouvelles de l'armée navale\": a partial reading of Barrière's cipher letter to the Prince of Condé, London, 6 July 1655 (BL Add MS 4200 f. 102; DECODE R8399)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Draft, 24 December 2026 (not deposited; partial reading)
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

British Library Add MS 4200 f. 102 (DECODE record 8399) is a contemporary copy, in an English hand, of a letter in French from Barrière, the Prince of Condé's agent in London, dated 6 July 1655. It is partly in clear and partly in the Condé–Barrière nomenclator of 1655, whose key is on f. 108 of the same volume. With that key, **52 of its 83 cipher groups are read (62.7%), 20 are probable (24.1%) and 11 unread (13.3%)**. The readable parts say that the Protector had promised to send something "cette semaine", that "il fait toutes choses avec tant de longueur que l'on ne voit jamais" the end of them, that the peace with France "est au mesme estat", and that Barrière believed Cromwell "ne resouldra rien qu'il n'aye nouvelles de l'armée navale". Most of what is unread uses the A–B word section of the key, which is hidden in the binding.

**This is a draft.** The reading is partial, and the letter as Condé received it (Chantilly; transcribed in BL Add MS 35252) has not been seen.

# 1. The document

BL Add MS 4200 f. 102, one page; DECODE record 8399 (one image). Dated 6 July 1655 in the copy. The cipher is numbers with marks over them, as in Barrière's printed letter of 20 November 1654 (Birch, *Thurloe State Papers* ii, pp. 721–722). No image is reproduced here.

# 2. Earlier work

- S. Tomokiyo (cryptiana) identified the key on f. 108 with this correspondence and read the first words of this letter ("M. le Protecteur a a-s-[seur]-e").
- CypherSolver lists two other letters of the series (ff. 98 and 101) as open and has no entry for f. 102. No reading was found on 24 December 2026 in CypherSolver (fresh clone 10198021f; issues and pull requests for *R8399*, *Barriere*, *Add MS 4200*), in cipher-lab (4fdb3234c), in J. Frąckiewicz's repository (e73ef63), on Zenodo, or on the web.
- **What I have not seen.** Condé's received copy at Chantilly and its 1895 transcript, BL Add MS 35252. Gardiner's *History of the Commonwealth and Protectorate* quotes Barrière's despatches of 1655 from those transcripts, but not this one.

# 3. The key

As for the 1654 letter (`key.tsv`; S. Tomokiyo's identification). A second look at the key sheets for this letter showed that *qua, quand, quantité, qualité, quartier* (95–99) carry the grave mark, that grave 25–29 are nulls (the "Nuls" list on R8406), that the bar is sometimes written double, and that dot 73–78 are probably nulls. Cell acute 57 is unreadable.

# 4. The reading

Cipher in capitals, clear text in lower case, {braces} probable, [?] unread.

> LE PROTECTEUR A ASSEURÉ qu'il envoyeroit cette semaine {L'ARGENT} QU'IL {DOUBTE} [? ?] {VOSTRE} [?] à ces gens {DES LE-ES} [? ?] {MAIS} IL {FA[IT]} TOUTES CHOSES AVEC TANT DE LONGUE[UR] QUE L'ON NE VOIT JAMAIS {LOING} [?]. {D'UN} [?] IL DICT QUE TRÈS ASSEURÉMENT IL VEUT FAIRE [?]; il a eu mal assez bon {QUANTITÉ D'} POUR [?] LA PAIX. DE FRANCE EST AU MESME ESTAT. & pour moy je crois qu'il ne resouldra RIEN QU'IL {N'AYE} [?] [?] NOUVELLES {DE} L'ARMÉE NAVALE.

The last sentence fits the summer of 1655, when news of the Western Design (Penn and Venables' expedition to Hispaniola) was awaited in London. I have not yet checked this against the record.

# 5. Limits

- One reader, one photograph of a copy. Several marks are doubtful; one (a *t*-shaped mark over 22) is not in the key.
- Five circumflex word groups (15, 13, 99 twice, and 35 if it is not the letter D) need the hidden A–B word column.
- Bare 8 is counted as a probable null (bare 6-8 in the Nuls column of R8406); bare 4, bar 2 and acute 57 are unread.

# 6. Counts

From `check.py`: 83 cipher groups; 52 read (62.7%), 20 probable (24.1%), 11 unread (13.3%); read or probable 72 (86.7%).

# 7. Data

`transcription.txt`, `status.tsv`, `key.tsv`, `decode.py` and `decode_output.txt`, `check.py` and `check_output.txt`, `DATA_README.md` (CC BY 4.0).

# Acknowledgements

Satoshi Tomokiyo identified the key and read the first words. DECODE (Uppsala University) gave access to the photographs; the British Library holds the manuscript.

# References

- British Library, Add MS 4200, ff. 102 and 108; Add MS 35252.
- DECODE, records 8399, 8405, 8406. https://de-crypt.org.
- Birch, Thomas (ed.). *A Collection of the State Papers of John Thurloe*, vol. ii. London, 1742.
- Gardiner, S. R. *History of the Commonwealth and Protectorate*, new ed., vols. iii–iv. London, 1903.
- Tomokiyo, Satoshi. *Cryptiana*, https://cryptiana.web.fc2.com/code/louisxiv0.htm.
