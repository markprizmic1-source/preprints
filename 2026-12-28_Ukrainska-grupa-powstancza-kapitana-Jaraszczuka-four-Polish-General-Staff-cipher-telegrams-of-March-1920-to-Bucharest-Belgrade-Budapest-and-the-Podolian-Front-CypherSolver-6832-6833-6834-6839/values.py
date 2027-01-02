"""Values used beyond key.tsv grade A/B (28 Dec 2026). Tiers: P = supported by at least one independent use elsewhere that makes sense;
tier S = single place, natural split (the kodst1920 lab's own grade-B definition: 'one place, natural split'); C = key grade C value accepted
because every use incl. ours fits. Not accepted (left unread): units with no identifiable value."""
ACC={
# unit: (value, tier, evidence)
'8819':('9','P','batch8 + agent1: numeral, dates/lists'),
'3829':('podolsk','P','6851 "dow. frontu [3829]iego", 6809 "na front [3829]", 6323 "[0438] [3829]i"'),
'0862':('ego','P','generaln-ego, pierwsz-ego, Joff-ego'),
'2970':('kur','P','6832 B [2970]-yłówka = Kuryłówka; 9417 pro-[]-ator (companion paper 9417)'),
'3115':('kamieni(e)c','P','6832 B naboi z []; key grade C; companion papers on 9314 (Zbrucz ... [] - Gródek) and 9359'),
'0438':('mohylów','P','corrected 1 Jan 2027 (before: kamieniec): 6832 B has 0438 and 3115 = Kamieniec in one sentence; 28 Jan 1920 Witebsk, [], Kiev; G. Lasry reads the same'),
'6405':('wysłan','P','7 uses: zostanie -y, wobec -ia, dywizja -e do Rosji, będą -e, -ie 2 dywizji'),
'1581':('nawiązać','P','6265 "[1581] łączność z Rygą"; 7062 "aby … [1581] [6138]ą łączność"'),
'8628':('ka','P','fits 9371 "marszał[8628]", 9372 "wal[8628]ch"'),
'0897':('naboi','P','7022 "miljonów [0897]"; fits 9404 (score 120) "karabinów i miljon[ów] [0897]"'),
'0543':('należ(y)','S','^5 + ał + oby = należałoby; same formula 6258 (other unit)'),
'5121':('dwó(ch)','S','^3 + ch + tysięcy'),
'1025':('móc','S','po-móc jej'),
'0634':('tam','C','na tamt. nr (many parallels of tamt)'),
'9715':('29','C','29 lutego (leap year)'),
'5752':('oby','C','agent1'), '3566':('ka','C','agent1'), '9243':('ra','C','agent1'), '9659':('j','C','agent1'), '2215':('ch','C','agent1'),
'8101':('·','C','generic ending'), '3122':('·','C','generic ending'), '2064':('·','C','generic ending'),
# 6833
'0910':('czechosłowac','P','6795 "między [0910] a Jugosławją"; 6514 "Rumunji i [0910]"'),
'1038':('jugosławji','P','4 uses'), '6201':('wynik','P','6435, 6807 formula'), '9732':('telegraficznie','P','6435, 6668, 6798'),
'7814':('^9','P','batch8 grade A'), '6918':('4','C','numeral uses'),
# 6834
'7045':('tamt','P','many "na tamt j szy"'), '4604':('donieść','P','fits 9427 x2'), '6604':('ter','P','b7167 "na [6604]^3 y tor ju m"'),
'9448':('um','P','centrum, kolumny, Birnbauma'), '8066':('organizow','P','zorganizować, zorganizowania, organizuje'),
'3563':('szą','P','fits 9278 "[3563] depesz" two copies'), '6375':('ami','P','6467 partyzanami'), '5538':('16','C','numeral'),
# 6839
'0942':('opinj','P','6750 opinję, 6478 opinji, 6514 "opinję … prasy węgierskiej"'), '5690':('przewrot','P','fits 9275 p.126 "wobec niemieckiego [5690]u"'),
'2971':('ec','P','6660, 6837 "niemcz ec h"'), '5342':('je','P','linj je, misj je, instrukc je'), '1650':('(s)kie','C','sowieckiej, węgierskiej'),
}
ACC.update({
'1820':('– (separator, dash/colon)','P','20 uses, all between clauses: 6289, 6511 "powstańczych [1820] jakie posiada", 7023 "brygadę [1820] skład", 6842, 6746'),
'8004':('"','F','hole group ?886: of the ten possible first digits only 9886 (unit 8004) has a value'),
'4286':('jaki','S','"na [4286]em terytorjum" = na jakiem terytorjum'),
'6977':('potycz|utarcz','S','b6564 "lokalne walki i [6977]ki"; the word is "skirmishes" either way, spelling between two stems open'),
})
