# Word-by-word breakdowns. Each chunk: (japanese, romaji, meaning, tts-override or None)
WA=('は','wa','topic marker — “as for…”','わ')
O=('を','o','marks the thing you want or act on','お')
GA=('が','ga','marks the subject','が')
NO=('の','no','’s / of','の')
DESU=('です','desu','it is / I am (polite)',None)
DESUKA=('ですか','desu ka','is it…? (polite question)',None)
ONEGAI=('お願いします','onegai shimasu','please (a polite request)',None)
KUDASAI=('ください','kudasai','please give me / please do',None)
MORAEMASUKA=('もらえますか','moraemasu ka','could I have…? / could you…?',None)
ARIMASUKA=('ありますか','arimasu ka','is there…? / do you have…?',None)
DOKO=('どこ','doko','where',None)
NANJI=('何時','nanji','what time','なんじ')
YONDE=('呼んで','yonde','call (someone)',None)
NAKUSHI=('なくしました','nakushimashita','I lost',None)
KORE=('これ','kore','this',None)

B={
'basics':[
 [('こんにちは','konnichiwa','hello / good afternoon',None)],
 [('おはよう','ohayō','early — “good morning”',None),('ございます','gozaimasu','polite ending',None)],
 [('こんばん','konban','this evening','こんばん'),('は','wa','“as for…” — the greeting is short for “as for this evening…”','わ')],
 [('ありがとう','arigatō','thanks',None),('ございます','gozaimasu','polite ending',None)],
 [('すみません','sumimasen','excuse me / sorry — also used to call staff',None)],
 [('はい','hai','yes',None),('いいえ','iie','no',None)],
 [('日本語','nihongo','Japanese (the language)','にほんご'),GA,('わかりません','wakarimasen','don’t understand',None)],
 [('英語','eigo','English (the language)','えいご'),GA,('わかります','wakarimasu','understand',None),('か','ka','turns it into a question',None)],
 [('もう一度','mō ichido','once more','もういちど'),('ゆっくり','yukkuri','slowly',None),ONEGAI],
 [('トイレ','toire','toilet',None),WA,DOKO,DESUKA],
 [('いくら','ikura','how much',None),DESUKA],
 [('では','dewa','well then',None),('また','mata','again',None)],
],
'bar':[
 [('いらっしゃいませ','irasshaimase','welcome (staff greeting)',None)],
 [('何名様','nanmei-sama','how many people (very polite)','なんめいさま'),DESUKA],
 [('二人','futari','two people','ふたり'),DESU],
 [('英語','eigo','English','えいご'),NO,('メニュー','menyū','menu',None),WA,ARIMASUKA],
 [('生ビール','nama bīru','draft beer','なまビール'),O,KUDASAI],
 [('ハイボール','haibōru','highball (whisky and soda)',None),O,KUDASAI],
 [('日本酒','nihonshu','sake','にほんしゅ'),O,('冷やで','hiya de','chilled','ひやで'),ONEGAI],
 [('おすすめ','osusume','recommendation',None),WA,('何','nan','what','なん'),DESUKA],
 [('もう一杯','mō ippai','one more glass','もういっぱい'),ONEGAI],
 [('乾杯','kanpai','cheers — literally “dry glass”','かんぱい')],
 [('チャージ料','chāji-ryō','table charge','チャージりょう'),WA,ARIMASUKA],
 [('ラストオーダー','rasuto ōdā','last orders',None),WA,NANJI,DESUKA],
 [('お会計','okaikei','the bill','おかいけい'),ONEGAI],
 [('カード','kādo','card',None),('で','de','by / with',None),('払えます','haraemasu','can pay',None),('か','ka','turns it into a question',None)],
],
'restaurant':[
 [('二人','futari','two people','ふたり'),('ですが','desu ga','it is…, and…',None),('空いていますか','aite imasu ka','are you free? (have space)','あいていますか')],
 [('予約','yoyaku','reservation','よやく'),('しています','shite imasu','have made',None)],
 [('メニュー','menyū','menu',None),O,ONEGAI],
 [('ご注文','go-chūmon','your order','ごちゅうもん'),WA,('お決まり','okimari','decided','おきまり'),DESUKA],
 [KORE,O,KUDASAI],
 [('お水','omizu','water (polite)','おみず'),O,KUDASAI],
 [('ベジタリアン','bejitarian','vegetarian',None),DESU],
 [('豚肉','butaniku','pork','ぶたにく'),GA,('食べられません','taberaremasen','can’t eat','たべられません')],
 [KORE,('に','ni','in',None),('エビ','ebi','prawn',None),('や','ya','and (among others)',None),('カニ','kani','crab',None),WA,('入っていますか','haitte imasu ka','is it in?','はいっていますか')],
 [('フォーク','fōku','fork',None),O,MORAEMASUKA],
 [('いただきます','itadakimasu','“I humbly receive” — said before eating',None)],
 [('おいしい','oishii','delicious',None),DESU],
 [('ごちそうさま','gochisōsama','“it was a feast”',None),('でした','deshita','it was (polite)',None)],
 [('別々に','betsubetsu ni','separately','べつべつに'),('払えますか','haraemasu ka','can we pay?',None)],
],
'hotel':[
 [('チェックイン','chekku-in','check-in',None),O,ONEGAI],
 [('予約','yoyaku','reservation','よやく'),('しています','shite imasu','have made',None)],
 [('パスポート','pasupōto','passport',None),O,('拝見します','haiken shimasu','I’ll (humbly) take a look','ハイケンシマス')],
 [('パスポート','pasupōto','passport',None),DESU],
 [('チェックアウト','chekku-auto','check-out',None),WA,NANJI,DESUKA],
 [('朝食','chōshoku','breakfast','ちょうしょく'),WA,('何時から','nanji kara','from what time','なんじから'),DESUKA],
 [('ワイファイ','waifai','Wi-Fi',None),NO,('パスワード','pasuwādo','password',None),WA,('何','nan','what','なん'),DESUKA],
 [('荷物','nimotsu','luggage','にもつ'),O,('預かって','azukatte','look after (it)','あずかって'),MORAEMASUKA],
 [('タオル','taoru','towel',None),O,('もう一枚','mō ichimai','one more (flat thing)','もういちまい'),MORAEMASUKA],
 [('エアコン','eakon','air conditioning',None),GA,('動きません','ugokimasen','doesn’t work','うごきません')],
 [('鍵','kagi','key','かぎ'),O,NAKUSHI],
 [('タクシー','takushī','taxi',None),O,YONDE,MORAEMASUKA],
 [('チェックアウト','chekku-auto','check-out',None),O,ONEGAI],
],
'transport':[
 [('駅','eki','station','えき'),WA,DOKO,DESUKA],
 [('京都','Kyōto','Kyoto','きょうと'),('まで','made','to / as far as',None),('一枚','ichimai','one (ticket)','いちまい'),ONEGAI],
 [('この','kono','this',None),('電車','densha','train','でんしゃ'),WA,('新宿','Shinjuku','Shinjuku','しんじゅく'),('に','ni','to',None),('行きますか','ikimasu ka','does it go?','いきますか')],
 [('何番線','nanbansen','which platform number','なんばんせん'),DESUKA],
 [('遠い','tōi','far','とおい'),DESUKA],
 [('道','michi','road / way','みち'),('に','ni','on / in',None),('迷いました','mayoimashita','got lost','まよいました')],
 [('どちら','dochira','where (polite)',None),('まで','made','to / as far as',None)],
 [('この','kono','this',None),('住所','jūsho','address','じゅうしょ'),('まで','made','to / as far as',None),ONEGAI],
 [('ここ','koko','here',None),('で','de','at',None),('止めて','tomete','stop','とめて'),KUDASAI],
],
'shopping':[
 [('見ている','mite iru','looking','みている'),('だけ','dake','only / just',None),DESU],
 [('試着','shichaku','trying on (clothes)','しちゃく'),('しても','shite mo','if I do',None),('いいですか','ii desu ka','is it OK?',None)],
 [('もっと','motto','more',None),('大きい','ōkii','big','おおきい'),('サイズ','saizu','size',None),WA,ARIMASUKA],
 [KORE,('に','ni','on',None),('します','shimasu','I’ll decide — “I’ll go with this”',None)],
 [('免税','menzei','tax-free','めんぜい'),('できますか','dekimasu ka','can you do?',None)],
 [('袋','fukuro','bag','ふくろ'),WA,('ご利用','go-riyō','use (polite)','ごりよう'),DESUKA],
 [('袋','fukuro','bag','ふくろ'),WA,('いりません','irimasen','don’t need',None)],
 [('ポイントカード','pointo kādo','points card',None),WA,('お持ち','omochi','have (polite)','おもち'),DESUKA],
],
'help':[
 [('助けて','tasukete','help (me)!','たすけて')],
 [('救急車','kyūkyūsha','ambulance','きゅうきゅうしゃ'),O,YONDE,KUDASAI],
 [('警察','keisatsu','police','けいさつ'),O,YONDE,KUDASAI],
 [('気分','kibun','feeling','きぶん'),GA,('悪い','warui','bad','わるい'),DESU],
 [('一番','ichiban','most','いちばん'),('近い','chikai','near','ちかい'),('薬局','yakkyoku','pharmacy','やっきょく'),WA,DOKO,DESUKA],
 [('財布','saifu','wallet','さいふ'),O,NAKUSHI],
 [('交番','kōban','police box','こうばん'),WA,DOKO,DESUKA],
],
}

PATTERNS=[
 ('＿をください','___ o kudasai','Please give me ___','The everyday way to order or ask for a thing. Point at something and say “kore o kudasai”.',['bar-4','bar-5','restaurant-4','restaurant-5'],'Swap in: ocha (tea), kōhī (coffee), mō hitotsu (one more)'),
 ('＿をお願いします','___ o onegai shimasu','___, please','A softer request, used for services and things you want done — the bill, check-in, a destination.',['bar-12','restaurant-2','hotel-0','transport-7'],'Swap in: chekku-auto (check-out), o-mizu (water)'),
 ('＿はどこですか','___ wa doko desu ka','Where is ___?','Name the place, then “wa doko desu ka”.',['basics-9','transport-0','help-4','help-6'],'Swap in: hoteru (hotel), konbini (convenience store), ATM'),
 ('＿はありますか','___ wa arimasu ka','Is there / do you have ___?','Ask whether something exists or is available.',['bar-3','bar-10','shopping-2'],'Swap in: Wi-Fi, menyū (menu), heya (a room)'),
 ('＿をもらえますか','___ o moraemasu ka','Could I have ___? / Could you ___?','Polite and flexible: put a thing before it, or an action (yonde = call, azukatte = look after).',['restaurant-9','hotel-8','hotel-7','hotel-11'],'Swap in: reshīto (receipt), chizu (map)'),
 ('＿は何時ですか','___ wa nanji desu ka','What time is ___?','Ask the time of anything; add “kara” for “from what time”.',['bar-11','hotel-4','hotel-5'],'Swap in: chekku-in, densha (the train)'),
 ('＿をなくしました','___ o nakushimashita','I’ve lost my ___','Useful at a police box or hotel desk.',['hotel-10','help-5'],'Swap in: pasupōto (passport), sumaho (smartphone)'),
]
PARTICLES=[
 ('は','wa','Topic — “as for…”. Written は but said “wa”.'),
 ('を','o','The thing you want or act on. Written を but said “o”.'),
 ('が','ga','The subject — often with likes, can/can’t, and things not working.'),
 ('か','ka','Added at the end to turn a sentence into a question.'),
 ('の','no','“’s” or “of” — eigo no menyū = English’s menu.'),
 ('で','de','By, with or at — kādo de = by card; koko de = here.'),
 ('に','ni','To or in — Shinjuku ni = to Shinjuku.'),
 ('まで','made','To / as far as — destinations for tickets and taxis.'),
]

# --- added sections (Convenience store, Numbers) ---
from new_sections import NEW, NEW_PATTERNS
for _s,(_k,_n,_ps) in NEW.items():
    B[_s]=[p[6] for p in _ps]
PATTERNS.extend(NEW_PATTERNS)

# --- phrases added with Dialogues (appended so existing ids stay the same) ---
from extra import EXTRA
for _s,_ps in EXTRA.items():
    B[_s]=B[_s]+[p[6] for p in _ps]
