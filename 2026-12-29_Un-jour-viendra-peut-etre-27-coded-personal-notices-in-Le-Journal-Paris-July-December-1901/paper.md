---
title: "\"Un jour viendra peut-être\": 27 coded personal notices in *Le Journal* (Paris), July to December 1901, read from the machine-scanned text"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v2, 29 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
header-includes: |
  \usepackage{xurl}
  \sloppy
---

# Abstract

The Paris daily *Le Journal* printed private messages in its "Petite correspondance" column, many of them in simple ciphers. This paper gives readings of 27 coded notices from the second half of 1901 that I have not found in any earlier list. In each of them at least 90% of the coded words are read: 686 of 701 words in all (97.9%).

**The readings come from the machine-scanned text of the newspaper, not from the page images, except no. 12.** That text has many errors. Applying each key to it with no repair at all gives 556 of the 701 words letter for letter (79.3%). The other 130 words read rest on a repair of the scan text, chosen from the key, the sense, and other notices by the same writer. The data file lists every one of them. No. 12 was checked on the page image for this version. A check of the other 26 is planned, and single words may change.

The keys are simple: fixed shifts, a reversed alphabet, words or whole notices written backwards, a shift combined with reversed words, and one system in which only the vowels are exchanged. The best notices are three by "Rino", who tells his Louise that he hid in the carriage so that nobody would see him weeping, and a week later gives her the address of "our little nest".

# 1. Source

The text is that of the dataset PleIAs/French-PD-Newspapers (Hugging Face), revision b1ce8d9, the same set that CypherSolver used. It holds 359 issue texts of *Le Journal* for 1901, some of them duplicates. A program marked lines whose letters turn into French under a simple key and which are in no published list. The notices here come from that list, except no. 17, which was found while checking no. 16.

Each notice is identified by the Gallica identifier of its issue (add it to https://gallica.bnf.fr/ark:/12148/ to open the issue) and by its position in the text. No newspaper images are reproduced.

# 2. Earlier work

- **CypherSolver** (D. Bourdeau and contributors), folder research/ audit_2026-12-13_french_shifts, 13 December 2026, checked at commit b493608. It lists 263 *Le Journal* notices of 1901 with machine-shifted text and publishes several harder keys. The position of each notice here was compared with every listed passage of the same issue, in all its tables: none falls inside one. No. 10248 there (A. L. 26, 27 October) is probably by the writer of no. 15 here.
- **Bryce Adams** (with Gemini), CypherSolver issues #4886, #4918, #4932, #4971, #4972, #5003 and #5004, 29 December 2026, read many series from *Le Journal*. **One of the 27 notices is there too: no. 12 (Z. V. 52., 22 September), in #5004,** posted at 12:43 UTC that day, after version 1 of this paper (12:04 UTC) and made independently of it. He read it from the page image, and his text is better than mine was: "avant", "Lim[oges]", "où" and the name Jeanne are his, and I have checked them on the page. The other 26 are not in his lists. **He published first the keys of two writers met here:** A. C. X. Z. (a shift of 3, notice of 13 September 1901) and A. R. L. (a shift of 1, notice of 16 December 1901). They are credited to him. CypherSolver holds these papers for him in its catalogue until 12 January 2027.
- **Malcolm Werchota** published 60 "D. 11." notices of 1899–1902 on 22 December 2026 (github.com/werchota-ai/discoveries, commit 801eb0c). The D. 11. notice here (no. 14, 2 November 1901) is not among them; the series and its key are his before they are mine.
- **Mark V. Prizmic**, the coded notices of 1900 (Zenodo 10.5281/zenodo.25751125) and of 1902 (10.5281/zenodo.25751122). Z. V. 52's reversed alphabet and the "Nice" key (a shift of 2 with reversed words) are used in those papers for the same signatures.
- **Other searches**, 29 December 2026, 11:15 to 11:50 UTC: Zenodo (28 queries, by topic, signature and solver), the AI Decipherment Register (full file), seven solvers' repositories, and two web searches. Nothing was found on these notices. GitHub-wide code search was not available to me on this occasion. Zenodo 25693905 (L.-M. Lorin, transcriptions of small advertisements in the French press, 1878–1904) is under embargo until 14 February 2027 and could not be compared.

# 3. Method and scoring

**Keys.** For each notice the following were tried: every fixed shift in the alphabets of 26 letters and of 25 (without W), forwards and back; the reversed alphabet; each word backwards; the whole notice backwards; and a shift with reversal.

**Coded words.** Only coded words are counted. Plain abbreviated words are given in the readings but do not count. The table column `coded_words_read` holds every coded word in plain form, with "_" for one not read.

**Repairs.** The scan confuses c, e and o; i, l and j; n and u; b and h; f, t and r; x and w, and often prints f as i. `check.py` applies each key to the *uncorrected* scan text and lists every word that does not come out letter for letter. Those words are repairs.

**Second reading.** All 27 were read a second time, blind to the first reading. The keys agreed in every case. The second reading corrected the limits or signature of several notices, the reading order of one, and several words. Where the two still differ, the note says so or the word is left unread.

**Square brackets** complete abbreviations. They are proposals, as are question marks inside them.

# 4. The keys

| Key | Notices |
|---|---|
| Shift of 1, alphabet without W | A. R. L. / R. L. / H. L. (22, 24, 26, 27), A. L. (15), D. 11. (14), Nid (18) |
| Shift of 1 and each word backwards | O. O. O. (4) |
| Shift of 2, 26 letters | H. (2, 7) |
| Shift of 2, alphabet without W, and each word backwards | Nice (19, 23, 25) |
| Shift of 3, 26 letters | A. C. X. Z. (9) |
| Shift of 1 the other way (plain *a* printed *z*) | L. O. 64. (10) |
| Reversed alphabet | Z. V. 52. (12) |
| Vowels only: *a* and *u* exchanged, *e* and *o* exchanged, *i* written 3 | 27. 28. (6) |
| Each word, or some words, backwards | Hugh. 20. (3), M. 27. (8), Jean (11), Rino (13, 16, 17) |
| Whole notice, or its coded end, backwards | 61. (1), Numide (5), T. 4. L. (20, 21) |

**27. 28.** This writer changes only the vowels. Seven more of his notices, from 10 July to 30 August, open with the same key; that of 26 July reads "Pl[us] qu[e] jam[ais] j[e] pens[e] à t[oi], m[on] ch[er] am[our] … j[e] t'ad[ore]" (printed "Pl.qa.jum.j.pons.u.t.m.ch.um … j.tud").

**The writer B.** Notices 22, 24, 26 and 27 are addressed to A. R. L. (the scan often loses a letter) and close with a number and "B." The number is the day of writing: 13, 25, 28 and 30 December, each printed a day or two later.

**Z. V. 52.** Dun, "Gue" and "Bou" are places in the Creuse (Dun, Guéret, and Bourganeuf or Boussac). On 4 December (bpt6k7624271d) the same writer sets out by the 7 o'clock train on Thursday ("qvfwr" = *jeudi*) and plans to arrive "ensemble à Orn", which the same alphabet turns into *Lim*, Limoges.

# 5. The readings

**1. 4 July, 61.** (bpt6k7624118p). Key: whole notice backwards. Coded words read: 4 of 4; exact from the scan text: 4.

> Infâme calomnie ; espère réconciliation.

Infamous slander; I hope for a reconciliation. *Note:* The same text was printed on 28 June 1901.

**2. 6 July, H.** (bpt6k7624120r). Key: shift 2, 26 letters. Coded words read: 5 of 5; exact from the scan text: 5.

> Dim[anche] gare Sen[…], 8 h. 40. Repartirai 9 h. 49. Album.

Sunday, Sen… station, 8.40. I leave again at 9.49. Album. *Note:* "Sen" is a place cut short (Sens?). "Album" also closes his notice of 29 June: a name or a password.

**3. 9 July, Hugh. 20.** (bpt6k76241230). Key: each word backwards. Coded words read: 22 of 24; exact from the scan text: 19.

> V[otre] mère ne recev[an]t rien de Mme F. au [suj[et] ?] du petit envoi, flaire qq. chose et m'a question[né] ; je n'ai rien dit mais [… ?] de mon embar[ras]. Que faire ? Je t'aime.

Your mother, getting nothing from Mme F. about the little parcel, smells something and questioned me. I said nothing, but … my embarrassment. What to do? I love you. *Note:* Not settled: sji, jit.

**4. 26 July, O. O. O.** (bpt6k7624140h). Key: shift 1, 25 letters, and each word backwards. Coded words read: 24 of 24; exact from the scan text: 21.

> Que te di[re] en ce jour q[ui] va être ta fête, sinon q[ue] je t'aime, t'adore, q[ue] voud[rais] t[o]n bonheur, q[ue] te le souh[aite] ardem[men]t, q[ue] voud[rais] te le dire de tt près, douc[e]m[en]t, t'enveloppant d'amour, ds le meil[leur] et pl[us] ardent baiser. Bonne fête donc, ma bien-aimée. El[le] se passera s[an]s moi, hélas ! mais oublie pas q[ue] à toi suis p[ou]r la vie, et sois heureuse ! Baisers, tendres caresses.

What can I tell you on this day that will be your name-day, except that I love you, adore you, want your happiness; that I would like to say it to you from very near, gently, wrapping you in love, in the best and most ardent kiss. Happy name-day, my beloved. It will pass without me, alas! But do not forget that I am yours for life, and be happy! Kisses, tender caresses.

**5. 28 July, Numide.** (bpt6k7624142b). Key: end of the notice backwards. Coded words read: 11 of 11; exact from the scan text: 10.

> V[ais] b[ien], et toi ? Gr[ande] chal[eur], un p[eu] fatig[ué]. Aurai congé un mois, espère te voir, je bais[e] ta bouche.

I am well, and you? Great heat, a little tired. I shall have a month's leave, hope to see you, I kiss your mouth. *Note:* The scan text has "humide".

**6. 2 August, 27. 28.** (bpt6k7624147d). Key: vowels exchanged: a and u, e and o; i written 3. Coded words read: 8 of 8; exact from the scan text: 8.

> Qu[e] j[e] souf[fre] d[e] vivr[e] sans nouv[elles] d[e] t[oi]. J[e] t'ad[ore] à l[a] fol[ie].

How I suffer from living without news of you. I adore you madly. *Note:* Seven more notices of this writer, 10 July to 30 August, open with the same key.

**7. 4 August, H.** (bpt6k76241497). Key: shift 2, 26 letters. Coded words read: 9 of 10; exact from the scan text: 8.

> Avez ch[ez…] let[tre] tr[ès] urgente au sujet Phj[…]. Tendr[es] am[itiés].

There is a very urgent letter for you at … about Phj…. Tender regards. *Note:* "Phj" is as the key gives it, a name not identified.

**8. 15 August, M. 27.** (bpt6k76241608). Key: some words backwards. Coded words read: 2 of 2; exact from the scan text: 2.

> Env[oie] m[es] pl[us] af[fectueux] souh[aits] d[e] fête av[ec] mil[le] amitiés. Es touj[ours] m[on] idole. Cœur t[out] à t[oi].

I send my most affectionate name-day wishes with a thousand regards. You are still my idol. My heart is all yours.

**9. 24 August, A. C. X. Z.** (bpt6k76241690). Key: shift 3, 26 letters. Coded words read: 8 of 8; exact from the scan text: 8.

> J[e] quit[te] P[aris]. Je t'aime, m[ais] t[e] désire pl[us] q[ue] j[e] n[e] t'ai jam[ais] aim[ée] et désir[ée]. J[e] rêv[e] d[e] 765, 3 à 8, d[e] ton amant q[ui] t'adore et pense à t[oi] s[ans] ces[se].

I am leaving Paris. I love you, but want you more than I have ever loved and wanted you. I dream of 765, 3 to 8, of your lover who adores you and thinks of you without cease. *Note:* 765 and "3 à 8" are printed so.

**10. 30 August, L. O. 64.** (bpt6k7624175q). Key: shift 1 the other way (plain a is printed z). Coded words read: 7 of 7; exact from the scan text: 5.

> Arriverai 9 sept., Anvers 2 h. 16 soir, gare central[e]. Let[tre] post[e] restant[e]. Fol[le] joie pens[er] à réunion.

I arrive on 9 September, Antwerp 2.16 pm, central station. Letter poste restante. Mad joy at the thought of our meeting. *Note:* "restant" supposes two letters swapped in "dqrszms"; the second reader left "post restant" open.

**11. 18 September, Jean.** (bpt6k76241942). Key: some words backwards. Coded words read: 9 of 9; exact from the scan text: 7.

> Ai soif terr[i]ble v[ou]s v[oir]. Peux p[as] venir, gros rhume. J[e] sors p[a]s. V. e. recont. de tt. Rassurez v. aup[rès] pr. tt. V. a. fid[è]l[emen]t attaché. Tendres pr. 2.

I have a terrible thirst to see you. Cannot come, bad cold, I am not going out. … Reassure … Faithfully attached. Tender …. *Note:* The plain abbreviations are only partly expanded.

**12. 22 September, Z. V. 52.** (bpt6k7624198q, p. 6). Key: reversed alphabet, 26 letters. Coded words read: 23 of 23; exact from the scan text: 14.

> B[onne] chè[re] Jean[ne]. Irai à Bou[…] avant Lim[oges]. Serai mardi ou mercredi à Gué[ret], où peux écrire. Suis à Dun. Mille bai[sers] fous.

Good dear Jeanne. I shall go to Bou… before Limoges. I shall be at Guéret Tuesday or Wednesday, where you can write. I am at Dun. A thousand mad kisses. *Note:* The page has "Y. Xsv. Qvzm. Rizr z Ylf. zezmg. Orn. hvizr Nziwr lf Nvixivwr z Tlv. lf kvfc vxirv hfrh z wfm Nroov gzr. ulfh." Three words are misprinted: Tlv (for Tfv, Gué), vxirv (for vxirev, écrire) and gzr (for yzr, bai). B. Adams reads it too (section 2); he gives the name in full from a notice of 4 August 1900, "Bien chère Jeanne", and takes Bou as Bourges. Dun, Guéret, Bourganeuf and Boussac are all in the Creuse. Version 1 had "Jean", "tu peux", and one word unread.

**13. 26 October, Rino.** (bpt6k76242329). Key: each word backwards. Coded words read: 95 of 96; exact from the scan text: 75.

> Sais-tu ce que je souffre loin de toi ? Ma vie devient une torture. Je t'aime comme jamais femme ne fut aimée, je voudrais te tenir dans mes bras et toucher de mes lèvres partout sur ton corps adoré. Hier, quand il a fallu te quitter sans embrasser une dernière […], je me suis caché dans la voiture pour qu'on ne voit pas que je pleurais. Aimes-moi, ma Louise. Un jour viendra peut-être où nous pourrons nous appartenir à jamais. Je t'embrasse où tu sais, longuement, comme hier. Pense à moi. À bientôt.

Do you know what I suffer far from you? My life is becoming a torture. I love you as no woman was ever loved. I would hold you in my arms and touch with my lips your whole adored body. Yesterday, when I had to leave you without a last kiss, I hid in the carriage so that nobody would see me weeping. Love me, my Louise. A day may come when we can belong to each other for ever. I kiss you where you know, long, like yesterday. Think of me. See you soon.

**14. 2 November, D. 11.** (bpt6k76242396). Key: shift 1, 25 letters. Coded words read: 33 of 33; exact from the scan text: 26.

> Petite poulette de ton cœur, je crois aller pour te voir jeudi et vendredi, mais ne serai pas seul sans doute. Tu liras J[ournal] de mercredi où je préciserai. Je t'aime, petite femme. 31.

Little hen of your heart, I expect to come to see you Thursday and Friday, but probably not alone. Read Wednesday's Journal, where I will say exactly. I love you, little wife. 31. *Note:* The D. 11. series was first read by M. Werchota.

**15. 2 November, A. L. (26 ?), signed B.** (bpt6k76242396). Key: shift 1, 25 letters. Coded words read: 74 of 78; exact from the scan text: 60.

> On répond même à un étranger. Suis-je donc dev[enu] moins q[ue] ça p[ou]r v[ou]s, p[ou]r n'av[oir] p[as rép[ondu] ?] à ma note de dim[anche] dern[ier] ? V[ou]s n'av[ez] cep[endant] rien à craind[re] ; mon cœur, quoique [brisé ?], est resté [… ?] pareil p[ou]r essaye[r] de troubler vot[re] bonh[eur] conjugal. Si not[re] anc[ien] ch[ez] n[ou]s v[ou]s rappelle trop des [sou[venirs] ?] q[ue] v[ou]s voul[ez] effacer, fixez au moins un aut[re] rendez-v[ou]s, car j'ai à v[ou]s f[aire] une communicat[ion].

People answer even a stranger. Have I become less than that to you, that you have not answered my note of last Sunday? Yet you have nothing to fear; my heart, though broken(?), is … not such as to try to trouble your married happiness. If our old place reminds you too much of memories you want to wipe out, name at least another meeting, for I have something to tell you. *Note:* Many repairs of the scan text. The note of "last Sunday" is probably A. L. 26 of 27 October (CypherSolver 10248).

**16. 2 November, Rino.** (bpt6k76242396). Key: each word backwards. Coded words read: 56 of 57; exact from the scan text: 45.

> Enfin vais-je te revoir, mon adorée. Je suis fou de joie. Dis-moi que tu viendras très souvent, tous les jours, dans notre petit nid : 36, rue du Colisée, de suite. La clé sera [sur ?] la porte. Je serai là à partir de 2 h. Viens mardi après notre déjeuner. Je pense à toi chaque instant de ma vie.

At last I shall see you again, my adored one. I am mad with joy. Tell me you will come very often, every day, to our little nest: 36 rue du Colisée, at once. The key will be on(?) the door. I shall be there from 2 o'clock. Come on Tuesday after our lunch. I think of you every moment of my life.

**17. 3 November, Rino.** (bpt6k7624240v). Key: some words backwards. Coded words read: 9 of 9; exact from the scan text: 7.

> 36, r[ue] d[u] Colisée, au rez-de-chaussée, la porte à droite. À mardi.

36 rue du Colisée, ground floor, the door on the right. Until Tuesday. *Note:* Not on any list; found while checking the notice of 2 November.

**18. 10 November, Nid.** (bpt6k7624247r). Key: shift 1, 25 letters. Coded words read: 9 of 9; exact from the scan text: 8.

> Je [t']aime, je suis triste, je ne sais rien.

I love you, I am sad, I know nothing.

**19. 10 November, Nice.** (bpt6k7624247r). Key: shift 2, 25 letters, and each word backwards. Coded words read: 3 of 3; exact from the scan text: 3.

> M. b. … t[u] as guéri m[on] cœ[ur] […] gentil maint[enant], q[ue] t[a] b[onne] tend[resse] m'a remis. […]

You have healed my heart … nice now that your good tenderness has restored me. *Note:* Three coded words. The scan text has "Vice". The words "Chalet. Ne puis être gare avant 11 h." that follow are another writer's notice.

**20. 17 November, T. 4. L.** (bpt6k7624254w). Key: whole notice backwards. Coded words read: 17 of 17; exact from the scan text: 16.

> Votre image toujours présente et votre souvenir toujours cher. Vous expliquerai dès retour extension du mot censuré.

Your image always present and your memory always dear. On my return I will explain to you the full form of the censored word.

**21. 29 November, T. 4. L.** (bpt6k76242663). Key: whole notice backwards. Coded words read: 15 of 15; exact from the scan text: 10.

> D'un pays où je retrouve des souvenirs bien doux, vous envoie car[esses] tend[res], bais[ers] affect[ueux].

From a country where I find very sweet memories again I send you tender caresses, affectionate kisses.

**22. 14 December, A. R. L.** (bpt6k7624281s). Key: shift 1, 25 letters. Coded words read: 34 of 35; exact from the scan text: 21.

> Pardonnez-moi, ou plutôt excusez-moi, si je vous fausse compagnie. Nos séances musicales ne me disant rien pour l'instant, [je ?] renvoie à une époque indéterminée le plaisir de chanter un duo en votre compagnie. — 13.

Forgive me, or rather excuse me, if I desert you. As our musical sessions do not tempt me at the moment, I put off to an unknown date the pleasure of singing a duet with you. *Note:* The writer B., who numbers his notices by the day of writing. B. Adams published his notice of 16 December and the key.

**23. 22 December, Nice.** (bpt6k76242893). Key: shift 2, 25 letters, and each word backwards. Coded words read: 5 of 5; exact from the scan text: 4.

> Esp[ère] b[on] voy[age]. Dois êt[re] cont[ente]. Moi s[uis] tt triste [de] t[on] dép[art]. Ai envie d[e] partir aus[si] qq. j[ours]. Voul[ais] part[ir] c[e] mat[in] p[our] voyag[er] av[ec] t[oi]. Pas eu moy[en] ! Vais v[oir] méd[ecin] auj[ourd'hui]. T'écr[irai] Nancy. Don[ne] vite b[onnes] nouv[elles]. T. B.

I hope you had a good journey. You must be glad. I am quite sad at your leaving. I too want to go away for a few days. I wanted to leave this morning to travel with you. No way! I see the doctor today. I will write to you at Nancy. Send good news quickly.

**24. 27 December, A. R. L.** (bpt6k7624294d). Key: shift 1, 25 letters. Coded words read: 62 of 64; exact from the scan text: 52.

> Ma pensée t'a suivie pas à pas toute la nuit, même vers 3 heures. Ai le bon parfum d'[…] de ces 3 violettes qui ne me quittent plus. Si tu pouv[ais] entend[re] tout ce q[ue] je […] dis ! Tu le pourrais si, me croyant assez puni de ma méchanceté, tu voulais bien aller lire ma lettre vendredi. Oui, n'est-ce pas, chère aimée ? 25.

My thoughts followed you step by step all night, even about 3 o'clock. I have the good scent … of these 3 violets that never leave me. If you could hear all I say to you! You could, if, thinking me punished enough for my unkindness, you would go and read my letter on Friday. Yes, won't you, dear love? 25. *Note:* Not read: bapoi, Dva.

**25. 27 December, Nice.** (bpt6k7624294d). Key: shift 2, 25 letters, and each word backwards. Coded words read: 6 of 6; exact from the scan text: 4.

> Ai oubl[ié] d[e] t[e] dire q[ue] j[e] pars av[ec] l'espér[ance] d[e] ne plus fumer. Ai att[endu] N. T. p[our] qu'il v[ous] dise détails.

I forgot to tell you that I am leaving with the hope of not smoking any more. … N. … tell you details. *Note:* "pars" rests on one letter repaired (e for c).

**26. 30 December, (A.) R. L.** (bpt6k7624297n). Key: shift 1, 25 letters. Coded words read: 83 of 86; exact from the scan text: 64.

> Rien enc[ore] auj[ourd'hui]. Je partirai dem[ain] sans av[oir] eu une seule fois de tes [nouv[elles] ?]. Ton sil[ence] m'a gâté la fin de mes vacances. Si au moins tu tenais ta prom[esse] en venant mardi de quatre à six ! Ne serais-tu pas contente de finir l'an avec un de ces bons baisers qui n[ou]s rendent si heureux ? — [Jeudi ?] je te verrai à [six ? dix ?] h. et espère causer q[uel]ques min[utes] à cinq si tu peux sortir un inst[ant]. Je t'envoie t[ou]s mes baisers, quoique un peu triste auj[ourd'hui]. — 28.

Still nothing today. I leave tomorrow without having had news of you once. Your silence has spoiled the end of my holiday. If only you kept your promise and came on Tuesday from four to six! Would you not be glad to end the year with one of those good kisses that make us so happy? … I shall see you at … and hope to talk a few minutes at five if you can get out for a moment. I send you all my kisses, though a little sad today. 28. *Note:* The same writer as A. R. L. (day number and B.).

**27. 31 December, (A. R.) L.** (bpt6k76242982). Key: shift 1, 25 letters. Coded words read: 53 of 53; exact from the scan text: 50.

> Je ne pourr[ai] jam[ais] exprim[er] ce q[ue] j'ai ressenti ce mat[in] en te revoyant. Si tu ne sors p[as] ce soir, je t'en prie, viens demain, j'ai trop besoin de te voir, de te parler, de te serrer d[an]s mes bras. Attendrai chez n[ou]s à partir de trois h[eures] et demie. — 30.

I shall never be able to say what I felt this morning on seeing you again. If you do not go out this evening, I beg you, come tomorrow; I need too much to see you, to talk to you, to hold you in my arms. I will wait at our place from half past three. 30. *Note:* The same writer as A. R. L.



# 6. Limits

- **No page image has been seen for 26 of the 27 notices** (all but no. 12). A repair that makes good sense can still be wrong. The notices that lean on repairs most are nos. 13, 15, 16, 22 and 26.
- **"First".** I know of no earlier reading of these notices, within the searches listed in section 2. The keys are of kinds long known, and three of them were published first by others.
- **Expansions** of abbreviations are proposals.
- **The writers were private people.** No attempt was made to identify them; names and addresses are given only as printed.

# Data

`Prizmic_2026_Le_Journal_1901b_coded_notices_data_v2.zip`: `readings_1901_jul_dec.tsv` (one row per notice: date, identifier, position, signature, key, uncorrected scan text, coded words read, French, English, note), `check.py` and `check_output.txt` (all counts, and the list of repaired words), `DATA_README.md`.

# Versions

v2 (29 December 2026): no. 12 is corrected and completed from the page image, and Bryce Adams's reading of it is credited. No other reading has changed. v1: 10.5281/zenodo.25753131.

# References

- Adams, Bryce. CypherSolver issues #4886, #4918, #4932, #4971, #4972, #5003, #5004, December 2026. https://github.com/dbourdeau/cyphersolver/issues/4886
- Bourdeau, D., and contributors. CypherSolver, folder research/ audit_2026-12-13_french_shifts, commit b493608. https://github.com/dbourdeau/cyphersolver
- *Le Journal* (Paris), 1901. Bibliothèque nationale de France, Gallica. https://gallica.bnf.fr
- Lorin, Louis-Marie. Transcriptions d'annonces de presse, 1878-1904. Zenodo (files embargoed). https://doi.org/10.5281/zenodo.25693905
- PleIAs. French-PD-Newspapers (dataset). Hugging Face.
- Prizmic, Mark Vladimir. 193 coded personal notices in *Le Journal* (Paris), 1900. Zenodo, 2026. https://doi.org/10.5281/zenodo.25751125
- Prizmic, Mark Vladimir. 131 coded personal notices in *Le Journal* (Paris), 1902. Zenodo, 2026. https://doi.org/10.5281/zenodo.25751122
- Werchota, Malcolm. discoveries, `cipher-ads-paris-marseille-1893-1905`, December 2026. https://github.com/werchota-ai/discoveries
