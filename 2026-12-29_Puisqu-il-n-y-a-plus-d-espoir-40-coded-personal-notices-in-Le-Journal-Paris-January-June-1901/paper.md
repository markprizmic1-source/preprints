---
title: "\"Puisqu'il n'y a plus d'espoir\": 40 coded personal notices in *Le Journal* (Paris), January to June 1901, read from the page images"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 29 December 2026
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

The Paris daily *Le Journal* printed private messages in its "Petite correspondance" column, many of them in simple ciphers. This paper gives readings of 40 coded notices from the first half of 1901 that I have not found in any earlier list. Each was transcribed from the Gallica page image.

Counting only the coded words, 313 of 317 are read (98.7%). In 37 notices every coded word is read; in all 40 at least 80% are. Seventeen of the words read rest on a small repair of the print, and the data file lists each one. Many notices are mostly plain French with only a few words in cipher, so the number of coded words is given for each.

The keys are simple: words or whole notices written backwards, fixed shifts, and both together. They were mostly known before from other notices of the same writers, and this paper claims readings, not new cipher systems. The most striking notice is the farewell signed "N. N. N." on 13 June: "Since there is no more hope, I tell you what I cried out all night in sobs: farewell!"

# 1. Source

The notices were located in the machine-scanned text of the newspaper (dataset PleIAs/French-PD-Newspapers on Hugging Face) and then read from crops of the page images on Gallica. A program had marked 28 of them as unlisted text that turns into French under a simple key. The other 12 were seen in the same crops. The whole column of the half-year was not read, so more coded notices certainly remain.

Each notice is identified by the Gallica identifier of its issue (add it to https://gallica.bnf.fr/ark:/12148/ to open the issue) and the page. No newspaper images are reproduced.

# 2. Earlier work

- **CypherSolver** (D. Bourdeau and contributors), folder research/ audit_2026-12-13_french_shifts, 13 December 2026, checked at commit b493608, lists 263 *Le Journal* notices of 1901 with machine-shifted text. It has other notices in eight of the issues used here, but none of these 40. Its nos. 10272 (Ayz., 10 February) and 10287 (H., 12 January) are by the writers of nos. 11 and 40 here and show the same shifts.
- **Bryce Adams** (with Gemini), CypherSolver issues #4886, #4918, #4932, #4971 and #4972, 29 December 2026, read many series from *Le Journal*. None of the 40 is among the notices he lists. **He published first the key of the writer "8. M. E."** (notice of 25 May 1901, #4972): some words shifted by one letter, the more private ones reversed and shifted by two. Five notices here use it (nos. 10, 16, 25, 27, 29). He also reports reversed notices signed "16." and "L. A. S. S." (#4932). CypherSolver holds his *Le Journal* papers for him in its catalogue until 12 January 2027.
- **Malcolm Werchota** published 60 "D. 11." notices of 1899–1902 on 22 December 2026 (github.com/werchota-ai/discoveries, commit 801eb0c). The D. 11. notice here (no. 9, 25 February 1901) is not among them; the series and its key are his.
- **Mark V. Prizmic**, the coded notices of 1900 (Zenodo 10.5281/zenodo.25751125), of July to December 1901 (10.5281/zenodo.25753131) and of 1902 (10.5281/zenodo.25751122). Several signatures here recur there: 16./61., Numide, Nid, 104., L. A. S. S., 8. M. E., Hugh. 20., H., O. O. O. and N. N. N.
- **Other searches**, 29 December 2026, 11:10 to 12:40 UTC: Zenodo (20 queries), the AI Decipherment Register (full file), seven solvers' repositories searched for the Gallica identifiers, and two web searches. Nothing was found on these notices. GitHub-wide code search was not available to me on this occasion. Zenodo 25693905 (L.-M. Lorin, transcriptions of small advertisements in the French press, 1878–1904) is under embargo until 14 February 2027 and could not be compared.

# 3. Method and scoring

**Keys.** For each coded part the following were tried: every fixed shift in the alphabets of 26 letters and of 25 (without W), forwards and back; the reversed alphabets; each word backwards; the whole notice backwards; and a shift with reversal.

**Counting.** Only coded words count. In the readings below they are printed in bold in the transcription. `check.py` applies the stated key to each and prints the result letter for letter. Where the print is wrong by a letter or worn, the repair is listed.

**Second reading.** All 40 were read a second time from the transcriptions, blind to the first reading. Keys and sense agreed. The second reading left open a few words that the first reads by a repair; the notes say where this matters. The images themselves were read once and compared with the machine-scanned text.

**Square brackets** complete abbreviations. They are proposals, as are question marks inside them.

# 4. The keys

| Key | Notices |
|---|---|
| Whole notice, or its coded part, backwards | 61. and 16. (1, 17, 18, 21, 22, 23, 28, 30, 31, 34, 37), Numide (7, 14) |
| Each coded word backwards | L. B. 17. (4, 19), E. A. 25. (6, 12), L. A. S. S. (8), J. F. 31. (24), Hugh. 20. (26, 38), M. A. Z. A. (39) |
| Shift of 1, alphabet without W | Nid (2, 15, 32), 104. (3), A. A. A. (5), D. 11. (9), M. M. M. (13) |
| Shift of 1 and each word backwards | O. O. O. (33), N. N. N. (36) |
| Shift of 1, some words also backwards; private words shift of 2 and backwards | 8. M. E. (10, 16, 25, 27, 29) |
| Shift of 2, alphabet without W, and each word backwards | Nice (35) |
| Shift of 1 the other way (plain *a* printed *z*) | Ayz. (11) |
| Shift of 7 the other way, alphabet without W | unsigned (20) |
| Shift of 2, 26 letters | H. (40) |

**61. and 16.** The number is part of the cipher: "61." is "16." written backwards with the rest. No. 22 asks its reader to "look at notice 61 of the eleventh of May", which shows that the printed form was the one the pair used.

**8. M. E.** The writer keeps the stronger treatment (reversed, shift of two) for what could give someone away: *visite*, *rue Monsieur*, *malade*, *ennui*. In no. 16 one word, "Oog" (*Mme*), is shifted but not reversed.

# 5. The readings

The coded words are in bold. "_" marks a letter worn on the page.

**1. 3 January, 61.** (bpt6k7628672f, p. 6). Key: whole notice (or its coded part) backwards. Coded words read: 7 of 7.

**idemas sneiv ? tnemenévé ruop ici ut-setser.**

> Restes-tu ici pour événement ? Viens samedi.

Are you staying here for the event? Come Saturday. *Note:* "61." is "16." written backwards, like the whole notice.

**2. 5 January, Nid.** (bpt6k76286748, p. 8). Key: one letter back, no W. Coded words read: 5 of 5.

Je **u'bj_f**. Quand **xjfot kf** Quand **tfqb cjfo.** ?

> Je t'aime. Quand viens-je ? Quand sera bien ?

I love you. When do I come? When will be good? *Note:* One letter of "u'bjnf" is worn; "tfqb" gives "sepa", read "sera".

**3. 5 January, 104.** (bpt6k76286748, p. 8). Key: one letter back, no W. Coded words read: 2 of 2.

Retire lett. nouvel. trop tard J'attendais une meilleure réponse, très ennuyée de te savoir malade un dernier **cbjtfs. Gfmjdjf.**

> Retire lettre. Nouvelle trop tard. J'attendais une meilleure réponse, très ennuyée de te savoir malade. Un dernier baiser. Félicie.

Collect the letter. News too late. I was expecting a better answer, very sorry to know you are ill. One last kiss. Félicie. *Note:* The letters of both coded words are partly worn. "104." signs "Félicie" in 1900 too.

**4. 5 January, L. B. 17.** (bpt6k76286748, p. 8). Key: each coded word backwards. Coded words read: 3 of 3.

Meil. souh. de bonh. pr. nou. an. Rép. rev. com. derni. irai jeud. pren. let. illum. **Rac. te siab.**

> Meilleurs souhaits de bonheur pour nouvel an. […] Irai jeudi prendre lettre illum[inée]. Car[esses] et bais[ers].

Best wishes of happiness for the new year. … I shall go on Thursday to fetch the illuminated letter(?). Caresses and kisses.

**5. 12 January, A. A. A.** (bpt6k7628681d, p. 8). Key: one letter back, no W. Coded words read: 30 of 30.

Suis désolé. **Opo Opo** Ne **epvu qbt** de **npj** m. **bepsf** Tu me f. trop mal. **Kbj tfouj** ta **efusft nfsdsfej.** Mais te **kus** ne fais rien q. pr. toi. **B. mb xjf Bmb npsu.** T'ai-je dit. Te le répèt froidmt sachant **npo bnpvs bssfou** pr **upj.** Tu verras **tj kf nfot. Tvjt ujfo Gfsbj df q uv npvesbt.** Que voudrais m'expliq.

> Suis désolé. Non, non, ne doute pas de moi, m'adore. Tu me fais trop mal. J'ai senti ta détresse mercredi. Mais te jure ne fais rien que pour toi. À la vie, à la mort. T'ai-je dit. Te le répète froidement, sachant mon amour ardent pour toi. Tu verras si je mens. Suis tien. Ferai ce que tu voudras. Que voudrais m'expliquer.

I am so sorry. No, no, do not doubt me, adore me. You hurt me too much. I felt your distress on Wednesday. But I swear I do everything only for you. In life, in death. I told you so. I repeat it coldly, knowing my burning love for you. You will see if I lie. I am yours. I will do what you wish. How I would like to explain myself. *Note:* "kus" stands for "kvs" (jur-); "bssfou" for "bsefou" (ardent).

**6. 12 January, E. A. 25.** (bpt6k7628681d, p. 8). Key: each coded word backwards. Coded words read: 3 of 3.

Faut j'aille Paris 22 à 29 janv. après pourai pls ft poss. pr. Hvre. ss. **tapmi siab. t'oda.**

> Faut j'aille Paris 22 à 29 janvier ; après pourrai plus facilement possible pour H[a]vre. […] Impat[ient]. Bais[ers]. T'ado[re].

I must go to Paris from 22 to 29 January; afterwards Le Havre will be easier. … Impatient. Kisses. I adore you.

**7. 10 February, Numide.** (bpt6k7628710p, p. 5). Key: whole notice (or its coded part) backwards. Coded words read: 12 of 12.

**Sresiab neib siav sèbaG a sius iot ed erttel uçer erocne sap.** Pense à toi touj.

> Pas encore reçu lettre de toi. Suis à Gabès, vais bien. Baisers. Pense à toi toujours.

Have not yet had a letter from you. Am at Gabès, am well. Kisses. Always think of you.

**8. 16 February, L. A. S. S.** (bpt6k76287165, p. 8). Key: each coded word backwards. Coded words read: 19 of 21.

**Eia ifnoc ne iom. Emiat ej juot. Ej en siup vas nauq ruop nev. Ej séd neib set. sera sem fidc**

> Aie confi[ance] en moi. T'aime, je, touj[ours]. Je ne puis sav[oir] quan[d] pour[rai] ven[ir]. Je dés[ire] bien tes [ares], mes [cdif].

Have trust in me. I love you always. I cannot know when I shall be able to come. I do desire your [...], my [...]. *Note:* The last words are not read: "sera sem fidc" gives "ares mes cdif". The second reader proposes "mes confidences", as a guess.

**9. 25 February, D. 11.** (bpt6k76287254, p. 6). Key: one letter back, no W. Coded words read: 9 of 9.

**Jsbj** H. L. **Nfsdsfej Nfuusbj vo npu Sfoofft. Kf u'bjnf. Gj** 23.

> Irai H. L. mercredi. Mettrai un mot Rennes. Je t'aime. Fi 23.

Will go to H. L. Wednesday. Will send a word to Rennes. I love you. Fi 23. *Note:* The series and its key were first read by M. Werchota; this notice is not in his collection. "Fi" is the writer's pet name in the series.

**10. 13 March, 8. M. E.** (bpt6k76287417, p. 6). Key: one letter back, no W; word backwards and one letter back, no W. Coded words read: 12 of 12.

Ai t. b. mot. Impos. al. ch. n. auj. merc. **dpot** p. att. pl. longt et **sjsggp** 40 **sg vb tojpn tobt sfujtfi. B. seofx. jt** **u** **yvfq.** B. B.

> Ai ta b[onne ?] mot. Impossible aller chez nous aujourd'hui mercredi. Cons[eil] : pas attendre plus longtemps et offrir 40 fr. au moins, sans hésiter. À vendr[e] si t[u] peux. B[ons] b[aisers].

Have your kind note. Cannot go to our place today, Wednesday. Advice: wait no longer and offer 40 francs at least, without hesitating. To sell if you can. Kisses. *Note:* "tobt" is worn; it gives "sans".

**11. 13 March, Ayz.** (bpt6k76287417, p. 6). Key: one letter forward. Coded words read: 4 of 4.

Reç. let. merci heureux bonne santé écris plus souv. et pl. long. **oqh ontq rtbbdr ehk** gr. b. aff.

> Reçu lettre, merci. Heureux bonne santé. Écris plus souvent et plus long. Pri[e] pour succès fil[s]. Gros baisers affectueux.

Got your letter, thanks. Glad you are well. Write more often and longer. Pray for the boy's success. Big fond kisses.

**12. 13 March, E. A. 25.** (bpt6k76287417, p. 6). Key: each coded word backwards. Coded words read: 2 of 2.

Bon aniv. ch. ba. voud. et pr. d. t. **siab rac** f.

> Bon anniversaire, chère b[ien-]a[imée]. Voudrais être près de toi. Bais[ers], car[esses] f[ous].

Happy birthday, dear beloved. I would like to be near you. Mad kisses and caresses.

**13. 16 March, M. M. M.** (bpt6k7628744g, p. 8). Key: one letter back, no W. Coded words read: 21 of 21.

**Tfsbj mjcsf upvuf tfnbjof tbvg nbsej. Xbvesbju njfvy npj qbsujs fo xpjuvsf nfnf kpvs rvf upj. Ubjnf fu ufncsbttf bxfd ufoesfttf.**

> Serai libre toute semaine sauf mardi. Vaudrait mieux moi partir en voiture même jour que toi. T'aime et t'embrasse avec tendresse.

Shall be free all week except Tuesday. Better that I leave by carriage the same day as you. I love you and kiss you tenderly.

**14. 16 March, Numide.** (bpt6k7628744g, p. 8). Key: whole notice (or its coded part) backwards. Coded words read: 6 of 6.

Suite texte tronqué par Jnal. Mar M. Numide, conn. p. autr. nom. Je t'écr. enc. même adres. V. bien et toi ? **sresiab snob ? N. a élla ajedutse**

> Suite [de] texte tronqué par Journal, mar[di ?]. M. Numide connu par autre nom. Je t'écris encore même adresse. V[ais] bien, et toi ? Es-tu déjà allé à N. ? Bons baisers.

Following a text cut short by the Journal …. M. Numide is known under another name. I am writing to you again at the same address. I am well, and you? Have you already gone to N.? Good kisses. *Note:* Only the last words are coded.

**15. 16 March, Nid.** (bpt6k7628744g, p. 8). Key: one letter back, no W. Coded words read: 4 of 4.

Quand veux-tu **espdivsf nbmjb rvf K'bjnf** ?

> Quand veux-tu brochure, Malia que j'aime ?

When do you want the brochure, Malia whom I love? *Note:* "espdivsf" gives "drochure": e printed for c. "Malia" is written to by the same signature on 6 June.

**16. 1 April, 8. M. E.** (bpt6k7628760k, p. 6). Key: word backwards and two letters back, no W; two letters back, no W. Coded words read: 3 of 3.

Urg. don. m. nouv. ch. n. p. télégr. auss. apr. l. 2 **gvkuky** q. t. att. Am. et B. B. **gf** **Oog** F. 2.

> Urgent, donne-moi nouvelles chez nous par télégramme aussitôt après les 2 visites que tu attends. Amitiés et bons baisers. De Mme F. 2.

Urgent, send me news at our place by telegram straight after the 2 visits you expect. Love and kisses. From Mme F. 2. *Note:* "Oog" is shifted by two but not reversed.

**17. 20 April, 16.** (bpt6k7628779p, p. 8). Key: whole notice (or its coded part) backwards. Coded words read: 10 of 10.

**Eroda't ej. erid et à tnant ia riov et xuev.**

> Veux te voir, ai tant à te dire. Je t'adore.

Want to see you, have so much to tell you. I adore you.

**18. 20 April, 61.** (bpt6k7628779p, p. 8). Key: whole notice (or its coded part) backwards. Coded words read: 10 of 10.

**Na nu, iom à sesnep? lanruoj ut-sil ruoj leuq.**

> Quel jour lis-tu journal ? Penses à moi, un an.

Which day do you read the paper? Think of me, one year. *Note:* "un an" is as printed.

**19. 20 April, L. B. 17.** (bpt6k7628779p, p. 8). Key: each coded word backwards. Coded words read: 3 of 3.

Merc. 3 let. Crain en. soupç. al. P. croi. préf. al. aur. s. pos. Ec. av. dés. rev. pl. en pl **Emiat ej. Rac**

> Merci 3 lettres. Crains éveiller soupçons […]. Écris avant désir revoir […]. T'aime, je. Car[esses].

Thank you for 3 letters. I fear to raise suspicion …. I love you. Caresses.

**20. 21 April, (no signature)** (bpt6k7628780b, p. 6). Key: seven letters forward, no W. Coded words read: 2 of 2.

**Iskmb** tris. écrivz v. a. **iskxgm** m. dégout.

> Parti tris[te]. Écriv[e]z v[ite] a[ux] parent[s], m[oi] dégoût[é].

Left, sad. Write quickly to the parents, I am sick of it. *Note:* A shift of seven the other way (plain a printed s). "v. a." is expanded by guess.

**21. 25 April, 61.** (bpt6k76287840, p. 5). Key: whole notice (or its coded part) backwards. Coded words read: 8 of 8.

**Erocne semia m. sid ; ecnelis sap euqilpxe. m.**

> M'explique pas silence ; dis, m'aimes encore ?

I cannot explain the silence; say, do you still love me?

**22. 15 May, 61.** (bpt6k76288049, p. 6). Key: whole notice (or its coded part) backwards. Coded words read: 7 of 7.

**Ruoj. Sid, iam ezno ud 16 ecnonna edrager.**

> Regarde annonce 61 du onze mai ; dis jour.

Look at notice 61 of the eleventh of May; say which day. *Note:* "16" is 61 backwards, like the rest: a notice signed 61. of 11 May.

**23. 16 May, 61.** (bpt6k7628805q, p. 6). Key: whole notice (or its coded part) backwards. Coded words read: 7 of 7.

**Suov zedner iom sirce ; erttel rennod xuev.**

> Veux donner lettre ; écris-moi rendez-vous.

Want to give you a letter; write me a meeting place.

**24. 19 May, J. F. 31.** (bpt6k7628808z, p. 6). Key: each coded word backwards. Coded words read: 8 of 8.

**Zetpmoc rus iom. Ej erapérp am eioj. Séitima**

> Comptez sur moi. Je prépare ma joie. Amitiés.

Count on me. I am preparing my joy. Love.

**25. 19 May, 8. M. E.** (bpt6k7628808z, p. 6). Key: one letter back, no W; word backwards and two letters back, no W. Coded words read: 5 of 6.

Merci d. tes b. lett. cel. d'auj. m'o. remis. Si j'ai été méch. t. m. mett. à **m'bnfoef**, m. t. es b. sû. q. j. t'y mett. auss. Enf. pl. q. 10 l. M. **kxppg** tr. gros term. Il **xfo.** d. **Uql.** j. n. croy. p. t'effr. Prof. b. d. b. tps m. ch. s. t'inq. d. m. et rends à **u.** **mkh.** l. B. q. j. t'env.

> Merci de tes b[onnes] lett[res] […]. Si j'ai été méch[ant], tu m[e] mett[ras] à l'amende, m[ais] t[u] es b[ien] sû[re] q[ue] j[e] t'y mett[rai] auss[i]. Enf[in], pl[us] q[ue] 10 j[ours ?]. M[ais] ennui : tr[ès] gros term[e]. Il ven[ait] d[e] [Jos… ?], j[e] n[e] croy[ais] p[as] t'effr[ayer]. Prof[ite] b[ien] d[u] b[eau] t[em]ps, m[a] ch[érie], [ne] t'inq[uiète pas] d[e] m[oi] et rends à t[on] fil[s] l[es] b[aisers] q[ue] j[e] t'env[oie].

Thank you for your good letters …. If I have been naughty you will fine me, but you may be sure I shall fine you too. At last, only 10 days more(?). But trouble: a very big quarter's rent. He had come from …(?); I did not mean to frighten you. Enjoy the fine weather, my dear, do not worry about me, and give your son the kisses I send you. *Note:* Six coded words. "mkh" is read as "nkh" (one letter wrong). "Uql" gives "jos" and is not read. The second reader left "mkh" and "Uql" open, so on a strict view 4 of 6 are read.

**26. 21 May, Hugh. 20.** (bpt6k76288101, p. 5). Key: each coded word backwards. Coded words read: 3 of 3.

V. attds impt. Ai retard. voy. pr v. v. Esp. **spmet** et **étnas** permtt sort **sresiab.**

> V[ous] att[en]ds imp[atiemmen]t. Ai retard[é] voy[age] p[ou]r v[ous] v[oir]. Esp[ère] temps et santé perm[e]tt[en]t sort[ie]. Baisers.

Waiting for you impatiently. Put off my journey to see you. Hope weather and health allow you out. Kisses.

**27. 23 May, 8. M. E.** (bpt6k7628812v, p. 5). Key: word backwards and two letters back, no W. Coded words read: 2 of 2.

Merci p. t. gent. let. d. lun. T. b. par. m'o. soul. Ne puis-je t. v. sam. 5 h. j. pour. t'att. en voit. **gxt Txgkupqo.** Tps si log ! Tâch. t'arr. p. cela ! Tt m. am.

> Merci pour ta gentille lettre de lundi. Tes bonnes paroles m'ont soulagé. Ne puis-je te voir samedi 5 h. ? Je pourrais t'attendre en voiture rue Monsieur. Temps si long ! Tâche t'arranger pour cela ! Tout mon amour.

Thank you for your kind letter of Monday. Your good words eased me. Can I not see you Saturday at 5? I could wait for you in a carriage, rue Monsieur. Time is so long! Try to manage it! All my love.

**28. 23 May, 61.** (bpt6k7628812v, p. 5). Key: whole notice (or its coded part) backwards. Coded words read: 12 of 12.

**Emia ; iot zehc riov suon snorruop is sircé ; etnert el értner iares.**

> Serai rentré le trente ; écris si pourrons nous voir chez toi ; aime.

Shall be back on the thirtieth; write whether we can meet at your place; love.

**29. 27 May, 8. M. E.** (bpt6k7628816h, p. 6). Key: word backwards and two letters back, no W. Coded words read: 1 of 1.

Enc. u. f. sois sans inq. Pas de dang. Ne viens auj. rue M. q. si fac. poss. As-tu m. let. ? Viend t. mar. ? Ai bes. t. v. Rép. m. J. auj. et écr. m. ch. n. s. crain. Sais q. t. es **gfcnco.** Tps b. long. M. cour. ! T. B.

> Encore une fois sois sans inquiétude. Pas de danger. Ne viens aujourd'hui rue M[onsieur] que si facile, possible. As-tu ma lettre ? Viendras-tu mardi ? Ai besoin te voir. Réponds-moi J[ournal] aujourd'hui et écris-moi chez nous sans crainte. Sais que tu es malade. Temps bien long. Mais courage ! T[endres] b[aisers].

Once more, do not worry. No danger. Come to rue M. today only if it is easy. Have you my letter? Will you come Tuesday? I need to see you. Answer me in the Journal today and write to our place without fear. I know you are ill. Time is very long. But courage! Kisses.

**30. 29 May, 61.** (bpt6k7628818b, p. 8). Key: whole notice (or its coded part) backwards. Coded words read: 8 of 8.

**Eroda t ; suov zedner rennod te erircé xuep.**

> Peux écrire et donner rendez-vous ; t'adore.

Can write and give a meeting place; I adore you.

**31. 6 June, 61.** (bpt6k7628826w, p. 5). Key: whole notice (or its coded part) backwards. Coded words read: 7 of 7.

**Etruoc port erttel te ruelf etitep icrem.**

> Merci petite fleur et lettre trop courte.

Thank you, little flower, and for a letter too short.

**32. 6 June, Nid.** (bpt6k7628826w, p. 5). Key: one letter back, no W. Coded words read: 5 of 5.

Ai besoin **ef ufdsjsf.** Où et **dpn nbmjb** ? **U'bj**

> Ai besoin de t'écrire. Où et com[ment], Malia ? T'ai[me].

I need to write to you. Where and how, Malia? I love you. *Note:* The line is cut after "U'bj".

**33. 6 June, O. O. O.** (bpt6k7628826w, p. 5). Key: word backwards and one letter back, no W. Coded words read: 12 of 13.

Suis consumé par chagrin **utfd qpsu**, voi tu, **opn** B. Et n'ai pas droit appeler **bm uspn** ! Merci lettre mais pas pour mots **tfsvubs.** **Gsta** **semmb tjsbq** 19 **ojvk**, mais **jbsj** qd tu voudras. Ai pas compris dans ta lettre « Q... peut pas servir juilet ». Vois q. tu es domestiqué, en souffre, te plains **fnjbu fttbscufu.**

> Suis consumé par chagrin, c'est trop, vois-tu, mon B. Et n'ai pas droit appeler la mort ! Merci lettre, mais pas pour mots raturés. [...] aller Paris 19 juin, mais irai quand tu voudras. Ai pas compris dans ta lettre « Q... peut pas servir juillet ». Vois que tu es domestiqué, en souffre, te plains. T'aime, t'embrasse.

I am eaten up with grief, it is too much, you see, my B. And I have no right to call for death! Thanks for the letter, but not for the crossed-out words. [...] go to Paris 19 June, but will go when you wish. Did not understand in your letter "Q... cannot be used in July". I see you are kept on a leash; it pains me; I pity you. Love and kisses. *Note:* "Gsta", at a faded line end, is not read. "semmb" stands for "sfmmb".

**34. 13 June, 61.** (bpt6k76288331, p. 5). Key: whole notice (or its coded part) backwards. Coded words read: 6 of 6.

**Rios el, siofertua emmoc resuac siarduov.**

> Voudrais causer comme autrefois, le soir.

I would like to talk as we used to, in the evening.

**35. 13 June, Nice.** (bpt6k76288331, p. 5). Key: word backwards and two letters back, no W. Coded words read: 2 of 2.

J'esp. v. **tgpgoog** tous **gtxvkqy** dim. B.

> J'esp[ère] v[ous] emmener tous voiture dim[anche]. B[aisers].

I hope to take you all by carriage on Sunday. Kisses.

**36. 13 June, N. N. N.** (bpt6k76288331, p. 5). Key: word backwards and one letter back, no W. Coded words read: 13 of 13.

Puisqu'il n'y a plus d'espoir, je te dis ce que toute la **ujvo** j'ai **fjsd** dans les **tupmhobt : vfjeb** ! Je **fnjbu,** B... ! C'est le **jsd** de mon âme, je te le **fsvk** ! **Vfjeb** ! Mon **svfpd** est affreusement **fsjidfe** ; mais **mj fm uvbg** !

> Puisqu'il n'y a plus d'espoir, je te dis ce que toute la nuit j'ai crié dans les sanglots : adieu ! Je t'aime, B... ! C'est le cri de mon âme, je te le jure ! Adieu ! Mon cœur est affreusement déchiré ; mais il le faut !

Since there is no more hope, I tell you what I cried out all night in sobs: farewell! I love you, B...! It is the cry of my soul, I swear it! Farewell! My heart is horribly torn; but it must be!

**37. 20 June, 61.** (bpt6k76288405, p. 6). Key: whole notice (or its coded part) backwards. Coded words read: 7 of 7.

**Sruelliem sruoj rerépse siup ej is sircé.**

> Écris si je puis espérer jours meilleurs.

Write whether I may hope for better days.

**38. 22 June, Hugh 20.** (bpt6k76288420, p. 8). Key: each coded word backwards. Coded words read: 7 of 7.

2 mots réservés provist. recevr. let. sam. s. malh. v. **erialped vemia** is **tmlof eliov** envoyé **zeyos ennob** pr. **ima.** q. souf. crt.

> 2 mots réservés provis[oiremen]t. Recevrez lettre samedi. S[uis] malh[eureux] v[ous] déplaire, [v.] aime si fol[le]m[en]t. Voile envoyé. Soyez bonne p[ou]r ami q[ui] souf[fre] c[ruellemen]t.

2 words held back for now. You will get a letter Saturday. Unhappy to displease you, I love you so madly. Veil sent. Be kind to a friend who suffers cruelly. *Note:* "vemia" is two words run together, "aime v."

**39. 23 June, M. A. Z. A.** (bpt6k7628843d, p. 6). Key: each coded word backwards. Coded words read: 18 of 18.

Tu n'es pas Suzi, tu es mon ad. Gilberte : donc ne suis pas Paulin ! **ia't énnod am iof : tse'c ruop al eiv ! ut se emâ'l rues, sius ima'l** et **tnama ennoissap : emiatej ! emiatej** ! !...

> Tu n'es pas Suzi, tu es mon adorée Gilberte : donc ne suis pas Paulin ! T'ai donné ma foi : c'est pour la vie ! Tu es l'âme sœur, suis l'ami et amant passionné : je t'aime ! je t'aime !

You are not Suzi, you are my adored Gilberte: so I am not Paulin! I gave you my word: it is for life! You are my soul's sister, I am your friend and passionate lover: I love you! I love you!

**40. 29 June, H.** (bpt6k7628849w, p. 8). Key: two letters back, 26 letters. Coded words read: 8 of 8.

**Uqagb ictg Ugp fko 8 j. 40 qw, 10 j. 10 Cndwa.**

> Soyez gare Sen[…] dim[anche] 8 h. 40 ou 10 h. 10. Albu[m ?].

Be at the Sen… station on Sunday, 8.40 or 10.10. Album(?). *Note:* "Cndwa" gives "Albuy". His notice of 6 July 1901 closes with "Cndwo", which gives "Album"; the last letter here is probably a misprint. The place "Sen" is cut short in both (Sens?).

# 6. Limits

- **Not read:** four coded words: two at the end of no. 8, one in no. 25, one in no. 33.
- **Few coded words.** Fifteen notices have five coded words or fewer, and their readings rest as much on the plain text around them as on the cipher.
- **Expansions** of abbreviations are proposals, firm only where a series supports them.
- **Completeness.** Only the 25 issues named here were opened, and only the part of the column around the listed notices.
- **Overlap.** Lorin's embargoed dataset could not be checked.

# 7. Data

The data file holds the table of readings (`readings_1901_jan_jun.tsv`) and `check.py`, which recomputes every count given here. The notices were written by private people more than a century ago. No attempt was made to identify them; names are given only as printed.
