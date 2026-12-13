# New sections. Each phrase: (english, japanese, romaji, flag 'h' if staff say it, tip, tts-override, breakdown)
WA=('は','wa','topic marker — “as for…”','わ')
O=('を','o','marks the thing you want or act on','お')
DESU=('です','desu','it is / I am (polite)',None)
DESUKA=('ですか','desu ka','is it…? (polite question)',None)
ONEGAI=('お願いします','onegai shimasu','please (a polite request)',None)
KUDASAI=('ください','kudasai','please give me / please do',None)
ARIMASUKA=('ありますか','arimasu ka','is there…? / do you have…?',None)
DOKO=('どこ','doko','where',None)
NANJI=('何時','nanji','what time','なんじ')
KORE=('これ','kore','this',None)
DAIJOBU=('大丈夫','daijōbu','fine / OK — here it means “no thanks”','だいじょうぶ')
GORIYO=('ご利用','go-riyō','use (polite)','ごりよう')
OHASHI=('お箸','ohashi','chopsticks','おはし')
FUKURO=('袋','fukuro','bag','ふくろ')
KA=('か','ka','turns it into a question',None)

NEW={
'konbini':('店','Convenience store',[
 ('Welcome!','いらっしゃいませ','Irasshaimase','h','Shouted as you walk in — no reply needed',None,[('いらっしゃいませ','irasshaimase','welcome (staff greeting)',None)]),
 ('Do you need a plastic bag?','レジ袋はご利用ですか？','Rejibukuro wa go-riyō desu ka?','h','Bags cost a few yen, so staff always ask','レジぶくろはごりようですか？',[('レジ袋','rejibukuro','plastic carrier bag','レジぶくろ'),WA,GORIYO,DESUKA]),
 ('A bag, please','袋をください','Fukuro o kudasai','','',None,[FUKURO,O,KUDASAI]),
 ('No bag, thanks','袋は大丈夫です','Fukuro wa daijōbu desu','','The most natural way to say no — a little wave of the hand helps',None,[FUKURO,WA,DAIJOBU,DESU]),
 ('Shall I heat it up?','温めますか？','Atatamemasu ka?','h','Asked for bentō, noodles and pastries',None,[('温めます','atatamemasu','heat up','あたためます'),KA]),
 ('Yes, please','はい、お願いします','Hai, onegai shimasu','','',None,[('はい','hai','yes',None),ONEGAI]),
 ('No, it’s fine','いいえ、大丈夫です','Iie, daijōbu desu','','',None,[('いいえ','iie','no',None),DAIJOBU,DESU]),
 ('Do you need chopsticks?','お箸はご利用ですか？','Ohashi wa go-riyō desu ka?','h','',None,[OHASHI,WA,GORIYO,DESUKA]),
 ('Chopsticks, please','お箸をください','Ohashi o kudasai','','',None,[OHASHI,O,KUDASAI]),
 ('Can I pay with Suica?','スイカで払えますか？','Suika de haraemasu ka?','','Suica, Pasmo and other IC travel cards work in almost every konbini',None,[('スイカ','Suika','Suica (IC travel card)',None),('で','de','by / with',None),('払えますか','haraemasu ka','can I pay?',None)]),
 ('That comes to 500 yen','五百円になります','Gohyaku-en ni narimasu','h','How the cashier tells you the total — see Numbers',None,[('五百円','gohyaku-en','500 yen','ごひゃくえん'),('になります','ni narimasu','that comes to',None)]),
 ('A receipt, please','レシートをください','Reshīto o kudasai','','',None,[('レシート','reshīto','receipt',None),O,KUDASAI]),
 ('Is there an ATM?','ATMはありますか？','Ē-tī-emu wa arimasu ka?','','7-Eleven ATMs take foreign cards',('エーティーエムはありますか？'),[('ATM','ē-tī-emu','cash machine','エーティーエム'),WA,ARIMASUKA]),
 ('Where are the rice balls?','おにぎりはどこですか？','Onigiri wa doko desu ka?','','',None,[('おにぎり','onigiri','rice ball',None),WA,DOKO,DESUKA]),
 ('May I use the toilet?','トイレを借りてもいいですか？','Toire o karite mo ii desu ka?','','Most konbini let customers use the toilet — it’s polite to ask',None,[('トイレ','toire','toilet',None),O,('借りても','karite mo','if I borrow','かりても'),('いいですか','ii desu ka','is it OK?',None)]),
]),
'numbers':('数','Numbers',[
 ('One','一','Ichi','','','いち',[('一','ichi','one','いち')]),
 ('Two','二','Ni','','','に',[('二','ni','two','に')]),
 ('Three','三','San','','','さん',[('三','san','three','さん')]),
 ('Four','四','Yon','','Also “shi”, but “yon” is safer — “shi” sounds like the word for death','よん',[('四','yon','four','よん')]),
 ('Five','五','Go','','','ご',[('五','go','five','ご')]),
 ('Six','六','Roku','','','ろく',[('六','roku','six','ろく')]),
 ('Seven','七','Nana','','Also “shichi”','なな',[('七','nana','seven','なな')]),
 ('Eight','八','Hachi','','','はち',[('八','hachi','eight','はち')]),
 ('Nine','九','Kyū','','','きゅう',[('九','kyū','nine','きゅう')]),
 ('Ten','十','Jū','','','じゅう',[('十','jū','ten','じゅう')]),
 ('Eleven','十一','Jū-ichi','','Ten-one — 12 is jū-ni, 13 is jū-san…','じゅういち',[('十','jū','ten','じゅう'),('一','ichi','one','いち')]),
 ('Twenty','二十','Ni-jū','','Two-ten — 30 is san-jū, 40 is yon-jū…','にじゅう',[('二','ni','two','に'),('十','jū','ten','じゅう')]),
 ('One hundred','百','Hyaku','','','ひゃく',[('百','hyaku','hundred','ひゃく')]),
 ('One thousand','千','Sen','','','せん',[('千','sen','thousand','せん')]),
 ('Ten thousand','一万','Ichi-man','','Japanese counts in ten-thousands — a ¥10,000 note is “ichi-man en”','いちまん',[('一','ichi','one','いち'),('万','man','ten thousand','まん')]),
 ('300 yen','三百円','Sanbyaku-en','','300 is “sanbyaku”, not “san-hyaku”','さんびゃくえん',[('三','san','three','さん'),('百','byaku','hundred (h becomes b after 3)','びゃく'),('円','en','yen','えん')]),
 ('1,500 yen','千五百円','Sen-gohyaku-en','','','せんごひゃくえん',[('千','sen','thousand','せん'),('五百','gohyaku','five hundred','ごひゃく'),('円','en','yen','えん')]),
 ('One (thing)','一つ','Hitotsu','','For ordering or buying things — point and say the number','ひとつ',[('一つ','hitotsu','one (thing)','ひとつ')]),
 ('Two (things)','二つ','Futatsu','','','ふたつ',[('二つ','futatsu','two (things)','ふたつ')]),
 ('Three (things)','三つ','Mittsu','','','みっつ',[('三つ','mittsu','three (things)','みっつ')]),
 ('Two of these, please','これを二つください','Kore o futatsu kudasai','','','これをふたつください',[KORE,O,('二つ','futatsu','two (things)','ふたつ'),KUDASAI]),
 ('How many?','いくつですか？','Ikutsu desu ka?','','',None,[('いくつ','ikutsu','how many',None),DESUKA]),
 ('What time is it now?','今何時ですか？','Ima nanji desu ka?','','','いまなんじですか？',[('今','ima','now','いま'),NANJI,DESUKA]),
 ('Seven o’clock','七時','Shichi-ji','','For times, 7 is “shichi” and 4 is “yo” (yo-ji = 4 o’clock)','しちじ',[('七','shichi','seven','しち'),('時','ji','o’clock','じ')]),
 ('Half past seven','七時半','Shichi-ji han','','','しちじはん',[('七時','shichi-ji','seven o’clock','しちじ'),('半','han','half','はん')]),
]),
}
NEW_PATTERNS=[
 ('＿は大丈夫です','___ wa daijōbu desu','No ___, thanks','The polite way to turn something down — a bag, chopsticks, heating. “Daijōbu” means “I’m fine”.',['konbini-3','konbini-6'],'Swap in: reshīto (receipt), ohashi (chopsticks)'),
 ('これを＿ください','kore o ___ kudasai','___ of these, please','Point at the item and add the count: hitotsu, futatsu, mittsu.',['numbers-20','numbers-17','numbers-18'],'Swap in: mittsu (3), yottsu (4), itsutsu (5)'),
]
