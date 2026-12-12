# Brussels, AGR SEG 2559: Marqués de los Balbases (Nijmegen) to Fuenmayor, 1677 to 1678 (DECODE R985 to R998)

Unpublished working material. Nothing here has been posted or sent anywhere.

## Who did what

- The key (a Spanish syllable code with word codes) was rebuilt first by the public Cyphersolver project on 19 Sept 2026,
  from the ten letters of this bundle that carry a contemporary decipherment in the margin (its files are copied, unedited,
  in prior-art-cyphersolver/). That project listed R992, R996, R997 and R998 as "decoded, not read" (its own figure:
  0.13 to 0.41 of each letter clean). DECODE lists the four as "Non-decrypted".
- New here (11 Dec 2026): the four letters are read from the DECODE scans, almost in full.
  1. The cipher text was transcribed again from the scans (tokens/R99x.txt). The public machine transcription had
     systematic misreadings: the scribe's 4 is a closed loop and was read as 8 or 9; 27 as 77; 21 as 71; "is" as 15;
     the long-s sign as 63; the looped o-sign as a paragraph sign.
  2. About 45 key values were added or corrected (key_added_here.tsv, each with its basis). The main ones: 15 = u/v,
     35 = x, 13 = e, the small looped o-sign (o, turning the previous vowel into o), "as" = z, "uf" alone = Inglaterra,
     bof = guerra, 163 = razon (the public key had Suecia), 134 = paz, 116 = carta, 105 = Brandemburg, on = Elector,
     114 = Christianissimo, 185 = tambien, 187 = tiempo, is = por, en = embaxad-.

## Result per letter (counts from scripts/fm_decode.py on my token files, after the second pass)

| Record | Date | Groups | Unread | Probable from sense and code family only | Doubtful figures | Result |
|---|---|---|---|---|---|---|
| R992 | 19 Sept 1677 | 454 | one small sign | fol = ocasion; 150 = null; the two groups under the archive stamp = 76 55 "en la" (third look, 11 Dec 19:25 UTC) | 12 | read; the two groups under the stamp are probable only |
| R996 | 1 Mar 1678 | 938 | code word fis with the group after it | 161 = resolucion; "contra Holandeses" = ul + struck 2 + ses (third look, 11 Dec 19:30 UTC) | 9 | read but for 1 spot |
| R997 | 8 Mar 1678 | 490 | code word fos (ningun or otro) | none | 6 | read but for 1 code word; "en lo mu" is a clerk's slip |
| R998 | 22 Mar 1678 | 501 | none | the e-group = Dios | 5 | read in full; 1 code word rests on the sense |

2,383 groups in all. Four spots unread, four values probable only, 29 figures still marked doubtful (none changes a word
except where a reading file says so).

## Improvement pass (11 Dec 2026, 06:20 to 06:50 UTC)

1. Second pass of the transcription against the scans: every cipher line of the four letters compared again figure by
   figure at 3x to 4x (work/second_pass.md). Same reader as the first pass, so this is a re-check, not an independent second
   reader. Seven figures changed in all; three words settled: "sobre" in R992 and R998 (184 with the closed 4; "189" is not a
   separate group), "en lo qual" in R992, and "(por nuestra desgracia)" as a bracket between two strokes in R992.
2. Key check on the ten letters that carry a contemporary margin (scripts/margin_check.py, output work/margin_check.txt):
   5,762 cipher groups against 10,009 margin letters. The public key alone leaves 183 groups without a value and matches
   83.5% of the margin letters; the public key with my corrections leaves 104 and matches 87.6% (run of 06:53 UTC, after
   six more margin values were added: fun obispo, 168 S.M., 121 congreso, 139 = 134 paz, 149 quanto, dal much). Every one
   of the ten letters improves (R985 0.829 to 0.900; R986 0.698 to 0.709; R987 0.795 to 0.871; R988 0.804 to 0.834;
   R989 0.830 to 0.876; R990 0.782 to 0.839; R991 0.831 to 0.889; R993 0.837 to 0.888; R994 0.892 to 0.918; R995 0.869 to
   0.906). The figures are bounded by the public machine transcription of those ten letters, which I did not re-read from
   the scans, and by the margins being abbreviated.
3. Open code words looked up in the margined letters (scripts/ctx.py): 189 aligns with "sobre" in R993 and R995; 150 has no
   word in the margin of R988 (seen on the scan), so it is probably a null; dus = materia holds in three margins; fol, fis,
   fos, 161 and the e-group occur only in the four letters without margins, so no margin can prove them. The families
   they belong to are now better founded: three f- codes are given by margins and all are N or O words (fe nuestr,
   fon orden, fun obispo, the last seen on the scan of R990), which supports fol = ocasion and limits fos to a word like
   ningun or otro; 161 lies between 159 respuesta and 163 razon.
4. The public project's files were fetched again at 06:22 UTC: identical to my copy, so no change to these four on its side.
5. Comparison with the public machine transcription (scripts/diff_public.py): my transcription differs from it in 243 of the
   2,383 groups (R992 49, R996 78, R997 50, R998 66); in each case my figure is the one seen on the scan and the one that
   gives a word.
6. Search for an earlier reading: nine web searches in Spanish and English (Balbases, Fuenmayor, Nimega, cifra, the archive
   signature, and three phrases from the readings) turned up no edition, article or post that gives these four letters in
   clear. One unopened lead: volume 67 of the Coleccion de documentos ineditos para la historia de Espana came up for the
   period; as far as I know it holds other papers of 1677 to 1678, not this correspondence, but I did not open it. That is not proof that none
   exists: a clear copy or the office draft may lie in Simancas or in a printed correspondence I could not find.

## Checks

- One key reads all four letters and still reads the ten margined letters, better than the public key alone (counts above).
- Values proven on contemporary margins: 163 razon (R986), uf = Inglaterra and bof = guerra (R995), uf = Inglaterra and
  ul = Holanda (R994), 184/189 = sobre (R993, R995), 182 siempre and 100 alguna (R985).
- Dates fit: R998 (22 Mar 1678) says "quando sobre la perdida de Gante estamos temiendo la de Ipre" (Ghent fell 12 Mar,
  Ypres 25 Mar 1678, from my own knowledge, not looked up). R992 speaks of the Bremen assembly, the Altena conference and
  the Verden meeting to divide the conquests.
- NOT done: no independent second reader has checked the transcription; no comparison with a printed edition (none found);
  the open words listed in each reading file are left open, not forced.

## Files

- reading/R992.md, R996.md, R997.md, R998.md: the Spanish readings, a short English summary of each, open spots and checks.
- tokens/: my transcription of the cipher groups, line by line as on the scans ("?" marks a doubtful figure).
- key_added_here.tsv: values added to or changed in the public key, with the basis for each.
- scripts/fm_decode.py: decoder (public key.json plus my overlay). Run: python3 -I scripts/fm_decode.py tokens/R998.txt
- scripts/margin_check.py, scripts/ctx.py: the check on the ten margined letters and the token-in-context lookup.
- work/second_pass.md: notes of the second pass, line by line; work/margin_check.txt: output of the margin check;
  work/R99x_dec.txt: decoder output per letter.
- images/: my screenshot crops of the DECODE scans (reading aid only).
- prior-art-cyphersolver/: the public project's key, notes, transcriptions and readings, as fetched (someone else's work).

