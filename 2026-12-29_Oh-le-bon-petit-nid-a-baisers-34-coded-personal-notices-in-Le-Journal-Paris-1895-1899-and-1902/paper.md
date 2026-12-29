---
title: "\"Oh ! le bon petit nid à baisers\": 42 coded personal notices in *Le Journal* (Paris), 1895–1899 and 1902, read from the page images"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v3, 29 December 2026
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

The Paris daily *Le Journal* printed private messages in its "Petite correspondance" column, many of them in simple ciphers. This paper gives 42 coded notices from 31 issues of 1895 to 1899 and of 15 October 1902 for which no earlier listing or reading was found. Each was read from the Gallica page image.

**645 of the 657 coded words are read (98.2%).** 38 notices are read in full, 39 to at least 90% of their words, and all 42 to at least 80%. 73 of the words read contain a printer's or writer's slip that the sense settles; without them, 572 words (87.1%) decode letter for letter.

The keys are simple: fixed shifts of 1, 2, 3, 7, 11, 13, 15 and 17 letters, words written backwards, a whole notice written backwards in a reversed alphabet, figures for letters, and in one notice vowels and consonants shifted separately. The longest message is a 99-word declaration of 21 November 1896 from "K. P." to a married woman. A second message to "Madame Hairel" (2 November 1898) follows the one that Bryce Adams published on 29 December 2026; his is reprinted here, credited and not counted.

# 1. The notices

The column stood among the small advertisements. Each notice opens with a signature: initials, a pseudonym ("Néva", "Mimi") or a number ("25 C.", "42."). The writers were private people. No attempt was made to identify them.

The notices are 29 from a list of candidates found in the newspaper's OCR text, numbered in order of date with Adams's among them (1 to 30), and thirteen more, numbered S1 to S13: nine found beside the others on the same pages, one from the list, and three by "B. J. M." found while checking S10. S6 to S10 were added in version 2 and S11 to S13 in version 3. Only notices read to at least 80% of their coded words are included. The set is a sample of these years, not a full search of them.

# 2. Earlier work

- **Bryce Adams** (CypherSolver issues #4886, #4918, #4932, #4971, #4972, #5003 and #5004, all of 29 December 2026) has published many series from *Le Journal*, and CypherSolver holds these papers for him until 12 January 2027.
  - **No. 12, Madame Hairel, 26 October 1898,** is in #5003, with its key: the whole notice reversed, then a reversed alphabet. It is his reading first. The transcription here was made separately and is given for comparison. No. 13 uses the same key; it is not in his list.
  - His key for "25 C." and "D. 11." (a shift of one without W, #4886) is the key of nos. 15, 18, 19, 25 and 29. His notices in those series have other dates.
  - The figure alphabet of S2 (1 to 9 = a e i o u l m n r) is the one he describes in #4972.
- **CypherSolver** (D. Bourdeau and contributors), `research/audit_2026-12-13_french_shifts/`, 13 December 2026, checked at commit 7b7478d52, lists 853 *Le Journal* notices with shifted text. It lists other notices from some of these issues; none of the 42 is among them.
- **Malcolm Werchota** (github.com/werchota-ai/discoveries, 22 December 2026, commit 801eb0c) read 60 "D. 11." notices. One is from the same issue as no. 29 (27 December 1899, page 4), but it is a different notice.
- **Mark V. Prizmic**, the same column in 1900 (10.5281/zenodo.25751125), January to June 1901 (10.5281/zenodo.25754556), July to December 1901 (10.5281/zenodo.25753131) and 1902 (10.5281/zenodo.25751122). "25 C.", "Néva", "Iris" and "B. J. M." also write in 1900.
- **Searches,** 29 December 2026, 11:20 to 13:50 UTC: Zenodo (over twenty queries), CypherSolver files and issues, the AI Decipherment Register, seven other solvers' repositories, GitHub code search and the web. Zenodo 25693905 (L.-M. Lorin, transcriptions of small advertisements in the French press, 1878–1904) is under embargo until 14 February 2027 and could not be checked.

# 3. Method

**Text and images.** Candidates came from the OCR text in the dataset PleIAs/French-PD-Newspapers (Hugging Face). Every transcription was then checked against the Gallica page image at reading resolution.

**Blind second pass.** The notices were transcribed and solved a second time from the images alone, without the first transcription or its keys. The two passes agree on 584 of 598 coded words, a total that includes no. 12 and one notice left out here but not the S notices. For S1 to S10 the second pass gave the same texts, and the same keys except for S7, where it found none. S11 to S13 were read once, from the image. The 14 differences, mostly single letters, were settled on the image. The second pass found the same keys and corrected the order of the two Hairel notices, which are written backwards from the last letter.

**Score.** `check.py` decodes every transcription by its key and counts words.

- *Open:* the decoded word is not understood, or more than one word fits. It counts as unread.
- *Mended:* one or more letters are wrong in print and the sense settles the word. It counts as read, and is counted apart.
- Expansions of abbreviations, in square brackets, are proposals.

# 4. Counts

| | Notices | Coded words | Read | Letter-exact |
|---|---|---|---|---|
| From the list | 29 | 514 | 514 (100%) | 456 (88.7%) |
| S1 to S13 | 13 | 143 | 131 (91.6%) | 116 (81.1%) |
| **New** | **42** | **657** | **645 (98.2%)** | **572 (87.1%)** |
| *No. 12, Adams, not counted* | *1* | *80* | *79* | *74* |

By year, the 42 are 11 from 1895, 1 from 1896, 1 from 1897, 3 from 1898, 23 from 1899 and 3 from 1902.

| Key of the 42 notices | Notices |
|---|---|
| Shift of 1, alphabet of 25 letters (no W) | 17 |
| Shift of 1, 26 letters | 5 |
| Each word written backwards ("Néva", "Iris") | 7 |
| Shift of 17, 26 letters | 2 |
| Shifts of 2, 3 and 13, 26 letters | 3 |
| Shifts of 2, 7, 11 and 15, 25 letters | 4 |
| Reversed alphabet (a = z) | 1 |
| Whole notice backwards, then reversed alphabet | 1 |
| Vowels and consonants shifted separately ("XUM.") | 1 |
| Figures for letters | 1 |

For short notices with no letter past W, the 25-letter and 26-letter alphabets cannot always be told apart.

# 5. Readings

Each entry gives the date, the Gallica identifier, the key, and the coded words read out of the total. Square brackets expand abbreviations or mark doubt. Transcriptions of the coded words are in the data file.

**1. C. 5859** 1895-03-02 · bpt6k76206578 · shift 15, 25 letters · 3/3. « Je t'aime toujours » I still love you.

**2. H. C.** 1895-06-01 · bpt6k76207492 · shift 1, 26 letters · 5/5. « Drap rouge, ceinture ruban. 1000 baisers » Red cloth, ribbon belt. 1000 kisses.

**3. Mimi** 1895-06-29 · bpt6k76207796 · shift 17, 26 letters · 29/29. « Tes let[tres] son[t] navrant[es], mais la vie qui nous est fait[e] n'est plu[s] suportable. Le mieu[x] est de cesser de n[ou]s voir. J'y suis absolum[en]t résolu. Pardon et pitié » Your letters are heartbreaking, but the life we have been given is no longer bearable. It is best to stop seeing each other. I am quite resolved. Forgive me, have pity.

**4. H. C.** 1895-07-13 · bpt6k7621115h · shift 1, 26 letters · 7/7. « Merci, chérie, courage, et un bon baiser » Thank you, darling, courage, and a good kiss.

**5. H. C.** 1895-07-27 · bpt6k7621129j · shift 1, 26 letters · 14/14. « Merci, chérie, du charmant envoi. Mille baisers de celui qui ne pense qu'à vous » Thank you, darling, for the charming parcel. A thousand kisses from him who thinks only of you.

**6. H. C.** 1895-08-17 · bpt6k7621150z · shift 1, 26 letters · 13/13. « Bonne fête, chérie adorée qui m'oubliez, et mes bons baisers d'amour, aimée » Happy name-day, adored darling who forget me, and my good kisses of love.

**7. Saint-Yves** 1895-09-28 · bpt6k76211929 · shift 2, 26 letters · 3/3. « Aurez lettre dimanche » You will have a letter on Sunday.

**8. 42.** 1895-11-30 · bpt6k7621255c · shift 3, 26 letters · 23/23. « Trist[e], terribl[e]. J'ai plan pour t'écrir[e] : faut pour ça ouvrir toi-même lettre[s] ou livres quand j'envoi[e] à ton nom. T'ai jamais tant adoré[e], trésor » Sad, terrible. I have a plan for writing to you: for that you must open letters or books yourself when I send them in your name. I have never adored you so much, treasure.

**9. K. P.** 1896-11-21 · bpt6k7619015c · shift 7, 25 letters · 99/99. « Depuis longtemp[s] tu n'as envoyé un seul mot me donnant une preuve d'amour, de tendres[se] et de fidélité. Je n'admet[s] pas que tu m'aies oublié[e]. Tu connais ma tendresse, mon amour, mon idolâtrie et mon dévouement pour toi, et je compte bien recevoir une longue lettre qui exprimera toutes les tendresses de ton coeur. Ce qui vient de se passer avec ton époux est profondément triste pour moi, mais n'a rien altéré de ma dévotion pour toute ta personne, que j'idolâtre. Je t'embrasse sur ta bouche, et embrasse tes enfants en attendant que je le fasse bientôt » For a long time you have not sent one word giving me proof of love, tenderness and fidelity. I do not accept that you have forgotten me. You know my tenderness, my love, my idolatry and my devotion to you, and I count on a long letter that will express all the tenderness of your heart. What has just happened with your husband is deeply sad for me, but has altered nothing in my devotion to your whole person, whom I idolise. I kiss your mouth, and kiss your children until I can do so soon.

**10. Léon 11.** 1897-04-24 · bpt6k7617713b · shift 13, 26 letters · 10/10. « Reçu lettre exquise. Merci. Mille tendresses, mon aimée. À bientôt » Exquisite letter received. Thank you. A thousand tendernesses, my beloved. Until soon.

**11. L. E.** 1898-10-22 · bpt6k4650122j · shift 2, 25 letters · 17/17. « Reçu lettre adorée. Écris vite si affaires revenues. T'adore au-dessus de tout et te baise partout » Adored letter received. Write quickly if business has come back. I adore you above all and kiss you all over.

**12. Madame Hairel** 1898-10-26 · bpt6k46501266 · whole notice backwards + atbash · 79/80. *Published first by Bryce Adams; not counted.* « Admission couvent [or: souvent] impossible. Écrivez Champetier de Ribes, notaire, 8 rue Sainte-Cécile. Exposez votre cas, date naissance. Priez-le venir chez votre père adresser sommation. Il est prévenu. Si la vie dans votre famille est insoutenable, venez chez moi aussitôt. Vous habiterez chez moi en attendant le mariage. Sentez-vous la force de faire cet énorme sacrifice de votre réputation ? Réfléchissez bien, mais pensez aussi que vous êtes dans votre droit. Courage, confiance. Le but est proche. Trouverez lettre Amsterdam » Admission to a convent [or: often] impossible. Write to Champetier de Ribes, notary, 8 rue Sainte-Cecile. Explain your case, date of birth. Ask him to come to your father's to deliver the summons. He is forewarned. If life in your family is unbearable, come to me at once. You will live with me until the marriage. Do you feel strong enough for this huge sacrifice of your reputation? Think well, but remember too that you are within your rights. Courage, trust. The goal is near. You will find a letter in Amsterdam.

**13. Madame Hairel** 1898-11-02 · bpt6k4650133b · whole notice backwards + atbash · 25/25. « Quel long silence, et combien douloureux ! Avez-vous lu Journal mercredi dernier ? Avez-vous retiré au bureau convenu les deux lettres annoncées ? Toute ma tendresse » What a long silence, and how painful! Did you read last Wednesday's Journal? Have you collected at the agreed office the two letters announced? All my tenderness.

**14. B. G.** 1898-12-24 · bpt6k46501852 · shift 1, 25 letters · 32/32. « Dieu nous protège. Prions. Je t'aime et je crois en toi. Tu seras ma femme. Je t'attendrai toute ma vie, tenant ainsi d'abord le premier de mes 2 serments. À toi mon âme » God protects us. Let us pray. I love you and I believe in you. You will be my wife. I shall wait for you all my life, so keeping first of all the first of my 2 vows. My soul is yours.

**15. 25 C.** 1899-03-29 · bpt6k76191431 · shift 1, 25 letters · 25/25. « Oh ! le bon petit nid à baisers que vous avez derrière l'oreille ! Oh ! vos beaux [yeux] si francs, si purs, si doux ! J'en rêve même éveillé » Oh, the good little nest for kisses you have behind your ear! Oh, your beautiful [eyes], so frank, so pure, so gentle! I dream of it even awake.

**16. Rita** 1899-05-06 · bpt6k7619179n · shift 1, 25 letters · 22/22. « Bien heureuse de t'avoir revu. Je t'aime, mon ami chéri, pour la vie. Vis heureuse pensant à moi. Lettre pour le 10. Amitié » So happy to have seen you again. I love you, my dear friend, for life. Live happy thinking of me. Letter for the 10th. Affection.

**17. Gladys** 1899-05-27 · bpt6k7619200m · shift 1, 26 letters · 7/7. « Sois heureux. Je t'aime. Lettre bientôt » Be happy. I love you. Letter soon.

**18. 25 C.** 1899-07-29 · bpt6k7622570d · shift 1, 25 letters · 36/36. « L'ai détruite. Je t'aime à plein coeur, pourrais-je te quitter ? Quelle mauv[aise] idée ! J'ai dit [que] on se verrait [plus difficilement l'hiver ... te voir gaie et heureuse] et non malheur[euse] de n[otre] amour. Tends-moi ton gentil bec rose et rec[ois] m[es] meill[eurs] baisers » I destroyed it. I love you with all my heart, could I leave you? What a bad idea! I said we would see each other [less easily in winter ... I want you gay and happy] and not unhappy with our love. Hold out your sweet pink mouth and take my best kisses.

**19. 25 C.** 1899-08-26 · bpt6k7622599w · shift 1, 25 letters · 9/9. « V[ous] parlerai de qq. chose p[our] n[otre] fils. Bons baisers » I shall speak to you of something for our son. Good kisses.

**20. Néva** 1899-09-27 · bpt6k7622631n · each word backwards · 17/17. « Navré par let[tre]. Accep[te] pa[s] reproch[e]. Si n[e] pui[s] v[ous] voir Paris, irai pa[s]. Méchante ! Bon baiser » Heartbroken by your letter. I do not accept the reproach. If I cannot see you in Paris I shall not go. Wicked girl! A good kiss.

**21. Néva** 1899-11-11 · bpt6k76226767 · each word backwards · 13/13. « Lett[re] Paris depuis lundi. Merci lett[re] gentil[le]. Pense à vous. Ennuie beaucoup. Mille baisers » Letter in Paris since Monday. Thank you for the kind letter. I think of you. Very bored. A thousand kisses.

**22. Néva** 1899-11-18 · bpt6k7622683c · each word backwards · 15/15. « Pas reçu let[tre]. Suis-je oublié ? Languis davant[age]. Fixe-moi voyage Paris. Aime touj[ours]. Mil[le] baiser[s] » No letter received. Am I forgotten? I pine all the more. Fix the Paris trip for me. Love always. A thousand kisses.

**23. B. J. M.** 1899-11-29 · bpt6k76226945 · shift 1, 25 letters · 5/5. « Impos[sible] me perdre. Je suis ton tien et je t'adore » Impossible to lose me. I am all yours and I adore you.

**24. Névr. (Néva)** 1899-12-09 · bpt6k76227043 · each word backwards · 7/7. « Let[tre] Paris. Irai sûr 1e semai[ne] janv[ier]. Mil[le] baisers » Letter in Paris. I shall surely go in the first week of January. A thousand kisses.

**25. 25 C.** 1899-12-16 · bpt6k76227117 · shift 1, 25 letters · 17/17. « Ma jolie ailée [aimée?], ma sensitive adorée, mon idole, mon amour et m[on] amie, je veux te le redire enc[ore] et touj[ours]: mon amour est t[ou]te ma vie ... la diffic[ulté] de n[ous] rencont[rer] ... redis-m[oi] b[ien] ce q[ue] je n[e] m[e] lasse p[as] d'ent[endre] ... Bons baisers » My pretty winged one [beloved?], my sensitive adored one, my idol, my love and my friend, I want to say it again and always: my love is my whole life ... the difficulty of meeting ... tell me again what I never tire of hearing ... Good kisses.

**26. Néva** 1899-12-23 · bpt6k76227184 · each word backwards · 10/10. « Arrive Paris 30 matin. Écris avenue Opéra. Fixer rendez-vous. Mil[le] baisers » Arriving in Paris on the morning of the 30th. Write to avenue de l'Opera. Fix a meeting. A thousand kisses.

**27. 20.** 1899-12-23 · bpt6k76227184 · shift 11, 25 letters · 8/8. « Sois pas triste si aimée. Ami aura lettre » Don't be sad if you are loved. Your friend will have a letter.

**28. B. J. M.** 1899-12-23 · bpt6k76227184 · shift 1, 25 letters · 4/4. « Comm[en]t va Malia ? Suis ton tien, tu sais. 21 » How is Malia? I am all yours, you know. 21.

**29. D. 11.** 1899-12-27 · bpt6k76227221 · shift 1, 25 letters · 33/33. « Ai reçu ta lettre, mais ai rien vu dans Journal de samedi. Ne sachant ce que je dois faire, irai pas Paris cette semaine. Fais-moi savoir quand je devrai y aller. Baisers » Got your letter, but saw nothing in Saturday's Journal. Not knowing what I should do, I won't go to Paris this week. Let me know when I should go. Kisses.

**30. B. B. B.** 1902-10-15 · bpt6k7626105p · shift 1, 25 letters · 6/6. « ... Av[ais] besoin de consolation, m[on] amour ... M[on] chéri est à l'abri de t[ou]t ... quand ils touch[ent] à mon rêve. À t[oi] ... pour la vie ... T'env[oie] m[e]s baise[rs]. Hélas ! c'est le vide » ... I needed comfort, my love ... My darling is safe from everything ... when they touch my dream. Yours for life ... I send you my kisses. Alas, it is the void.

**S1. H. L. 35** 1895-08-17 · bpt6k7621150z · shift 17, 26 letters · 27/27. « À plein coeur t'ador[e] et te voudr[ais]. C'est mon tour de souffr[ir]. Rassur[e]-toi pour l'avenir ; il me paraît très inquiétant. Merc[i] let[tre] et fl[eurs]. Lèvr[es] partout » With a full heart I adore you and want you. It is my turn to suffer. Be reassured about the future; it seems very worrying to me. Thanks for the letter and flowers. Lips everywhere.

**S2. R.** 1899-05-06 · bpt6k7619179n · figures for letters · 18/20. « Émotion. Maladie guéri[e]. Système en sûreté. [Dis-moi ?] deux mots sur toi, sur ma femme. Verrons après pour prendre dispositions » Emotion. Illness cured. System safe. [Tell me?] two words about you, about my wife. We shall see afterwards about making arrangements.

**S3. B. J. M.** 1899-12-16 · bpt6k76227117 · shift 1, 25 letters · 3/3. « Jeud[i] rien ! Ne crois rien sans moi. Je t'adore » Thursday nothing! Believe nothing without me. I adore you.

**S4. Nice** 1902-10-15 · bpt6k7626105p · shift 1, 25 letters · 1/1. « Suis b[ien] rassuré[e] p[our] NT et NN, tr[ès] cont[ent]... » I am quite reassured about NT and NN, very pleased....

**S5. Nice** 1902-10-15 · bpt6k7626105p · shift 1, 25 letters · 1/1. « Esp[ère] pouv[oir] all[er] ch[ez] n[ous] jeudi ... à moins empêch[ement] sér[ieux] » Hope to be able to go to our place on Thursday ... unless seriously prevented.

**S6. No signature** 1895-02-16 · bpt6k76206437 · atbash, 26 letters · 4/5. « [Bacr], Avignon 63, compagnie 4, semper idem » [Bacr], Avignon 63, company 4, semper idem (always the same).

**S7. XUM.** 1895-11-30 · bpt6k7621255c · vowels and consonants shifted apart (vowels +2, 19 consonants -2) · 2/2. « J'at[tends], tr[ès] inq[uiet]. Mil[le] baiser[s], m[a] m[ignonne] ch[érie]. Cour[age], n[e] m'oub[lie] p[as] » I am waiting, very anxious. A thousand kisses, my dear darling. Courage, do not forget me.

**S8. Iris** 1899-11-11 · bpt6k76226767 · each word backwards · 21/24. « Merc[i] let[tre]. Pet[it] pr[ince] embr[asse] fol[lement] ouist[iti] ado[ré]. Tr[ès] tris[te]. [dem. souv. cer.] ; je t'aime ; ne peu[x] viv[re] s[ans] t[oi]. Fo[ls] bais[ers], pet[ite] Mimi » Thank you for the letter. Little prince madly kisses his adored marmoset. Very sad. [...]; I love you; I cannot live without you. Mad kisses, little Mimi.

**S9. Iris** 1899-11-18 · bpt6k7622683c · each word backwards · 38/44. « P[etit] pr[ince] rem[ercie] b[ien] p[our] tr[ès] mig[nonne] let[tre] et b[ons] bais[ers] ; ne p[eut] viv[re] pl[us] l[on]g[temps] s[an]s Bé[bé] cher. Voud[rait] emb[rasser] long[uement] s[es] ye[ux] et s[es] lèv[res] dél[icieuses] et mour[ir] ap[rès] ; je t'aim[e] ! ma cher[ie]. [s.] lundi [m. err.] a [emp. éc. merc.] F[ols] bai[sers], Mimi » Little prince thanks you for the very sweet letter and good kisses; cannot live much longer without dear Baby. Would like to kiss your eyes and delicious lips at length, and die after; I love you, my darling. [...] Monday [...]. Mad kisses, Mimi.

**S10. B. J. M.** 1899-11-11 · bpt6k76226767 · shift 1, 25 letters · 2/2. « Rien ! Amiens et non « amie » dans Journal du 4 » Nothing! "Amiens" and not "friend" in the Journal of the 4th.

**S11. B. J. M.** 1899-11-04 · bpt6k76226693 · shift 1, 25 letters · 11/11. « Tiens ferme. Je t'ad[ore]. Suis Paris pour Amiens [printed: amie]. Reçu velours. Pl[us] q[ue] j[amais] je suis à toi » Hold firm. I adore you. I am in Paris, for Amiens. Velvet received. More than ever I am yours.

**S12. B. J. M.** 1899-11-08 · bpt6k76226730 · shift 1, 25 letters · 1/1. « Prends lettre tr[ès] urg[ente] gare. B. J. M. 20 » Collect a very urgent letter at the station. B. J. M. 20.

**S13. B. J. M.** 1899-11-15 · bpt6k76226804 · shift 1, 25 letters · 2/2. « Courage, va, je t'ad[ore] si bien. Lett[re] attendra » Courage, I adore you so well. The letter will wait.

# 6. What is open

- **No. 25.** The print gives *bjmff*, "ailée" (winged). "Aimée" (beloved) would be *bjnff*, one letter away.
- **S2.** "d13 731" gives no word as printed; *dis-moi* needs two corrections.
- **S6.** "Bacr" may be a name; it is counted as unread.
- **S8.** "med. vuos. rec." gives *dem. souv. cer.*, whose expansion is not settled.
- **S9.** The end, "s. lundi m. err. a emp. éc. merc.", is only partly understood.

# 7. How the later notices were read

- **S1.** "irttli" is *irjjli* with two letters misprinted: *rassur[e]-toi*. Version 1 left it open.
- **S6.** The print has "2 wvn", *2 dem*. In the reversed alphabet *i* is written *r*, and a handwritten *r* is easily set as 2: *rwvn* is *idem*, and the phrase is *semper idem*.
- **S7.** "Kuj xiuqop" becomes *mil baiser* when each vowel moves two places back in a, e, i, o, u and each consonant two places forward among the nineteen consonants without W and Y. "Mille baisers" is the commonest phrase of the column. The key rests on these nine letters only.
- **S8 and S9.** "Iris" writes in the same way in 1900, where "tep. rP." is *pet[it] pr[ince]* for the writer. That settles "tep. rp." and "P. rp." here.
- **S10.** The notice corrects S11, printed on 4 November 1899: "Suis Qbsjt pour bnjf, sfdfv. xfmpvst", *Suis Paris pour amie, reçu velours*. The corrected word, "bnjfst", decodes as *amiers*; with one letter changed (*bnjfot*) it is *Amiens*, a town known for its velvet.
- **B. J. M.** has one more coded notice this month, on 22 November ("Reçu. Jeudi p[ar] poste de Reims 3 savons av[ec] mot"). CypherSolver lists it with its shifted text (no. 10171), so it is not counted here.

# 8. Limits

- The list was drawn from OCR text, so badly damaged notices are missing. The total is not a count of all coded notices of these years.
- About one in nine of the words read depends on mending a misprint; all are marked in the data.
- The embargoed Lorin dataset could not be checked, so no claim is made that nobody has read these notices before, only that no reading was found.
- No newspaper images are reproduced. Every notice can be checked on Gallica from its identifier.

# Data

`readings_1895-1902.tsv` holds the coded words, keys, mended and open words, readings and translations; `check.py` recomputes every figure in section 4.

# Versions

v3 (29 December 2026): three notices by "B. J. M." added (S11 to S13); S10 now rests on the page image of 4 November. No reading has changed. v2: 10.5281/zenodo.25755452.

v2 (29 December 2026): five notices added (S6 to S10) and S1 completed; no other reading has changed. v1: 10.5281/zenodo.25755017.
