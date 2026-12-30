---
title: "\"As-tu pu lire *neurasthénie* ?\": 70 coded personal notices by two correspondences in *Le Journal* (Paris), 1901–1902, read from the page images"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 30 December 2026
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

The Paris daily *Le Journal* printed private messages in its "Petite correspondance" column. Lovers who feared discovery put the dangerous words into cipher. This paper gives 70 such notices from two long correspondences, transcribed from images of the newspaper pages: 63 by a couple who signed "8. M. E.", "Nice" and "M. E." (10 January 1901 to 9 December 1902), and seven by "Jean" (29 September to 3 December 1901). Of 219 coded words, 215 are read (98.2%). The keys give 198 of the 219 letter for letter as printed (90.4%); 17 more are read as misprints, and every one is listed. In 69 notices every coded word is read. One, by Jean, is read only in part (5 of 9 words).

Read in order, the notices of the couple tell a story: a rented room, a broken-down motor car, a scandal turned aside, a doctor who diagnoses neurasthenia, a man who has not smoked for four days. On 24 December 1901 the compositor garbled the coded word for the diagnosis. Two days later the writer asks, in the same cipher: "Were you able to read *neurasthénie*?"

# 1. Source

The notices were found in the text of the dataset PleIAs/French-PD-Newspapers (Hugging Face) for *Le Journal*, January 1901 to January 1903, by searching for the signatures and for words that turn into French under the keys of these writers. Every notice was then transcribed from the page image at Gallica, 29 and 30 December 2026. It is identified by the Gallica identifier of its issue (add it to https://gallica.bnf.fr/ark:/12148/ to open the issue). No newspaper images are reproduced.

# 2. Earlier work

- **Mark V. Prizmic**, earlier papers on *Le Journal*: 1902 (Zenodo 10.5281/zenodo.25756024, first version 27 December 2026), January to June 1901 (10.5281/zenodo.25754556), 1895–1899 and 1902 (10.5281/zenodo.25756382), July to December 1901 (10.5281/zenodo.25758043) and 1900 (10.5281/zenodo.25751125). They contain other notices with these signatures, and the keys used here. None of the 70 is in them.
- **Bryce Adams**, CypherSolver issue #4972, 29 December 2026, 08:41 UTC (the newspaper is reserved for him in CypherSolver's catalogue until 12 January 2027), published the two keys of the couple and read two of their notices: "8 ME." of 25 May 1901 (bpt6k7628814p) and "M. E. — Ch. A." of 20 August 1902 (bpt6k7626049h). Those two are his. They are not counted or edited here. In the first she is told to say that she is in touch with a lady about piano lessons for her daughter.
- **CypherSolver** (D. Bourdeau and contributors), commit 4c95ad075. The folder research/ audit_2026-12-13_french_shifts lists several passages from the same newspaper pages with machine-shifted text; some cover notices given here (among them nos. 21, 33, 34 and 43), but its single shifts do not read them, because the words are also reversed. The folder targets/mejournal1901 holds Adams's two notices.
- **Malcolm Werchota**, `cipher-ads-paris-marseille-1893-1905` (commit 801eb0c): none of the 70.
- **Other searches**, 30 December 2026, 00:25 to 01:10 UTC and again 01:23 to 01:30 UTC: all 94 CypherSolver issues that B. Adams had opened by 00:43 UTC, searched for the identifiers of all newspaper issues used here (the four he opened later are from *Le Figaro*); the pull requests; the AI Decipherment Register (full file); Zenodo; GitHub-wide code search for coded words; the repositories of six other solvers; two web searches. Nothing else was found on these notices. Zenodo 25693905 (L.-M. Lorin, transcriptions of small advertisements in the French press, 1878–1904) is under embargo until 14 February 2027 and could not be compared. On French cipher advertisements in general see Dunin, Müller and Schmeh (*Le Figaro*, 1875–1897).

# 3. Keys and scoring

| Key | Rule | Words |
|---|---|---|
| A | each letter 2 back in the alphabet without W, then the word read backwards | 121 |
| B | each letter 1 back in the same alphabet | 31 |
| C | 1 back, then the word read backwards | 19 |
| R | the word written backwards | 48 |

The couple used mainly key C until April 1901, key A from then on, and key B more and more from May 1902. Two keys can stand side by side in one notice (nos. 13, 47, 63). Even single letters may be coded: "Px pqd ti. D." is "Un bon gr[os] b[aiser]" (no. 26). Jean writes some words backwards and drops the vowels of others (*cepdt*, *expdr*, *séprtn*).

**Counting.** Only coded words are counted. For Jean these are the words written backwards. "Read" means that the word gives French that fits the sentence. u and v count as one letter, because the writers use them so. `check.py` applies the keys to the text *as printed* and lists every word that does not come out exactly.

**Second reading.** The strips were transcribed and decoded a second time, blind to the first reading. The two agree on all words counted as read, apart from the expansions marked (?).

**The French text** expands the abbreviations. Expansions are proposals; (?) marks the doubtful ones, … and […] what is not understood.

# 4. The story

**The couple.** He signs "R.", she is "M. E." or "A.". They have a place of their own, "chez nous", with a concierge who forwards letters; a go-between, "NN"; and a meeting point, a carriage in the rue Monsieur. She travels to Nice, which becomes their password. On 22 September 1901 he is back after "13 days' delay, broken down in various places", finds four letters, and promises new wallpaper for the room (no. 22). Two days later he explains that "suspicions had to be turned aside as soon as they were born" and that he has avoided a scandal (no. 23). At Christmas he is ill: neurasthenia. He travels to Dijon and Lyon, writes that he has found "a little nest", and gives up smoking ("C'est terrible"). In March 1902 they quarrel and make peace. In the autumn she nurses his spirits: "I no longer doubt that you will complete my cure" (no. 58).

**B. R. G.** (no. 43) uses the same key, in the same issue as a "Nice" notice. It may be by the same hand: "our happiness, tarnished for a moment, will live again whole".

**Jean** writes, in the formal *vous*, to a lover who falls ill in October, and thinks of "my 2 treasures". On 26 November a letter has not come. On 3 December he explains: a notice in the newspaper "was turned to another use", and they must take a new name. No later coded notice signed Jean was found up to January 1903.

# 5. The notices

## A. Nice, 8. M. E., M. E.

**1. 8. M. E.** 10 January 1901 · bpt6k7628679b

8\. M. E. Merci p. t. aff. lett. Ne t'inq. p. C'est l. fvhjubg. B kvb. et b. not. ojubn. T. m. svpnb à t.

*Coded words:* fvhjubg = fatigue, kvb = auj, ojubn = matin, svpnb = amour.

*Merci pour ton affectueuse lettre. Ne t'inquiète pas, c'est la fatigue. Bien aujourd'hui et bien notamment (?) matin. Tout mon amour à toi.*

Thank you for your loving letter. Do not worry, it is tiredness. Well today … morning. All my love to you.

**2. 8. M. E.** 22 January 1901 · bpt6k7628691s

8\. M. E. Tte ma pensée tj à toi. Impos. pr moi passer chez nous auj. mardi, mais viens si tu peux mercredi 2 h. serai libre un instant. — Am. et ebjt.

*Coded words:* ebjt = bais.

*Toute ma pensée toujours à toi. Impossible pour moi de passer chez nous aujourd'hui mardi, mais viens si tu peux mercredi 2 h., serai libre un instant. Amitiés et baisers.*

My thoughts are always with you. I cannot come to our place today, Tuesday, but come if you can on Wednesday at 2; I shall be free for a moment. Love and kisses.

**3. 8. M. E.** 23 January 1901 · bpt6k76286926

8 M. E. — Impos. auj. 2 h., m. pour. all. qq. inst. 4 à 5 h. et ser. heur. t.v.p.un petit cbjt. Sin.à vend.Am.

*Coded words:* cbjt = bais.

*Impossible aujourd'hui 2 h., mais pourrai aller quelques instants 4 à 5 h. et serai heureux te voir pour un petit baiser. Sinon à vendredi. Amitiés.*

Impossible today at 2, but I can come for a few moments from 4 to 5 and shall be happy to see you for a little kiss. If not, until Friday. Love.

**4. 8. M. E.** 31 January 1901 · bpt6k76287009

8\. M. E. Aur. let. à t. remet. qd t. viend. fd sjpt. B. B.

*Coded words:* fd = ce, sjpt = soir.

*Aurai lettre à te remettre quand tu viendras ce soir. Bons baisers.*

I shall have a letter to give you when you come this evening. Kisses.

**5. 8. M. E.** 3 February 1901 · bpt6k7628703j

8\. M. E. Touj. s. nouv. Ttes m. pens. t. cherch. anxieus. Es-tu yvfjn ? Q.j.voud.pouv.all.t.v. Tt m.à t.

*Coded words:* yvfjn = mieux.

*Toujours sans nouvelles. Toutes mes pensées te cherchent anxieusement. Es-tu mieux ? Que je voudrais pouvoir aller te voir. Tout moi à toi.*

Still no news. All my thoughts go anxiously in search of you. Are you better? How I should like to be able to go and see you. All of me is yours.

**6. 8. M. E.** 7 February 1901 · bpt6k76287076

8\.M.E. Pas pu t'écr.hier. Heur.d.t'av.vue et d.t'av. fjsfvh. Mais qd pour.-je u'scnf ? Ttes m. seofu.

*Coded words:* fjsfvh = guerie, u' = t, scnf = embr, seofu = tendr.

*Pas pu t'écrire hier. Heureux de t'avoir vue et de t'avoir guérie. Mais quand pourrai-je t'embrasser ? Toutes mes tendresses.*

Could not write to you yesterday. Happy to have seen you and to have you well again. But when shall I be able to kiss you? All my tenderness.

**7. 8. M. E.** 28 February 1901 · bpt6k7628728c

8\. M. E. Bonj. m. b. fjsfid. Si t. viens auj. v. t. ufojn, ne viens q.v. 4 h.p.q.j. sois bm.Ttes m.seofu.et B.B.

*Coded words:* fjsfid = cherie, ufojn = minet, bm = la, seofu = tendr.

*Bonjour, ma bonne chérie. Si tu viens aujourd'hui voir ton minet, ne viens que vers 4 h. pour que je sois là. Toutes mes tendresses et bons baisers.*

Good day, my dearest. If you come today to see your pussycat, come only at about 4, so that I am there. All my tenderness and kisses.

**8. 8. M. E.** 21 March 1901 · bpt6k7628749j

8\. M. E. Pr. 2 lett. ch. n. ce mat.Je tach. y pass.10 h. Sinon tofjx v. NN auj. av. 3 h. Te les remettr. Am.

*Coded words:* tofjx = viens.

*Prends 2 lettres chez nous ce matin. Je tâcherai y passer 10 h. Sinon viens voir NN aujourd'hui avant 3 h. Te les remettra. Amitiés.*

Take 2 letters at our place this morning. I shall try to call there at 10. If not, come and see NN today before 3, who will hand them to you. Love.

**9. 8. M. E.** 14 April 1901 · bpt6k76287736

8\. M. E. Lett. 80. Enc. tt. fsufofq d. bonh. d. b. inst. pas. pr. d. t. tt m.cœ. va à t. B. B.

*Coded words:* fsufofq = penetre.

*Lettre 80. Encore tout pénétré du bonheur des bons instants passés près de toi, tout mon cœur va à toi. Bons baisers.*

Letter 80. Still filled with the happiness of the good moments spent near you, my whole heart goes to you. Kisses.

**10. 8 ME.** 26 April 1901 · bpt6k7628785d

8ME. M. A. ch. j'ai été b. contr. h. de te lais. al. gnxgu. M. cela n'arr. pl. A dem. Tend. B.

*Coded words:* gnxgu = seule.

*Mon amie chérie, j'ai été bien contrarié hier de te laisser aller seule. Mais cela n'arrivera plus. À demain. Tendres baisers.*

My dear love, I was very vexed yesterday at letting you go alone. But it will not happen again. Until tomorrow. Tender kisses.

**11. 8. M. E.** 29 April 1901 · bpt6k7628788n

8\. M. E. Lett. 80. Fmmjn tfttfseofu et B. B.

*Coded words:* Fmmjn = mille, tfttfseofu = tendresses.

*Lettre 80. Mille tendresses et bons baisers.*

Letter 80. A thousand tendernesses and kisses.

**12. 8. M. E.** 9 May 1901 · bpt6k76287981

8\. M. E. Pen. à t. s. ces. Att. t. bon. nouv. Souh. plais.et b.tps.— 3 Ukn v.ncptxql? T'env.tt m.fpgv.

*Coded words:* Ukn = lis, v. = t, ncptxql = journal, fpgv = tend.

*Pense à toi sans cesse. Attends tes bonnes nouvelles. Souhaite plaisir et beau temps. 3 (?). Lis-tu Journal ? T'envoie toute ma tendresse.*

I think of you without end. I await your good news. I wish you pleasure and fine weather. … Do you read the Journal? I send you all my tenderness.

**13. 8. M. E.** 18 May 1901 · bpt6k7628807j

8\. M. E. — Q. j. voud. pouv. t'écr. ! T. lett. d. merc. cep. si b. m'a enc. pei. T. renv. d. nouv. v. txqvgt. et qd j. t. ver. t. ser......... ukxth xfpghgf ! Vil. maladr. n. devr. t. p. mi soig. U. cjfo, m. aff. si suscep. et m. crop. en t ? T. ros, meurt. T. aut. fl. touj. bel. J. t'av. com. u. hort. bleu p. vend. arr. t. au m. p. m. don. soir. 28xf et j. t. pard. C'est vrai p. N. T. : l'occ. et si bel. ! Q. dit-on d. n. à Nice ? Am. et gr. B.

*Coded words:* v. = t, txqvgt = retour, ukxth = fruit, xfpghgf = defendu, xf = du, cjfo = bien.

*Que je voudrais pouvoir t'écrire ! Ta lettre de mercredi, cependant si bonne, m'a encore peiné. Tu renvoies de nouveau ton retour, et quand je te verrai tu seras … fruit défendu ! Vilaine maladroite, ne devrais-tu pas mieux soigner un bien, mon affection si susceptible, et ma croyance (?) en toi ? Tes roses meurent. Tes autres fleurs toujours belles. Je t'avais commandé un hortensia bleu pour vendredi. Arrange-toi au moins pour me donner soirée du 28 et je te pardonne. C'est vrai pour N. T. : l'occasion est si belle ! Que dit-on de nous à Nice ? Amitiés et gros baisers.*

How I wish I could write to you! Your letter of Wednesday, so kind all the same, hurt me again. You are putting off your return, and when I see you, you will be … forbidden fruit! Clumsy, naughty one, should you not take better care of a possession, my affection, so sensitive, …? Your roses are dying. Your other flowers are still beautiful. I had ordered you a blue hydrangea for Friday. At least arrange to give me the evening of the 28th and I forgive you. … What do they say of us in Nice? Love and big kisses.

**14. 8. M. E.** 21 May 1901 · bpt6k76288101

8\. M. E. Ai b. t. lett. d. sam. Dire q. t. ser. part. Nice qd t. lir. ceci et q. j. n. ver. q. d. 9 j. ! J'en tbhf. Cep. j'av. enc. esp. t'emb. u. min. 5 h. ch. n. ou t. v. ch. t. av. NT25 ! Enfin, ! Pat. ! M. désil.fin.bien.

*Coded words:* tbhf = rage.

*Ai bien ta lettre de samedi. Dire que tu seras partie [pour] Nice quand tu liras ceci et que je ne te verrai que dans 9 jours ! J'enrage. Cependant j'avais encore espéré t'embrasser une minute 5 h. chez nous ou te voir chez toi (…). Enfin ! Patience ! Mes désillusions finiront bien.*

I have your letter of Saturday safely. To think that you will have left for Nice when you read this, and that I shall not see you for 9 days! I am furious. And yet I had still hoped to kiss you for a minute at 5 at our place, or to see you at your home … Well! Patience! My disappointments will surely end.

**15. Nice.** 4 June 1901 · bpt6k76288242

Nice. A ce s. m. g. ME, m. ne upgky q. si prud. N. arr. ball. p. vend. ou sam. Ai t. ecu. Amitiés.

*Coded words:* upgky = viens, ecu = sac.

*À ce soir, ma gentille ME, mais ne viens que si prudent. N… arrive … (?) pour vendredi ou samedi. Ai ton sac. Amitiés.*

Until this evening, my sweet ME, but come only if it is safe. … for Friday or Saturday. I have your bag. Love.

**16. Nice.** 6 July 1901 · bpt6k7624120r

Nice. T. B. C. o. gkoc gktgje. Lis touj J. t. l. j.

*Coded words:* C. = a, o. = m, gkoc = amie, gktgje = cherie.

*Tendres baisers à mon amie chérie. Lis toujours Journal tous les jours.*

Tender kisses to my dear love. Keep reading the Journal every day.

**17. Nice.** 18 July 1901 · bpt6k7624132z

Nice. Changé. Je t'attend. ch. Gillet à 1 h. av. gtxvkqy. Irons déjeun. Suresnes. Am.

*Coded words:* gtxvkqy = voiture.

*Changé. Je t'attendrai chez Gillet à 1 h. avec voiture. Irons déjeuner Suresnes. Amitiés.*

A change. I shall wait for you at Gillet's at 1 with a carriage. We shall go to lunch at Suresnes. Love.

**18. Nice.** 24 July 1901 · bpt6k7624138f

Nice. Pr. lettr. ch. n. ét. reç. ttes m. tfpgv.

*Coded words:* tfpgv = tendr.

*Prends lettre chez nous. […] reçois toutes mes tendresses.*

Take the letter at our place. … receive all my tenderness.

**19. Nice.** 10 August 1901 · bpt6k7624155z

Nice. Ai retiré ta b. et gent. lett., sois tranq. A bient. m. ME gktgje T m. utgukcd et tt m. pens.

*Coded words:* gktgje = cherie, utgukcd = baisers.

*Ai retiré ta bonne et gentille lettre, sois tranquille. À bientôt, ma ME chérie. Tous mes baisers et toute ma pensée.*

I have collected your kind, sweet letter, be easy. Until soon, my dear ME. All my kisses and all my thoughts.

**20. Nice.** 12 August 1901 · bpt6k7624157s

Nice. — Ai ta b. lett. Merci. Sois tranq. sur tout. Part. touj. kfxgl. Dc à bient. Am. et tfpgv. B.

*Coded words:* kfxgl = jeudi, tfpgv = tendr.

*Ai ta bonne lettre. Merci. Sois tranquille sur tout. Pars toujours jeudi. Donc à bientôt. Amitiés et tendres baisers.*

I have your kind letter. Thank you. Be easy about everything. I still leave on Thursday. So, until soon. Love and tender kisses.

**21. Nice.** 13 August 1901 · bpt6k76241586

Nice. Désolé ! Gtxvkqy guuce. Suis ch. n. Tt rangé. A bient. Kctxc ktv. T. B.

*Coded words:* Gtxvkqy = voiture, guuce = casse, Kctxc = aurai, ktv = tri.

*Désolé ! Voiture cassée. Suis chez nous. Tout rangé. À bientôt. Aurai tri[cycle]. Tendres baisers.*

So sorry! The car has broken down. I am at our place. Everything put away. See you soon. I shall have the tricycle. Tender kisses.

**22. Nice.** 22 September 1901 · bpt6k7624198q

Nice. — Rentré seult auj. sam. ap. mille enn. et 13 j. d. ftcvgt pg gppcr d. div. pays, j'ai couru ch. n. où j. tr. t. 4 lett. Merci m. ME. ch. d. t. b. aff. q. j. n'av. esp. apr. tant d'épr. où j'ai souff. aut. q. t. et p.-êt. pl. d. gêne, d. lut. cont. N. p. t. q. n. l'as p. compr., d. sentim. contr. inexpr. et d. jal. ter. q. m'aur. aus. éloi. d. t. si j. n'av. p. apprécié et fait passer t. cœ. av. tout !! Tt c. q. t. m. dis si b. d. t. lett. je l'ai épr., et pire enc. ! Les mouv. d'hum. q. t. m. repr. av. rais., d. mm. q. t. état nerv. à t. n'ét. q. l. reflet d. n. souff. M. n. aff. a heur. résisté à tt. Et qd n. aur. b. soul. n. cœ. en n. les ouv. sincèr. il n. n. rest. d. t. cel. q. l. souv. d'un mauv. rê. Oh ! je ser. heur. d. t. retr ! Je vais fai. chang. l. pap. d. n. ch. p. qu'il s. pl. dig. d. t. Heur. d'av. d. b. nouv. de t. gvkvgr I. Don.-lui l. B. q. t. m. dest., m. garde-m'en qq.-uns, des vrais, de nos b. com. je t. garde tt ce qu'il peut y av. d. bon d. l. miens.

*Coded words:* ftcvgt = retard, pg = en, gppcr = panne, gvkvgr = petite.

*Rentré seulement aujourd'hui samedi après mille ennuis et 13 jours de retard, en panne dans divers pays, j'ai couru chez nous où j'ai trouvé tes 4 lettres. Merci, ma ME chérie, de ta bonne affection que je n'avais [plus] espérée après tant d'épreuves où j'ai souffert autant que toi et peut-être plus, de gêne, de luttes continuelles (…), de sentiments contraires inexprimés et de jalousies terribles qui m'auraient aussi éloigné de toi si je n'avais pas apprécié et fait passer ton cœur avant tout !! Tout ce que tu me dis si bien dans ta lettre je l'ai éprouvé, et pire encore ! Les mouvements d'humeur que tu me reproches avec raison, de même que ton état nerveux à toi, n'étaient que le reflet de nos souffrances. Mais notre affection a heureusement résisté à tout. Et quand nous aurons bien soulagé nos cœurs en nous les ouvrant sincèrement il ne nous restera de tout cela que le souvenir d'un mauvais rêve. Oh ! je serai heureux de te retrouver ! Je vais faire changer le papier de notre chambre pour qu'il soit plus digne de toi. Heureux d'avoir de bonnes nouvelles de ta petite I. Donne-lui les baisers que tu me destines, mais garde-m'en quelques-uns, des vrais, de nos bons, comme je te garde tout ce qu'il peut y avoir de bon dans les miens.*

Back only today, Saturday, after a thousand troubles and 13 days late, broken down in various places, I ran to our place, where I found your 4 letters. Thank you, my dear ME, for your kind affection, which I had no longer hoped for after so many trials, in which I suffered as much as you and perhaps more … Everything you tell me so well in your letter I have felt, and worse! … But happily our love has withstood everything. And when we have opened our hearts to each other, nothing will be left of all this but the memory of a bad dream. … I am going to have the wallpaper of our room changed, so that it is worthier of you. Glad to have good news of your little I. Give her the kisses you mean for me, but keep a few of them for me, real ones, …

**23. Nice.** 24 September 1901 · bpt6k7624200b

Nice. — M. b. M E c'est av. u. vive émot. q. j. viens d. rel. enc. t. lett. Q. j. voud. pouv t'.écr. p. j rep. longt. ! El. m'a f. beauc. d. pei. M. j. t'exc. car n'ay. p. vu t. le dang. qu'a couru n. ch. vgtegu tu n'as pu compr. l. rais. maj. q. souv. m. fais. agir. Il fal. b. dét. l. upqerxqu dès l. naiss. Et j. n. pouv. te parl. libr. T. espr. troub. et dérouté a pr. m. cond. p. d. l'indif. Pourt. t. devr. b. m. conn. et sav. q. t[t] m. est à t. et q. tt m. act. mm cel. q. t. semb. incompréh. n'ont q. 2 buts : toi d'ab. ta sécur. et t. bonh. puis ens. me rapr. d. t. de pl. pos. — Qu'aur. t. dit si j. n'av. p. évité l. scand. q. menaç. ? Compr. dc q. j. n'ai pu t. bles. qu'invol. Moi aus. j'ai eu d. cruel. bles. Je t. l. dir. et t. l. eff. av. t. B. n'est c[e] p. m. M E ? A bient. j'esp. Paris est vide s. t. je dois repart. dim. p. 1 j. ou 2, m. j. n'ir. q. si t. n'es p. là. Tps lg. Ecr. m. b. vite et reç. tt l. T. d. t. R q. t'att.

*Coded words:* vgtegu = secret, upqerxqu = soupcons.

*Ma bonne ME, c'est avec une vive émotion que je viens de relire encore tes lettres. Que je voudrais pouvoir t'écrire pour y répondre longuement ! Elles m'ont fait beaucoup de peine. Mais je t'excuse car, n'ayant pas vu tout le danger qu'a couru notre cher secret, tu n'as pu comprendre les raisons majeures qui souvent me faisaient agir. Il fallait bien détourner les soupçons dès leur naissance. Et je ne pouvais te parler librement. Ton esprit troublé et dérouté a pris ma conduite pour de l'indifférence. Pourtant tu devrais bien me connaître et savoir que tout moi est à toi et que tous mes actes, même ceux qui te semblent incompréhensibles, n'ont que 2 buts : toi d'abord, ta sécurité et ton bonheur, puis ensuite me rapprocher de toi le plus possible. Qu'aurais-tu dit si je n'avais pas évité le scandale qui menaçait ? Comprends donc que je n'ai pu te blesser qu'involontairement. Moi aussi j'ai eu de cruelles blessures. Je te les dirai et tu les effaceras avec tes baisers, n'est-ce pas, ma ME ? À bientôt j'espère. Paris est vide sans toi, je dois repartir dimanche pour 1 jour ou 2, mais je n'irai que si tu n'es pas là. Temps long. Écris-moi bien vite et reçois toutes les tendresses de ton R. qui t'attend.*

My dear ME, it is with deep feeling that I have just read your letters again. How I wish I could write to you and answer at length! They gave me much pain. But I forgive you, for, not having seen all the danger our dear secret has run, you could not understand the weighty reasons that often made me act. Suspicions had to be turned aside as soon as they were born. And I could not speak to you freely. … all my acts, even those that seem to you beyond understanding, have only 2 aims: you first, your safety and your happiness, and then to bring me as near to you as possible. What would you have said if I had not avoided the scandal that threatened? … I too have had cruel wounds. I shall tell you them and you will wipe them away with your kisses, will you not, my ME? … Paris is empty without you …

**24. Nice.** 29 September 1901 · bpt6k7624205d

Nice. Bon voy .m. M.E. ch. T. R. t'att. av. tt s. fpgv.

*Coded words:* fpgv = tend.

*Bon voyage, ma ME chérie. Ton R. t'attend avec toute sa tendresse.*

A good journey, my dear ME. Your R. awaits you with all his tenderness.

**25. Nice.** 7 October 1901 · bpt6k7624213z

Nice. Ai t. lett. et bleu. Déso. seul ch. n. N'ét. p lib. lun. m. y. ser. qd mm. Ai t. bes. d. t. tfpgv ! B.

*Coded words:* tfpgv = tendr.

*Ai ta lettre et ton bleu. Désolé, seul chez nous. N'étais pas libre lundi mais y serai quand même. Ai tant besoin de ta tendresse ! Baisers.*

I have your letter and your express note. Desolate, alone at our place. Was not free on Monday but shall be there all the same. I so need your tenderness! Kisses.

**26. Nice.** 7 November 1901 · bpt6k7624244h

Nice. Px pqd ti.D.m.M.E.ch.Ser.10 h.1/2.As let. Am.

*Coded words:* Px = un, pqd = bon, ti. = gr, D. = b.

*Un bon gros baiser, ma ME chérie. Serai 10 h. 1/2. As lettre. Amitiés.*

A good big kiss, my dear ME. I shall be there at 10.30. There is a letter for you. Love.

**27. Nice.** 21 November 1901 · bpt6k7624258j

Nice. Merci m. M. E. ch. Ta tfpgv. m'a xfpgt l. paix d. cœ. et le jpqd. Tte m. gky et m. pens. s. à t.T.B.

*Coded words:* tfpgv = tendr, xfpgt = rendu, jpqd = bonh, gky = vie.

*Merci, ma ME chérie. Ta tendresse m'a rendu la paix du cœur et le bonheur. Toute ma vie et ma pensée sont à toi. Tendres baisers.*

Thank you, my dear ME. Your tenderness has given me back peace of heart and happiness. All my life and my thoughts are yours. Tender kisses.

**28. Nice.** 29 November 1901 · bpt6k76242663

Nice. N. t'inq. p. p. moi. J'approuv.prud.m.spctv.m. s. kqv p.u.bleu.Ir.ch.n.c.mat.et c. s. T.B.m.M.E.

*Coded words:* spctv = tranq, kqv = toi.

*Ne t'inquiète pas pour moi. J'approuve prudence, mais tranquillise-moi sur toi par un bleu. Irai chez nous ce matin et ce soir. Tendres baisers, ma ME.*

Do not worry about me. I approve of caution, but set my mind at rest about you with an express note. I shall go to our place this morning and this evening. Tender kisses, my ME.

**29. Nice.** 1 December 1901 · bpt6k7624268x

Nice. Vois urgent rez-de-ch. 14. Av. Gpkco. T. B.

*Coded words:* Gpkco = maine.

*Vois, urgent, rez-de-chaussée, 14, avenue [du] Maine. Tendres baisers.*

See, it is urgent, the ground floor at 14, avenue du Maine. Tender kisses.

**30. Nice.** 14 December 1901 · bpt6k7624281s

Nice. — Ta vpqo. est réparée. A ce s. T B m M E.

*Coded words:* vpqo = mont.

*Ta montre est réparée. À ce soir. Tendres baisers, ma ME.*

Your watch is mended. Until this evening. Tender kisses, my ME.

**31. Nice.** 24 December 1901 · bpt6k76242915

Nice. B. Noël m. M. E. Venu mang. 1 choc. Ai vu méd. A dit q. c'est l. gkpkjvuetxgt. T'écr. longemt p. r. Aepcp à nos init. Vais prob. tkvtcr qq. j. Rien de grave. Ecr.-m. ch. n. s. t'inq. d. rien. T. B. m. ch.

*Coded words:* gkpkjvuetxgt = neurasthenie, Aepcp = nancy, tkvtcr = partir.

*Bon Noël, ma ME. Venu manger 1 chocolat. Ai vu médecin. A dit que c'est la neurasthénie. T'écris longuement poste restante Nancy à nos initiales. Vais probablement partir quelques jours. Rien de grave. Écris-moi chez nous sans t'inquiéter de rien. Tendres baisers, ma chérie.*

Merry Christmas, my ME. Came to eat 1 chocolate. Have seen the doctor. He said it is neurasthenia. I am writing to you at length, poste restante, Nancy, under our initials. I shall probably go away for a few days. Nothing serious. Write to me at our place and do not worry about anything. Tender kisses, my dear.

**32. Nice.** 25 December 1901 · bpt6k7624292k

Nice. Esp. t. b. nouv. dem. Te dir. dem. dét. si j. utcr. NN f. difficult. Tris. s. t.,m.suis bien.Tend.

*Coded words:* utcr = pars.

*Espère tes bonnes nouvelles demain. Te dirai demain détails si je pars. NN fait difficultés. Triste sans toi, mais suis bien. Tendresses.*

I hope for good news of you tomorrow. I shall tell you the details tomorrow if I leave. NN is making difficulties. Sad without you, but I am well. Fondly.

**33. Nice.** 26 December 1901 · bpt6k76242930

Nice. — As-tu pu lire gkpgjvuctxgp ? Vais tr. b. — Gl utcr r. pqlkf et pqan. — Kctfpgkygt n. 30. Ecr. M. qd mm ch. n. — La conc. m'env. let. Ne t'env. let. Aepcp q. si t. me le dis. Ai trouvé pet. fkp b. placé q. t. plaira. Am. t. b. m. ME ch., sois b. heur. et BB d. t. R.

*Coded words:* gkpgjvuctxgp = neurasthenie, Gl = je, utcr = pars, r. = p, pqlkf = dijon, pqan = lyon, Kctfpgkygt = reviendrai, Aepcp = nancy, fkp = nid.

*As-tu pu lire « neurasthénie » ? Vais très bien. Je pars pour Dijon et Lyon. Reviendrai [avant le] 30. Écris-moi quand même chez nous. La concierge m'enverra lettres. Ne t'enverrai lettres à Nancy que si tu me le dis. Ai trouvé petit nid bien placé qui te plaira. Amitiés, très bonne ma ME chérie, sois bien heureuse et bons baisers de ton R.*

Were you able to read "neurasthenia"? I am very well. I am leaving for Dijon and Lyon. I shall be back … 30. Write to me at our place all the same. The concierge will send me the letters. I shall send letters to you at Nancy only if you tell me to. I have found a little nest, well placed, that you will like. …

**34. Nice.** 26 December 1901 · bpt6k76242930

Nice. — Ai t. b. lett. et heur. d. t. sav. si heur. n. suis p. tris. — J. m soi. et m. trou. déjà moins zxgxtgp. Esp. q. t. m retr ktgxi. Sois de b. heure. — Ne sais enc. si j. pour. tkvtcr. TmB.

*Coded words:* zxgxtgp = nerveux, ktgxi = gueri, tkvtcr = partir.

*Ai ta bonne lettre et heureux de te savoir si heureuse, ne suis plus triste. Je me soigne et me trouve déjà moins nerveux. Espère que tu me retrouveras guéri. Sois de bonne heure. Ne sais encore si je pourrai partir. Tous mes baisers.*

I have your kind letter and, glad to know you so happy, am no longer sad. I am looking after myself and already find myself less nervous. I hope you will find me cured. … I do not yet know if I can leave. All my kisses.

**35. Nice.** 28 December 1901 · bpt6k7624295t

Nice. — C'est tx5 m. cela ira. C'est p.t. m. M.E.q.j. le fais. J'esp. q. t. m'encour. t. mm. à persév.Relis.Vous êtes ku gknql.q.gv. dira b.m.pens.et m. am.

*Coded words:* tx5 = dur, ku = si, gknql = jolie, gv = te.

*C'est dur mais cela ira. C'est pour toi, ma ME, que je le fais. J'espère que tu m'encourageras toi-même à persévérer. Relis « Vous êtes si jolie » qui te dira bien mes pensées et mon amour.*

It is hard but it will be all right. It is for you, my ME, that I am doing it. I hope you will yourself encourage me to keep on. Read again "Vous êtes si jolie", which will tell you my thoughts and my love.

**36. Nice.** 31 December 1901 · bpt6k76242982

Nice.Esp.trouv.let.d.t.lun. pqrn. L. conc. d. m'l.env. p. r. Ser.ret.mar. Gl p. kc r. goxh ukxrgf.4 j. C'est Gndkttgv. Et l. tps est lg., s. nouv. d. t. dep. m. dép. Et ne t'inq. p. d. m. J. v. aus. b. que poss. — T. B.

*Coded words:* pqrn = lyon, Gl = je, p. = n, kc = ai, r. = p, goxh = fume, ukxrgf = depuis, Gndkttgv = terrible.

*Espère trouver lettre de toi lundi, Lyon. La concierge doit me l'envoyer poste restante. Serai de retour mardi. Je n'ai pas fumé depuis 4 jours. C'est terrible. Et le temps est long, sans nouvelles de toi depuis mon départ. Et ne t'inquiète pas de moi. Je vais aussi bien que possible. Tendres baisers.*

I hope to find a letter from you on Monday at Lyon. The concierge is to send it on to me poste restante. I shall be back on Tuesday. I have not smoked for 4 days. It is terrible. And time is long, without news of you since I left. And do not worry about me. I am as well as can be. Tender kisses.

**37. Nice.** 3 January 1902 · bpt6k7626564x

NICE. — Agré. surp d. t. b. souh. d. l. J. Tu con. l. mi. m. M. E. ch. M. j. n'ai p. trouv. ch. n. d'aut. let. q. l. 3 q. t. sais, d. 24, d. 25 et d. 28. Si une aut. égarée ce q. est poss. en c. mom., écr. m. Nice d. double envel. au J. av. un mot p. m'avert. m. n. t'inq. p. T. let. NN. tr. b. accueil. m'a f. plai. Heur. t. sav. si heur. m. ai moral b. abattu d. l'abs. d. m. nkgnqu à m. et d. m. priv. Enfi. à bient. maint. Aur. let. P. r. Av. B. As t. lu ceci ? T. et b. B.

*Coded words:* nkgnqu = soleil.

*Agréable surprise de tes bons souhaits dans le Journal. Tu connais les miens, ma ME chérie. Mais je n'ai pas trouvé chez nous d'autres lettres que les 3 que tu sais, du 24, du 25 et du 28. Si une autre égarée, ce qui est possible en ce moment, écris-moi « Nice » dans double enveloppe au Journal avec un mot pour m'avertir, mais ne t'inquiète pas. Ta lettre NN, très bon accueil, m'a fait plaisir. Heureux te savoir si heureuse, mais ai moral bien abattu de l'absence de mon soleil à moi et de mes privations. Enfin, à bientôt maintenant. Auras lettre poste restante, avenue B. As-tu lu ceci ? Tendres et bons baisers.*

A pleasant surprise, your good wishes in the Journal. You know mine, my dear ME. But I found no other letters at our place than the 3 you know of, of the 24th, the 25th and the 28th. If another has gone astray, which is possible just now, write to me as "Nice" in a double envelope at the Journal, with a word to warn me, but do not worry. … Glad to know you so happy, but my spirits are very low from the absence of my own sun and from my privations. Well, until soon now. …

**38. Nice.** 7 January 1902 · bpt6k7626568k

Nice. Ton ret. ser.bienv.T'att.av. voit. rue Txgkupqo 4 h.1/2 à 5 h.1/2,et non p.ch.n.3 h.Ne viensq.si forc.

*Coded words:* Txgkupqo = monsieur.

*Ton retour sera bienvenu. T'attendrai avec voiture rue Monsieur 4 h. 1/2 à 5 h. 1/2, et non pas chez nous 3 h. N'y viens que si forcée.*

Your return will be welcome. I shall wait for you with a carriage in the rue Monsieur from 4.30 to 5.30, and not at our place at 3. Come there only if you must.

**39. Nice.** 1 February 1902 · bpt6k7626593n

Nice. — Ai t. b. let. Ser. b. heur. d. pouv. enf. retr. n. txgjpqd fnkqy M. cela dép. d. t. sen. car. t.dois v. comb. j. t. s. dév. A mar.10 h.Ecr.m.si p.en att.T.B

*Coded words:* txgjpqd = bonheur, fnkqy = voile.

*Ai ta bonne lettre. Serais bien heureux de pouvoir enfin retrouver notre bonheur voilé. Mais cela dépend de tes sentiments, car tu dois voir combien je te suis dévoué. À mardi 10 h. Écris-moi si pas. En attendant, tendres baisers.*

I have your kind letter. I should be very happy to be able at last to find again our clouded happiness. But that depends on your feelings, for you must see how devoted I am to you. Until Tuesday at 10. Write to me if not. Meanwhile, tender kisses.

**40. Nice.** 7 March 1902 · bpt6k76266270

Nice. Ai été vpcjego hier parc. q. j'ét. enc. mal d. m. mauv. nuit et migr. et q. t. c. myst. p. rien av. m. o'vpgecic. Si v.f.la zkçr,rép. d. J. ou télég. rue Xnncd et v.sam.à la P.M.Ser.lib.et peux y êt.à midi ou 1 h. p. déj. ou à 2 h.Aur. la voit. et ir.f.u.bon.ball.qui av. q.q. b. B. b. sinc. n. remet. ent.

*Coded words:* vpcjego = mechant, o' = m, vpgecic = agacent, zkçr = paix, Xnncd = ballu.

*Ai été méchant hier parce que j'étais encore mal de ma mauvaise nuit et migraine, et que tous ces mystères pour rien avec moi m'agacent. Si veux faire la paix, réponds dans Journal ou télégraphie rue Ballu et viens samedi à la P. M. Serai libre et peux y être à midi ou 1 h. pour déjeuner ou à 2 h. Aurai la voiture et irons faire une bonne balade qui, avec quelques bons baisers bien sincères, nous remettra entièrement.*

I was unkind yesterday because I was still unwell from my bad night and headache, and because all these mysteries over nothing with me annoy me. If you want to make peace, answer in the Journal or telegraph to the rue Ballu, and come on Saturday to the P. M. I shall be free and can be there at noon or 1 for lunch, or at 2. I shall have the car and we shall go for a good drive, which, with a few good, truly sincere kisses, will put us right again.

**41. Nice.** 9 March 1902 · bpt6k7626629t

Nice. Merci d. t. lett. m. M E. Ai aut. d. gpkgr q. t., tu px le cr. ! Pr. lett. ch. n. Esp. q. t. ser. cont. de m. Vois t. q. q. tu puis cr. m. cœ. m. gky et t. m. sont à t. et b. à t. J'esp. pas. ch. n. lun. 5 h. 1/2 ou 5 h. Viens un inst. si t. px et en att. c. bonh. t. m. b. l. pl. sinc. m. M. E.

*Coded words:* gpkgr = peine, gky = vie.

*Merci de ta lettre, ma ME. Ai autant de peine que toi, tu peux le croire ! Prends lettre chez nous. Espère que tu seras contente de moi. Vois-tu, quoi que tu puisses croire, mon cœur, ma vie et tout moi sont à toi et bien à toi. J'espère passer chez nous lundi 5 h. 1/2 ou 5 h. Viens un instant si tu peux, et en attendant ce bonheur, tous mes baisers les plus sincères, ma ME.*

Thank you for your letter, my ME. I am in as much pain as you, you may believe it! Take the letter at our place. I hope you will be pleased with me. You see, whatever you may believe, my heart, my life and all of me are yours, and truly yours. …

**42. Nice.** 26 March 1902 · bpt6k7626646b

Nice. — Mardi suis ch. n. G. l. utcr kfxgl s. — Esp. b. av. b. rép. à m. gtvvgn d. J. du 23 av. départ. Si tu ne l'as p. eu. fais t. l. env. Esp. t. aur. le J. t. les j. p. q. j. puis. t'écr. qqf Si t px m'écr env. t. let. ch. n.La conc. m. l'enver. Tu pour aus. écr. NN à Paris M tache don nouv. Sois b. heur. à tè Eekp m. ME ch. et pen. un peu à t. R. q. t'env. l. meil. B. d. s. cœ.

*Coded words:* G. = e, l. = j, utcr = pars, kfxgl = jeudi, gtvvgn = lettre, Eekp = nice.

*Mardi suis chez nous. Je pars jeudi soir. Espère bien avoir bonne réponse à ma lettre du Journal du 23 avant départ. Si tu ne l'as pas eue, fais-toi l'envoyer. Espère que tu auras le Journal tous les jours pour que je puisse t'écrire quelquefois. Si tu peux m'écrire, envoie ta lettre chez nous. La concierge me l'enverra. Tu pourrais aussi écrire NN à Paris. Mais tâche donner nouvelles. Sois bien heureuse à […] Nice, ma ME chérie, et pense un peu à ton R. qui t'envoie les meilleurs baisers de son cœur.*

On Tuesday I am at our place. I leave on Thursday evening. I do hope to have a kind answer to my letter in the Journal of the 23rd before I leave. If you have not had it, have it sent to you. I hope you will get the Journal every day, so that I can write to you sometimes. If you can write to me, send your letter to our place. The concierge will send it on. … Be very happy at Nice, my dear ME, and think a little of your R., who sends you the best kisses of his heart.

**43. B. R. G.** 28 March 1902 · bpt6k76266485

B. R. G. M. ch., j'ai t. let. et te remer. d. t. sinc. Pers. ne n. a uktroqe, sois tranq. Je regr. d. t'av. gtqepg gpkgr, car je sais comb. t. aff. est sinc. M. j'av. esp. un p. pl. d'gepginxfpk en ce mom. Cep. je cr. qu'il n'y a gtvpg p. n. qu'un xfpgvpgnco q. aur. disp. si n. av. simpl. guq en tgntcr. gentim. car co guukcndkch q. t'av. guugnd a disp. dep. long. M. je n'ins. p. Qd n. reviend. je ser. pl. gonce, c. t. le dis et pourvu q. j'aie t. b. gtktxqu n. bonh. un ypcvupk kptgv ctykygt t. ent.

*Coded words:* uktroqe = compris, gtqepg = encore, gpkgr = peine, gepginxfpk = indulgence, gtvpg = entre, xfpgvpgnco = malentendu, guq = ose, tgntcr = parler, co = ma, guukcndkch = faiblesse, guugnd = blesse, gonce = calme, gtktxqu = sourire, ypcvupk = instant, kptgv = terni, ctykygt = revivra.

*Ma chérie, j'ai ta lettre et te remercie de ta sincérité. Personne ne nous a compris, sois tranquille. Je regrette de t'avoir encore peinée, car je sais combien ton affection est sincère. Mais j'avais espéré un peu plus d'indulgence en ce moment. Cependant je crois qu'il n'y a entre nous qu'un malentendu qui aurait disparu si nous avions simplement osé en parler gentiment, car ma faiblesse qui t'avait blessée a disparu depuis longtemps. Mais je n'insiste pas. Quand nous reviendrons je serai plus calme, comme tu le dis, et pourvu que j'aie ton bon sourire, notre bonheur un instant terni revivra tout entier.*

My dear, I have your letter and thank you for your sincerity. Nobody understood us, be easy. I am sorry to have hurt you again, for I know how sincere your affection is. But I had hoped for a little more indulgence just now. Still, I believe there is nothing between us but a misunderstanding, which would have vanished if we had simply dared to talk of it kindly, for my weakness that had wounded you vanished long ago. But I do not insist. When we come back I shall be calmer, as you say, and so long as I have your good smile, our happiness, tarnished for a moment, will live again whole.

**44. Nice.** 28 March 1902 · bpt6k76266485

Nice. Si t. px m. M. E., prie env. m. ad. pqd pet. m. ch. n. p. la sem. proch. T'env. souv. d. m. nouv.

*Coded words:* pqd = bon.

*Si tu peux, ma ME, prière envoyer, mon adorée, bon petit mot chez nous pour la semaine prochaine. T'enverrai souvent de mes nouvelles.*

If you can, my ME, please send, my adored one, a good little word to our place for next week. I shall often send you my news.

**45. Nice.** 2 April 1902 · bpt6k7626653g

Nice. Un pet. bonj. en hâte. Quel dom. q. tu ne s. p. av. m. s. ce beau sol. ! N. ukxppg, imag. aur. vite disp. Souf. moins. Suis mieux. Et toi ? A bient. T.B.

*Coded words:* ukxppg = ennuis.

*Un petit bonjour en hâte. Quel dommage que tu ne sois pas avec moi sous ce beau soleil ! Nos ennuis, imaginaires, auraient vite disparu. Souffre moins. Suis mieux. Et toi ? À bientôt. Tendres baisers.*

A little good-day in haste. What a pity that you are not with me under this fine sun! Our troubles, imaginary ones, would soon have vanished. I suffer less. I am better. And you? Until soon. Tender kisses.

**46. Nice.** 1 May 1902 · bpt6k76266826

Nice. Dés. ! Av.n.b.cpvr.p.t.gfuf ! Pr. let. B. si p. T.B.

*Coded words:* cpvr = bouq, gfuf = fete.

*Désolé ! Avais notre beau bouquet pour ta fête ! Prends lettre [rue] B. si peux. Tendres baisers.*

So sorry! I had our fine bouquet for your name-day! Take the letter at [rue] B. if you can. Tender kisses.

**47. Nice.** 9 May 1902 · bpt6k7626690r

Nice. Of xjfot p. ch. n. sam.Ser. p. êt. absent. Si non, j'irai te v. ch.t., 2 à 3 h.Prie écr.m.r.Xnncd. T. B.

*Coded words:* Of = ne, xjfot = viens, Xnncd = ballu.

*Ne viens pas chez nous samedi. Serai peut-être absent. Sinon, j'irai te voir chez toi, 2 à 3 h. Prière écrire mot rue Ballu. Tendres baisers.*

Do not come to our place on Saturday. I may be away. If not, I shall come to see you at your home, from 2 to 3. Please write a word to the rue Ballu. Tender kisses.

**48. Nice.** 24 May 1902 · bpt6k7626705r

Nice Dés.t.sav.aus. nco.Imp. lun.4 h.m.p.êt. 5 h. 1/2 Si px kctk gv v. auj.ch. kqv. Ttt m.pens. et t.m.b.

*Coded words:* nco = mal, kctk = irai, gv = te, kqv = toi.

*Désolé te savoir aussi mal. Impossible lundi 4 h. mais peut-être 5 h. 1/2. Si peux, irai te voir aujourd'hui chez toi. Toutes mes pensées et tous mes baisers.*

So sorry to know you so unwell. Impossible on Monday at 4 but perhaps at 5.30. If I can, I shall come to see you today at your home. All my thoughts and all my kisses.

**49. Nice.** 26 July 1902 · bpt6k7626024p

Nice. Merci m. ch. d. n. rend. le bonh. E. ufoe t. B. t dbs t bn n l rend t à f Eft p t v auj T va b. Ne t'inq p vais part. A lun Tt m t m B à t m M E.

*Coded words:* E. = d, ufoe = tend, dbs = car, bn = am, n = m, Eft = des.

*Merci, ma chérie, de nous rendre le bonheur. De tendres baisers, car ton amour me le rend tout à fait. Désolé pas te voir aujourd'hui. Tout va bien. Ne t'inquiète pas, vais partir. À lundi. Tout moi, tous mes baisers à toi, ma ME.*

Thank you, my dear, for giving us back our happiness. Tender kisses, for your love gives it back to me altogether. Sorry not to see you today. All is well. Do not worry, I am going to leave. Until Monday. All of me, all my kisses to you, my ME.

**50. Nice.** 30 July 1902 · bpt6k7626028b

Nice. Ai eu t. mot intact. B. voy. m. A. Même parti, kctxc J. t. l.j.Don.souv.nouv. T'écr. aus. B.B.d.t.R.

*Coded words:* kctxc = aurai.

*Ai eu ton mot intact. Bon voyage, mon amie. Même parti, aurai Journal tous les jours. Donne souvent nouvelles. T'écrirai aussi. Bons baisers de ton R.*

I had your note intact. A good journey, my love. Even when I am away I shall have the Journal every day. Send news often. I shall write to you too. Kisses from your R.

**51. Nice.** 3 August 1902 · bpt6k76260327

Nice. Esp. succ. q. H. Dis m. urg. p. rest. si te ver. vendr. afin gjyfs m. eqbsu. Esp. nouv. B.B. m. A.

*Coded words:* gjyfs = fixer, eqbsu = depart.

*Espère succès (…). Dis-moi d'urgence poste restante si te verrai vendredi, afin fixer mon départ. Espère nouvelles. Bons baisers, mon amie.*

I hope for success … Tell me urgently, poste restante, whether I shall see you on Friday, so as to fix my departure. I hope for news. Kisses, my love.

**52. Nice.** 8 August 1902 · bpt6k76260379

Nice. Ftvpgt. N'ai pas eu résp. Esp. t. va b. Esp. t. tkqy ch. n. auj. vend., 2 à 3 h. Sinon écr.bleu r.B. Suis xpgygt expr. p. êt. sûr n. voir. T. B. m. A.

*Coded words:* Ftvpgt = rentre, tkqy = voir, xpgygt = revenu.

*Rentré. N'ai pas eu réponse. Espère tout va bien. Espère te voir chez nous aujourd'hui vendredi, 2 à 3 h. Sinon écris bleu rue B. Suis revenu exprès pour être sûr nous voir. Tendres baisers, mon amie.*

Back. Have had no answer. I hope all is well. I hope to see you at our place today, Friday, from 2 to 3. If not, write an express note to rue B. I came back on purpose, to be sure of our meeting. Tender kisses, my love.

**53. M. E.** 18 August 1902 · bpt6k7626047p

M. E. Regr. b. t. ennuis, m. je t'en prie p. n., reste juste m. A : c'est la fau. d. circonst. et non la m. Tu s. b. q. m. but e. t. bonh. seul. Ecr.-m. dét. 208 bis, et écr. à NN q. vtcr kfxgl. Moi j. t'att. Cour. J'esp. qd mm q. t. m. reviend. bien et q. n. aur. qq. b. mom. b. gagn. Ai écr. à C. Tt m. tend. m. A. ch.

*Coded words:* vtcr = part, kfxgl = jeudi.

*Regrette bien tes ennuis, mais je t'en prie, pour nous, reste juste, mon amie : c'est la faute des circonstances et non la mienne. Tu sais bien que mon but est ton bonheur seul. Écris-moi détails 208 bis, et écris à NN qui part jeudi. Moi je t'attends. Courage. J'espère quand même que tu me reviendras bien et que nous aurons quelques bons moments bien gagnés. Ai écrit à C. Toutes mes tendresses, mon amie chérie.*

I am very sorry for your troubles, but I beg you, for our sake, stay fair, my love: it is the fault of circumstances and not mine. You know well that my only aim is your happiness. Write me the details at 208 bis, and write to NN, who leaves on Thursday. As for me, I am waiting for you. Courage. …

**54. M. E.** 19 August 1902 · bpt6k76260483

M. E. Gr. p.q.tu a.le tps d'écr.Irai cep. ch.n.merc.et jeu., 2 h. Auras eu m. let. ijfs. T. B. m. am.

*Coded words:* ijfs = hier.

*[…] pour que tu aies le temps d'écrire. Irai cependant chez nous mercredi et jeudi, 2 h. Auras eu ma lettre hier. Tendres baisers, mon amour.*

… for you to have time to write. I shall go all the same to our place on Wednesday and Thursday at 2. You will have had my letter yesterday. Tender kisses, my love.

**55. M. E.** 4 September 1902 · bpt6k76260646

M. E. Suis de sfupvs m. R. mais tpvggs. J'esp.pourt. pouv. aller ch. n. dem. 3 h. Sinon, viens me voir. Heur. te retr. en att. B. B. Am. de t. A.

*Coded words:* sfupvs = retour, tpvggs = souffr.

*Suis de retour, mon R., mais souffrante. J'espère pourtant pouvoir aller chez nous demain 3 h. Sinon, viens me voir. Heureuse te retrouver. En attendant, bons baisers, amitiés de ton A.*

I am back, my R., but unwell. I hope all the same to be able to go to our place tomorrow at 3. If not, come and see me. Happy to find you again. Meanwhile, kisses and love from your A.

**56. M. E.** 5 October 1902 · bpt6k7626095r

M. E. Ai ta let.Merci m.A.Pr.rép.av.B.Tu me fais ev sjfo.Pard.-m. car tu es cpoof et reç. tt. m. tend.

*Coded words:* ev = du, sjfo = bien, cpoof = bonne.

*Ai ta lettre. Merci, mon amie. Prends réponse avenue B. Tu me fais du bien. Pardonne-moi, car tu es bonne, et reçois toutes mes tendresses.*

I have your letter. Thank you, my love. Take the answer at [avenue] B. You do me good. Forgive me, for you are kind, and receive all my tenderness.

**57. Nice.** 19 October 1902 · bpt6k7626109b

Nice. Pl. heur. et, grâce à t., pl. conf. en h'bxfojs, je t'env. t. m. remer. et tt m. tend. A mar. BB m A

*Coded words:* h' = l, bxfojs = avenir.

*Plus heureux et, grâce à toi, plus confiant en l'avenir, je t'envoie tous mes remerciements et toute ma tendresse. À mardi. Bons baisers, mon amie.*

Happier and, thanks to you, more confident in the future, I send you all my thanks and all my tenderness. Until Tuesday. Kisses, my love.

**58. Nice.** 23 October 1902 · bpt6k76261137

Nice. As-tu lu J. dim. ? M. cœ. si boulev. se remet p. à pens. s. t. b. B. Et tend. et hfou. c. t. l'es, j. ne dou. pl. q. t. achev. m. hvfsjtpo. Tu en ser. doublt. récomp. m. A. Esp. tu es b. Tt. l. tend. d. t. R.

*Coded words:* hfou = gent, hvfsjtpo = guerison.

*As-tu lu Journal dimanche ? Mon cœur si bouleversé se remet peu à peu (?) sous tes bons baisers. Et tendre et gentille comme tu l'es, je ne doute plus que tu achèves ma guérison. Tu en seras doublement récompensée, mon amie. Espère tu es bien. Toutes les tendresses de ton R.*

Did you read the Journal on Sunday? My heart, so shaken, is recovering … under your good kisses. And, tender and sweet as you are, I no longer doubt that you will complete my cure. You will be doubly rewarded for it, my love. I hope you are well. All the tenderness of your R.

**59. Nice.** 26 October 1902 · bpt6k7626116g

Nice. Ma b. ch. je ne pour. p. al. ch. n. mardi ni mercr. mais jeudi ou vend. à t. gré. Merci enc. de t.b.aff.q.me rend p.à p.la c.calme et m. hvfs.T.m.BmA

*Coded words:* hvfs = guer.

*Ma bien chérie, je ne pourrai pas aller chez nous mardi ni mercredi, mais jeudi ou vendredi à ton gré. Merci encore de ta bonne affection qui me rend peu à peu le cœur calme et me guérit. Tous mes baisers, mon amie.*

My dearest, I shall not be able to come to our place on Tuesday or Wednesday, but on Thursday or Friday, as you like. Thank you again for your kind affection, which little by little gives me back a calm heart and cures me. All my kisses, my love.

**60. Nice.** 16 November 1902 · bpt6k76261367

Nice. Je tr. t. mot au J. Merci m. b. a. ch. Heur. t. s.mieux.Etais inq.Ss b.heur.aussi d'av.ret.p.ta sen. aff. la paix du cœ.et n. bonh. qfsev. T.m.B.m.A.ch.

*Coded words:* qfsev = perdu.

*Je trouve ton mot au Journal. Merci, ma bonne amie chérie. Heureux tu sois mieux. Étais inquiet. Suis bien heureux aussi d'avoir retrouvé par ta sensible affection la paix du cœur et notre bonheur perdu. Tous mes baisers, mon amie chérie.*

I find your note in the Journal. Thank you, my good, dear love. Glad you are better. I was anxious. I am also very happy to have found again, through your tender affection, peace of heart and our lost happiness. All my kisses, my dear love.

**61. Nice.** 18 November 1902 · bpt6k76261382

Nice. Pr. let. pos. r. Sfooft pr. gare. Esp. v. b. T. B.

*Coded words:* Sfooft = rennes.

*Prends lettre poste rue [de] Rennes près gare. Espère vas bien. Tendres baisers.*

Take the letter at the post office in the rue de Rennes near the station. I hope you are well. Tender kisses.

**62. Nice.** 25 November 1902 · bpt6k76261456

Nice. Un seul petit mot p. t. ejsf q. j. t'm. A ce s. B.

*Coded words:* ejsf = dire.

*Un seul petit mot pour te dire que je t'aime. À ce soir. Baisers.*

Just one little word to tell you that I love you. Until this evening. Kisses.

**63. Nice.** 9 December 1902 · bpt6k76261597

Nice. Ne zjfot p. auj. m. A. ch. Pourr. p. y êt. av.6 h. M.à kfxgl de b.h. TBB d.t.R.Ma pen.te suit const.

*Coded words:* zjfot = viens, kfxgl = jeudi.

*Ne viens pas aujourd'hui, mon amie chérie. Pourrai pas y être avant 6 h. Mais à jeudi de bonne heure. Tendres bons baisers de ton R. Ma pensée te suit constamment.*

Do not come today, my dear love. I cannot be there before 6. But until Thursday, early. Tender kisses from your R. My thoughts follow you always.


## B. Jean

**64. Jean.** 29 September 1901 · bpt6k7624205d

Jean. En sros p. ecor siav mx cepdt erfuos en p. v.v. in pvr p. rircé vs emia is vrmt esnep constt à sem 2 trésr rised v zeimrod mx.

*Coded words:* En = ne, sros = sors, siav = vais, erfuos = soufre, en = ne, in = ni, rircé = ecrir, emia = aime, is = si, esnep = pense, sem = mes, rised = desir, zeimrod = dormiez.

*Ne sors pas encore, vais mieux cependant. Souffre ne pas vous voir ni pouvoir pas écrire. Vous aime si vraiment, pense constamment à mes 2 trésors. Désire vous dormiez mieux.*

I do not go out yet, but am better. I suffer from not seeing you and from not being able to write. I love you so truly and think constantly of my 2 treasures. I wish you may sleep better.

**65. Jean.** 13 October 1901 · bpt6k7624219f

Jean. Ej. coprds dev. c. v. et vs aprve mais eruelp tris. nécesités ss compsatn pr moi iaribus cepdt avc crge pr ruoma ed délic. ima.

*Coded words:* Ej = je, eruelp = pleure, iaribus = subirai, ruoma = amour, ed = de, ima = ami.

*Je comprends devoir comme vous et vous approuve, mais pleure tristes nécessités sans compensation pour moi. Subirai cependant avec courage pour amour de délicieux ami.*

I understand duty as you do and approve of you, but weep over sad necessities that bring me no compensation. I shall bear them all the same with courage, for love of a delightful friend.

**66. Jean.** 22 October 1901 · bpt6k7624228d

Jean. Reçu vs lett. Ss b. santé iares P. iduej expdr tejbo zehc gretet etid goi racte vieil coqne s. tt à vs triste v. sav. edalam.

*Coded words:* iares = serai, iduej = jeudi, tejbo = objet, zehc = chez, gretet = …, etid = …, goi = …, racte = …, edalam = malade.

*Reçu vos lettres. Suis [en] bonne santé. Serai Paris jeudi. Expédier objet chez […] dite […] […] vieille coquine (?). Suis tout à vous. Triste vous savoir malade.*

Received your letters. I am in good health. I shall be in Paris on Thursday. Send the thing to […] called […] … I am all yours. Sad to know you are ill.

**67. Jean.** 27 October 1901 · bpt6k7624233q

Jean. S. b. chagr. v. sav. mal. Pouv. rircé p. r. tte sem. proch. dites comm. expdr tejbo. — Reste 5 f.

*Coded words:* rircé = ecrir, tejbo = objet.

*Suis bien chagrin vous savoir malade. Pouvez écrire poste restante toute semaine prochaine. Dites comment expédier objet.*

I am very grieved to know you are ill. You can write poste restante all next week. Say how to send the thing.

**68. Jean.** 3 November 1901 · bpt6k7624240v

Jean. Avez let. p. r. ertner crem. A v. tte ma p.

*Coded words:* ertner = rentre, crem = merc.

*Avez lettre poste restante. Rentre mercredi. À vous toute ma pensée.*

There is a letter for you poste restante. I return on Wednesday. All my thoughts are yours.

**69. Jean.** 26 November 1901 · bpt6k7624263v

Jean. Dern. mote a p. urap s. inqt isua p. recev. let. de v. drg anrgahc em frap. redte ercne vuam lenuón de v. c. (Reste 36 fr. en compte).

*Coded words:* urap = paru, isua = ausi, drg = grd, anrgahc = chagrin, em = me, ercne = encre, vuam = mauv, lenuón = nouvel.

*Dernière note a pas paru. Suis inquiet aussi pas recevoir lettre de vous. Grand chagrin me frappe. Redoute encore mauvaise nouvelle de votre côté.*

The last note did not appear. I am anxious too at receiving no letter from you. A great grief has struck me. I fear yet more bad news from your side.

**70. Jean.** 3 December 1901 · bpt6k76242700

Jean. V. sav. mtt nat. rgahc insrtn lanrj détrné il uaf prdre nvau mon rfuos tleurc lgue séprtn qd en evêr q. v. posdr tt.

*Coded words:* rgahc = chagr, lanrj = jrnal, uaf = fau, mon = nom, rfuos = soufr, tleurc = cruelt, en = ne, evêr = reve.

*Vous savez maintenant nature chagrin. Insertion journal détournée, il faut prendre nouveau nom. Souffre cruellement longue séparation quand ne rêve que vous posséder toute.*

You now know the nature of the grief. The insertion in the newspaper was turned to another use; a new name must be taken. I suffer cruelly from the long separation when I dream only of possessing you wholly.

# 6. Limits

- **Not read:** four words of no. 66 (*gretet, etid, goi, racte*). Read backwards they give *teterg, dite, iog, etcar*. A name and address may be meant.
- **Least certain of the words counted as read:** *fnkqy* (no. 39), which gives "voild" and is taken as *voilé*; *ktv* (no. 21), which gives "tri" and may be short for *tricycle*; *ufojn* (no. 7), "minet", taken as a pet name; *sjfo* (no. 56), which gives "rien" and is taken as a misprint for *bien*.
- **Plain abbreviations** are often ambiguous. The French and English are proposals wherever a word is shortened.
- **"First".** I know of no earlier reading of these 70 notices within the searches listed in section 2. The keys are not new.
- **The writers were private people.** No attempt was made to identify them; places are given only as printed.

# Data

`Prizmic_2026_Le_Journal_Nice_Jean_data_v1.zip`: `readings_nice_jean.tsv` (one row per notice: date, identifier, signature, printed text, coded words as printed, key of each word, coded words read, French, English), `check.py`, `check_output.txt` (all counts, every misprint, every unread word) and `DATA_README.md`.

# References

- Adams, Bryce. CypherSolver issue #4972, 29 December 2026. https://github.com/dbourdeau/cyphersolver/issues/4972
- Bourdeau, D., and contributors. CypherSolver, commit 4c95ad075. https://github.com/dbourdeau/cyphersolver
- Dunin, Elonka, Didier Müller and Klaus Schmeh. French encrypted newspaper advertisements in the 19th century. https://dspace.ut.ee/items/4b15b2d8-617f-44b8-9cc1-a1cd1def3eac
- *Le Journal* (Paris), 1901–1902. Bibliothèque nationale de France, Gallica. https://gallica.bnf.fr
- Lorin, Louis-Marie. Transcriptions d'annonces de presse, 1878-1904. Zenodo (files embargoed). https://doi.org/10.5281/zenodo.25693905
- PleIAs. French-PD-Newspapers (dataset). Hugging Face.
- Prizmic, Mark Vladimir. Five papers on coded notices in *Le Journal*, Zenodo, December 2026: 10.5281/zenodo.25751125, 25754556, 25756024, 25756382, 25758043.
- Werchota, Malcolm. discoveries, `cipher-ads-paris-marseille-1893-1905`, commit 801eb0c. https://github.com/werchota-ai/discoveries
