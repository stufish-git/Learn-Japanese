# Phrases added with the Dialogues update, appended to the end of existing sections
# (appending keeps existing phrase ids — and so starred phrases — unchanged).
# Each: (english, japanese, romaji, flag 'h' if staff say it, tip, tts-override, breakdown)
from new_sections import WA, O, DESU, DESUKA, ONEGAI, KUDASAI, DOKO, KORE

KARA = ('から', 'kara', 'from', None)
KIMASHITA = ('来ました', 'kimashita', 'came', 'きました')
KA = ('か', 'ka', 'turns it into a question', None)
HAI = ('はい', 'hai', 'yes', None)
DOZO = ('どうぞ', 'dōzo', 'here you are / please, go ahead', None)

EXTRA = {
 'basics': [
  ('Just a moment, please', 'ちょっと待ってください', 'Chotto matte kudasai', '', 'Polite — use it with staff and strangers. “Chotto matte” on its own is casual, for friends', None,
   [('ちょっと', 'chotto', 'a little / a moment', None), ('待って', 'matte', 'wait', 'まって'), KUDASAI]),
  ('Here you are', 'はい、どうぞ', 'Hai, dōzo', '', 'Say it as you hand something over', None, [HAI, DOZO]),
  ('Where are you from?', 'どこから来ましたか？', 'Doko kara kimashita ka?', 'h', '', None, [DOKO, KARA, KIMASHITA, KA]),
  ('I’m from the UK', 'イギリスから来ました', 'Igirisu kara kimashita', '', '', None, [('イギリス', 'Igirisu', 'the UK', None), KARA, KIMASHITA]),
  ('I’m from South Africa', '南アフリカから来ました', 'Minami Afurika kara kimashita', '', '', 'みなみアフリカからきました',
   [('南アフリカ', 'Minami Afurika', 'South Africa', 'みなみアフリカ'), KARA, KIMASHITA]),
  ('Just a little', '少しだけです', 'Sukoshi dake desu', '', 'A modest answer to “Do you understand Japanese?”', None,
   [('少し', 'sukoshi', 'a little', 'すこし'), ('だけ', 'dake', 'only / just', None), DESU]),
 ],
 'bar': [
  ('This way, please', 'こちらへどうぞ', 'Kochira e dōzo', 'h', 'Staff leading you to your table', None,
   [('こちら', 'kochira', 'this way', None), ('へ', 'e', 'towards', 'え'), DOZO]),
  ('Certainly', 'かしこまりました', 'Kashikomarimashita', 'h', 'A very polite “understood” — staff say it after you order', None,
   [('かしこまりました', 'kashikomarimashita', 'certainly (very polite “understood”)', None)]),
 ],
 'transport': [
  ('About ten minutes', '十分ぐらいです', 'Juppun gurai desu', 'h', 'Here 十分 is “juppun” (ten minutes), not “jūbun” (enough)', 'じゅっぷんぐらいです',
   [('十分', 'juppun', 'ten minutes', 'じゅっぷん'), ('ぐらい', 'gurai', 'about', None), DESU]),
 ],
 'shopping': [
  ('One moment, please', '少々お待ちください', 'Shōshō omachi kudasai', 'h', 'Staff going to check something for you', None,
   [('少々', 'shōshō', 'a little (polite)', None), ('お待ち', 'omachi', 'waiting (polite)', 'おまち'), KUDASAI]),
 ],
 'help': [
  ('What’s the matter?', 'どうしましたか？', 'Dō shimashita ka?', 'h', '', None,
   [('どう', 'dō', 'how / what', None), ('しましたか', 'shimashita ka', 'happened?', None)]),
  ('I have a headache', '頭が痛いです', 'Atama ga itai desu', '', 'Swap in: onaka (stomach), ha (tooth)', None,
   [('頭', 'atama', 'head', 'あたま'), ('が', 'ga', 'marks the subject', None), ('痛い', 'itai', 'hurts', 'いたい'), DESU]),
 ],
}

# --- "You'll hear" staff lines added with the lesson dialogues ---
EXTRA['basics'].append(('Have a good day! (as you go out)', 'いってらっしゃい', 'Itterasshai', 'h', 'Hotel and shop staff say it as you leave — literally “go and come back”', None,
   [('いってらっしゃい', 'itterasshai', '“go and come back” — have a good day', None)]))
EXTRA['shopping'].append(('Sorry, cash only', 'すみません、現金だけです', 'Sumimasen, genkin dake desu', 'h', 'Small shops and market stalls may not take cards — carry some cash', None,
   [('すみません', 'sumimasen', 'sorry / excuse me', None), ('現金', 'genkin', 'cash', 'げんきん'), ('だけ', 'dake', 'only', None), DESU]))
EXTRA.setdefault('hotel', []).append(('I’m very sorry — we’ll come right away', '申し訳ございません。すぐ伺います', 'Mōshiwake gozaimasen. Sugu ukagaimasu', 'h', 'A very polite apology you’ll hear from hotel staff', None,
   [('申し訳ございません', 'mōshiwake gozaimasen', 'I’m very sorry (very polite)', None), ('すぐ', 'sugu', 'right away', None), ('伺います', 'ukagaimasu', 'we’ll come (humble)', 'うかがいます')]))
EXTRA['transport'].append(('Go straight on — it’s on the right', 'まっすぐ行って、右です', 'Massugu itte, migi desu', 'h', 'Swap in: hidari (left)', None,
   [('まっすぐ', 'massugu', 'straight on', None), ('行って', 'itte', 'go and…', 'いって'), ('右', 'migi', 'right', 'みぎ'), DESU]))

# --- introductions, replies and meal/night phrases (Dec 2026) ---
YOROSHIKU = ('よろしく', 'yoroshiku', 'kindly / please treat me well', None)
EXTRA['basics'] += [
  ('Nice to meet you', 'はじめまして', 'Hajimemashite', '', 'Say it once, the first time you meet someone — then give your name', None,
   [('はじめまして', 'hajimemashite', 'nice to meet you (lit. “for the first time”)', None)]),
  ('I’m ＿＿ (my name is…)', '＿＿です', '＿＿ desu', '', 'Put your own name in the gap. The audio uses “Sumisu” (Smith) as an example. Japanese people often give their family name', 'スミスです',
   [('スミス', 'Sumisu', 'Smith — use your own name', None), DESU]),
  ('Pleased to meet you', 'よろしくお願いします', 'Yoroshiku onegai shimasu', '', 'Said after giving your name, with a small bow. It also means “thanks in advance” when asking a favour', 'よろしくおねがいします',
   [YOROSHIKU, ('お願いします', 'onegai shimasu', 'please (polite)', 'おねがいします')]),
  ('You’re welcome', 'どういたしまして', 'Dō itashimashite', '', 'The textbook reply to “arigatō” — in everyday life people more often say “ie ie”', None,
   [('どういたしまして', 'dō itashimashite', 'you’re welcome', None)]),
  ('Not at all (you’re welcome)', 'いえいえ', 'Ie ie', 'h', 'The everyday “you’re welcome” — a modest “no, no”. You can say it too', None,
   [('いえいえ', 'ie ie', 'no, no — not at all', None)]),
  ('Let’s eat (before a meal)', 'いただきます', 'Itadakimasu', '', 'Said with hands together before eating. After the meal: “gochisōsama deshita”', None,
   [('いただきます', 'itadakimasu', 'I humbly receive — said before eating', None)]),
  ('Good night', 'おやすみなさい', 'Oyasumi nasai', '', 'Hotel staff may say it in the evening — say it back', None,
   [('おやすみなさい', 'oyasumi nasai', 'good night', None)]),
]

# --- bar snacks (Dec 2026, with the drinks word list) ---
EXTRA['bar'].append(('Do you have any bar snacks?', 'おつまみはありますか？', 'Otsumami wa arimasu ka?', '', 'Otsumami are small dishes to nibble with drinks', None,
   [('おつまみ', 'otsumami', 'bar snacks', None), WA, ('ありますか', 'arimasu ka', 'is there…? / do you have…?', None)]))

# --- staff questions and short replies (Dec 2026, for "What did they say?" and the Staff hands-free mode) ---
DAIJOBU = ('大丈夫', 'daijōbu', 'fine / OK / no problem', 'だいじょうぶ')
YOROSHII = ('よろしいですか', 'yoroshii desu ka', 'is that all right? (very polite)', None)
NASAIMASUKA = ('どうなさいますか', 'dō nasaimasu ka', 'what would you like? (very polite)', None)
ONEGAI_ = ('お願いします', 'onegai shimasu', 'please (a polite request)', 'おねがいします')
EXTRA.setdefault('bar', []).extend([
  ('Do you smoke?', 'おタバコは吸われますか？', 'O-tabako wa suwaremasu ka?', 'h', 'Some izakaya still have smoking seats, so staff ask before seating you', 'おタバコはすわれますか？',
   [('おタバコ', 'o-tabako', 'cigarettes (polite)', None), WA, ('吸われますか', 'suwaremasu ka', 'do you smoke? (polite)', 'すわれますか')]),
  ('No, I don’t smoke', 'いいえ、吸いません', 'Iie, suimasen', '', 'Suimasen (don’t smoke) sounds close to sumimasen (excuse me) — there’s no “m”', 'いいえ、すいません',
   [('いいえ', 'iie', 'no', None), ('吸いません', 'suimasen', 'I don’t smoke', 'すいません')]),
  ('What would you like to drink?', 'お飲み物はどうなさいますか？', 'O-nomimono wa dō nasaimasu ka?', 'h', 'Usually the first question once you sit down', 'おのみものはどうなさいますか？',
   [('お飲み物', 'o-nomimono', 'drinks (polite)', 'おのみもの'), WA, NASAIMASUKA]),
  ('It’s last orders', 'ラストオーダーになります', 'Rasuto ōdā ni narimasu', 'h', 'Your last chance to order, often about 30 minutes before closing', None,
   [('ラストオーダー', 'rasuto ōdā', 'last orders', None), ('になります', 'ni narimasu', 'it is (polite, staff style)', None)]),
])
EXTRA.setdefault('restaurant', []).extend([
  ('Do you have a reservation?', 'ご予約はされていますか？', 'Go-yoyaku wa sarete imasu ka?', 'h', 'Asked at the door', 'ごよやくはされていますか？',
   [('ご予約', 'go-yoyaku', 'reservation (polite)', 'ごよやく'), WA, ('されていますか', 'sarete imasu ka', 'have you made…? (polite)', None)]),
  ('No, we don’t have one', '予約していません', 'Yoyaku shite imasen', '', 'Follow it with the number of people: “futari desu”', 'よやくしていません',
   [('予約', 'yoyaku', 'reservation', 'よやく'), ('していません', 'shite imasen', 'haven’t done', None)]),
  ('Is the counter OK?', 'カウンター席でもよろしいですか？', 'Kauntā-seki demo yoroshii desu ka?', 'h', 'Common in small restaurants when the tables are full', 'カウンターせきでもよろしいですか？',
   [('カウンター席', 'kauntā-seki', 'counter seat', 'カウンターせき'), ('でも', 'demo', 'even / would … be', None), YOROSHII]),
  ('Will that be all?', 'ご注文は以上でよろしいですか？', 'Go-chūmon wa ijō de yoroshii desu ka?', 'h', 'Staff checking your order before they go', 'ごちゅうもんはいじょうでよろしいですか？',
   [('ご注文', 'go-chūmon', 'order (polite)', 'ごちゅうもん'), WA, ('以上で', 'ijō de', 'with that much / that’s all', 'いじょうで'), YOROSHII]),
  ('Yes, that’s all', 'はい、以上です', 'Hai, ijō desu', '', 'Ijō means “the above” — that’s everything', 'はい、いじょうです',
   [HAI, ('以上', 'ijō', 'that’s all (lit. “the above”)', 'いじょう'), DESU]),
])
EXTRA.setdefault('hotel', []).extend([
  ('Your name, please', 'お名前をお願いします', 'O-namae o onegai shimasu', 'h', 'Asked at check-in — give your family name', 'おなまえをおねがいします',
   [('お名前', 'o-namae', 'name (polite)', 'おなまえ'), O, ONEGAI_]),
  ('Check-out is at ten', 'チェックアウトは十時です', 'Chekku-auto wa jūji desu', 'h', 'Listen for the hour: …ji means … o’clock', 'チェックアウトはじゅうじです',
   [('チェックアウト', 'chekku-auto', 'check-out', None), WA, ('十時', 'jūji', 'ten o’clock', 'じゅうじ'), DESU]),
  ('Breakfast is from seven', '朝食は七時からです', 'Chōshoku wa shichiji kara desu', 'h', 'Kara means “from” — the time it starts', 'ちょうしょくはしちじからです',
   [('朝食', 'chōshoku', 'breakfast', 'ちょうしょく'), WA, ('七時', 'shichiji', 'seven o’clock', 'しちじ'), KARA, DESU]),
])
EXTRA.setdefault('transport', []).extend([
  ('Is here OK?', 'こちらでよろしいですか？', 'Kochira de yoroshii desu ka?', 'h', 'The taxi driver checking where to stop', None,
   [('こちら', 'kochira', 'here (polite)', None), ('で', 'de', 'at', None), YOROSHII]),
  ('Yes, that’s fine', 'はい、大丈夫です', 'Hai, daijōbu desu', '', 'Daijōbu (fine, OK) is one of the most useful words in Japanese', 'はい、だいじょうぶです',
   [HAI, DAIJOBU, DESU]),
])
EXTRA.setdefault('shopping', []).extend([
  ('How would you like to pay?', 'お支払いはどうなさいますか？', 'O-shiharai wa dō nasaimasu ka?', 'h', 'Asked at the till', 'おしはらいはどうなさいますか？',
   [('お支払い', 'o-shiharai', 'payment (polite)', 'おしはらい'), WA, NASAIMASUKA]),
  ('By card, please', 'カードでお願いします', 'Kādo de onegai shimasu', '', 'For cash, say “genkin de onegai shimasu”', 'カードでおねがいします',
   [('カード', 'kādo', 'card', None), ('で', 'de', 'by / with', None), ONEGAI_]),
  ('Is it a present?', 'プレゼント用ですか？', 'Purezento-yō desu ka?', 'h', 'If you say yes, many shops gift-wrap it for free', 'プレゼントようですか？',
   [('プレゼント用', 'purezento-yō', 'for a present', 'プレゼントよう'), DESUKA]),
  ('No, it’s for me', 'いいえ、自分用です', 'Iie, jibun-yō desu', '', '', 'いいえ、じぶんようです',
   [('いいえ', 'iie', 'no', None), ('自分用', 'jibun-yō', 'for myself', 'じぶんよう'), DESU]),
])
EXTRA.setdefault('konbini', []).extend([
  ('Eating in?', '店内でお召し上がりですか？', 'Tennai de o-meshiagari desu ka?', 'h', 'Asked when you buy hot food or coffee — eating in is taxed at a different rate', 'てんないでおめしあがりですか？',
   [('店内', 'tennai', 'in the shop', 'てんない'), ('で', 'de', 'at / in', None), ('お召し上がり', 'o-meshiagari', 'eating (very polite)', 'おめしあがり'), DESUKA]),
  ('To take away, please', '持ち帰りでお願いします', 'Mochikaeri de onegai shimasu', '', 'To eat in, say “tennai de”', 'もちかえりでおねがいします',
   [('持ち帰り', 'mochikaeri', 'take away', 'もちかえり'), ('で', 'de', 'as', None), ONEGAI_]),
  ('Do you need a receipt?', 'レシートはご入用ですか？', 'Reshīto wa go-iriyō desu ka?', 'h', '', 'レシートはごいりようですか？',
   [('レシート', 'reshīto', 'receipt', None), WA, ('ご入用', 'go-iriyō', 'needed (polite)', 'ごいりよう'), DESUKA]),
])
EXTRA.setdefault('help', []).extend([
  ('Are you all right?', '大丈夫ですか？', 'Daijōbu desu ka?', 'h', 'You’ll hear it if you look lost or unwell — and you can say it too', 'だいじょうぶですか？',
   [DAIJOBU, DESUKA]),
])
