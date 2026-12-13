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
