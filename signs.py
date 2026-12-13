# Signs tab content: (id, sign text, kana for the voice, romaji, meaning, tip, style, group)
# style picks the CSS look of the sign; group is the chip it sits under.
SIGNS = [
  # must-know
  ('s0', '男', 'おとこ', 'otoko', 'Men', 'On toilet doors and onsen curtains — often in blue', 'blue', 'must'),
  ('s1', '女', 'おんな', 'onna', 'Women', 'Often in red or pink. At an onsen, check before you walk in!', 'pink', 'must'),
  ('s2', 'お手洗い', 'おてあらい', 'o-tearai', 'Toilets', 'The polite word. You’ll also see トイレ (toire)', 'white', 'must'),
  ('s3', '出口', 'でぐち', 'deguchi', 'Exit', 'Station exits are named: 東口 east exit, 西口 west, 南口 south, 北口 north', 'yellow', 'must'),
  ('s4', '入口', 'いりぐち', 'iriguchi', 'Entrance', 'Easy to mix up with 出口 — 入 is the one that looks like someone walking in', 'white', 'must'),
  ('s5', '押', 'おす', 'osu', 'Push', 'On doors. The full form is 押す', 'door', 'must'),
  ('s6', '引', 'ひく', 'hiku', 'Pull', 'On doors. The full form is 引く', 'door', 'must'),
  ('s7', '非常口', 'ひじょうぐち', 'hijōguchi', 'Emergency exit', 'Green, with a running figure', 'green', 'must'),
  ('s8', '危険', 'きけん', 'kiken', 'Danger', '', 'red', 'must'),
  ('s9', '立入禁止', 'たちいりきんし', 'tachiiri kinshi', 'No entry', '禁止 (kinshi) on any sign means “not allowed”', 'red', 'must'),
  ('s10', '禁煙', 'きんえん', 'kin’en', 'No smoking', 'Many city streets are no-smoking too', 'red', 'must'),
  ('s11', '喫煙所', 'きつえんじょ', 'kitsuenjo', 'Smoking area', '', 'white', 'must'),
  # shops and food
  ('s12', '営業中', '営業中', 'eigyōchū', 'Open', 'Hung on restaurant doors. A noren curtain out front also means open', 'noren', 'shop'),
  ('s13', '準備中', 'じゅんびちゅう', 'junbichū', 'Not open yet', 'Literally “preparing” — closed for now, come back later', 'noren', 'shop'),
  ('s14', '本日休業', 'ほんじつきゅうぎょう', 'honjitsu kyūgyō', 'Closed today', '', 'white', 'shop'),
  ('s15', '売り切れ', 'うりきれ', 'urikire', 'Sold out', 'Vending machines light up 売切 in red', 'red', 'shop'),
  ('s16', '現金のみ', 'げんきんのみ', 'genkin nomi', 'Cash only', '', 'white', 'shop'),
  ('s17', '税込', '税込み', 'zeikomi', 'Tax included', 'The price you pay', 'tag', 'shop'),
  ('s18', '税抜', '税抜き', 'zeinuki', 'Before tax', 'Expect about 10% more at the till', 'tag', 'shop'),
  ('s19', '無料', 'むりょう', 'muryō', 'Free (no charge)', '', 'white', 'shop'),
  ('s20', '有料', 'ゆうりょう', 'yūryō', 'There’s a charge', 'Often on toilets, lockers and car parks', 'white', 'shop'),
  ('s21', 'お会計', 'おかいけい', 'o-kaikei', 'Pay here', 'Over the till in restaurants and shops', 'white', 'shop'),
  ('s22', 'あったか〜い', 'あったかーい', 'attakāi', 'Hot (drinks)', 'Vending machines: red label for hot cans and bottles', 'hot', 'shop'),
  ('s23', 'つめた〜い', 'つめたあい', 'tsumetāi', 'Cold (drinks)', 'Vending machines: blue label for cold ones', 'cold', 'shop'),
  # stations and trains
  ('s24', '改札', 'かいさつ', 'kaisatsu', 'Ticket gates', 'Tap your Suica here, in and out', 'station', 'train'),
  ('s25', '乗換', 'のりかえ', 'norikae', 'Change trains', 'Follow it for connecting lines — usually yellow', 'yellow', 'train'),
  ('s26', '3番線', 'さんばんせん', 'san-bansen', 'Platform 3', '…番線 is the platform number', 'station', 'train'),
  ('s27', '各駅停車', '各駅停車', 'kakueki teisha', 'Stopping at all stations', 'Also written 普通 (futsū)', 'station', 'train'),
  ('s28', '快速', '快速', 'kaisoku', 'Rapid', 'Skips some stations — check yours is on the list', 'station', 'train'),
  ('s29', '急行', 'きゅうこう', 'kyūkō', 'Express', 'Skips more stations', 'station', 'train'),
  ('s30', '女性専用車', 'じょせいせんようしゃ', 'josei sen’yōsha', 'Women-only car', 'Pink signs on the platform, mostly in the morning rush', 'pink', 'train'),
  ('s31', '優先席', 'ゆうせんせき', 'yūsenseki', 'Priority seats', 'For older people, pregnant women and anyone injured — phones on silent', 'station', 'train'),
  ('s32', '終電', 'しゅうでん', 'shūden', 'Last train', 'Usually around midnight', 'station', 'train'),
  ('s33', '乗り場', 'のりば', 'noriba', 'Boarding point', 'タクシー乗り場 is the taxi rank, バス乗り場 the bus stop', 'station', 'train'),
  # toilets and out and about
  ('s34', '大', 'だい', 'dai', 'Big flush', 'On the toilet lever — 小 (shō) is the small flush', 'panel', 'out'),
  ('s35', '止', 'とめる', 'tomeru', 'Stop', 'The button that stops the bidet spray', 'panel', 'out'),
  ('s36', '交番', 'こうばん', 'kōban', 'Police box', 'Small local police posts — good for directions too', 'white', 'out'),
  ('s37', '薬', 'くすり', 'kusuri', 'Medicine / pharmacy', 'Big on drugstore signs', 'white', 'out'),
  ('s38', '両替', 'りょうがえ', 'ryōgae', 'Currency exchange', '', 'white', 'out'),
  ('s39', '案内所', 'あんないじょ', 'annaijo', 'Information', 'Look for a big “i” next to it', 'white', 'out'),
]
GROUPS = [('must', 'Must-know'), ('shop', 'Shops & food'), ('train', 'Trains'), ('out', 'Toilets & out and about')]
