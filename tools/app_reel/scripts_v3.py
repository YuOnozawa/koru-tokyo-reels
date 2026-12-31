NOTE = 'Photos: similar dishes, not these shops'
V3 = {}
V3['f_01_soba'] = {'n': 4, 'speed': 1.22, 'beats': [
  {'say': "Soba for five hundred ten yen. At six a.m.", 'photo': 'soba_noodles_0.jpg', 'big': 'SOBA ¥510\nAT 6AM', 'hl': 0, 'size': 170, 'min': 1.6, 'note': NOTE},
  {'say': "Four standing soba spots by {Akihabara|ɑkihɑbɑɾɑ}. Save this.", 'photo': 'tokyo_alley_restaurant_0.jpg', 'tag': 'SAVE THIS', 'big': '4 STANDING\nSOBA SPOTS', 'hl': 1, 'min': 1.5},
  {'say': "{Minogasa|minoʊɡɑsɑ}. House-made noodles, from six.", 'photo': 'tempura_0.jpg', 'idx': 1, 'tag': '1 · MINOGASA', 'big': 'KAKIAGE\nSOBA', 'chips': ['¥510 (2025)', 'opens 6:00'], 'note': NOTE},
  {'say': "Shin {Tagoto|tɑɡoʊtoʊ}. Six to eleven, every day.", 'photo': 'japanese_curry_rice_1.jpg', 'idx': 2, 'tag': '2 · SHIN-TAGOTO', 'big': 'OPEN\n6AM-11PM', 'chips': ['soba or steak curry', 'no cards'], 'note': NOTE},
  {'say': "{Futaba|ɸutɑbɑ}. Tempura and egg soba. Daytime only.", 'photo': 'tempura_1.jpg', 'idx': 3, 'tag': '3 · FUTABA', 'big': 'TEMPURA\n+ EGG', 'chips': ['7:30-17:00', 'closed Sun'], 'note': NOTE},
  {'say': "{Kawaichi|kɑwɑitʃi}. Crunchy squid tempura. Cash only.", 'photo': 'soba_noodles_0.jpg', 'focus': (.3, .6), 'idx': 4, 'tag': '4 · KAWAICHI', 'big': 'SQUID\nTEMPURA', 'chips': ['cash only', 'closed Sun'], 'koru': 'CRUNCH!', 'note': NOTE},
  {'say': "Which one first? Hours and closed days are free in my bio.", 'photo': 'tokyo_alley_restaurant_0.jpg', 'idx': 4, 'big': 'WHICH ONE\nFIRST? 1-4', 'hl': 1, 'koru': 'Comment!', 'min': 2.2},
]}
Y = '/home/claude/koru-tokyo-reels/stock/yu/'
V3['f_02_ginkgo'] = {'speed': 1.18, 'beats': [
  {'say': "{Akihabara|ɑkihɑbɑɾɑ}, November fourth. The ginkgo trees are still green.", 'photo': Y + 'yu_ginkgo_akiba_20261104.jpg', 'focus': (.45, .3), 'tag': 'NOV 4 · AKIHABARA', 'big': 'TOKYO GINKGO:\nSTILL GREEN', 'hl': 1, 'min': 2.0, 'note': 'Photo: Yu, Nov 4 2026'},
  {'say': "My morning, almost every day. Iced coffee on the walk to work.", 'photo': Y + 'yu_coffee_20261104.jpg', 'focus': (.45, .6), 'tag': "YU'S MORNING", 'big': 'ICED COFFEE,\nALMOST DAILY', 'hl': 0, 'min': 1.8, 'note': 'Photo: Yu'},
  {'say': "The forecast says Tokyo's ginkgo turns yellow around November twenty-sixth.", 'photo': Y + 'yu_ginkgo_akiba_20261104.jpg', 'focus': (.35, .2), 'tag': 'FORECAST', 'big': 'YELLOW AROUND\nNOV 26', 'hl': 1, 'chips': ['ginkgo ~Nov 26', 'maple ~Nov 28'], 'note': 'Forecast: Japan Meteorological Corp. (via Time Out Tokyo)'},
  {'say': "I walk past this every day. Follow, and I'll show you when it turns.", 'photo': Y + 'yu_ginkgo_akiba_20261104.jpg', 'focus': (.55, .5), 'big': 'FOLLOW &\nWATCH IT TURN', 'hl': 1, 'koru': 'Wait for it!', 'min': 2.4},
]}
D = Y + 'domannaka_'
V3['f_03_domannaka'] = {'speed': 1.2, 'beats': [
  {'say': "One minute from {Akihabara|ɑkihɑbɑɾɑ} station, hidden in a basement. Fresh fish, Yu's pick.", 'photo': D + 'sashimi.jpg', 'focus': (.5, .55), 'tag': "YU'S PICK · AKIHABARA", 'big': 'SASHIMI\nON ICE', 'hl': 1, 'size': 170, 'min': 1.8, 'note': 'Photos: Yu, Nov 2026'},
  {'say': "Sea urchin hand roll, with caviar.", 'photo': D + 'uni.jpg', 'focus': (.5, .45), 'big': 'UNI\n+ CAVIAR', 'hl': 0, 'note': 'Photos: Yu'},
  {'say': "{Aji|ɑdʒi} fry. Horse mackerel, still rare inside, with the crispy bones.", 'photo': D + 'fishfry.jpg', 'focus': (.55, .5), 'big': 'RARE\nAJI FRY', 'hl': 1, 'chips': ['horse mackerel', 'crispy fried bones'], 'note': 'Photos: Yu'},
  {'say': "{Namerō|nɑmɛɾoʊ}. Chopped raw fish with salmon roe.", 'photo': D + 'namero.jpg', 'focus': (.48, .5), 'big': 'NAMERO', 'chips': ['chopped raw fish', '+ salmon roe'], 'note': 'Photos: Yu'},
  {'say': "Abalone and mushrooms.", 'photo': D + 'abalone.jpg', 'focus': (.48, .45), 'big': 'ABALONE', 'hl': 0, 'note': 'Photos: Yu'},
  {'say': "And this tower? It's potato salad, under a crispy topping.", 'photo': D + 'tower.jpg', 'focus': (.5, .4), 'big': 'POTATO SALAD\nTOWER', 'hl': 1, 'koru': 'Crunch!', 'note': 'Photos: Yu'},
  {'say': "Book online. About six to eight thousand yen a person. Closed Mondays.", 'photo': D + 'highball.jpg', 'focus': (.5, .45), 'tag': 'DOMANNAKA AKIHABARA BETTEI', 'big': 'BOOK\nAHEAD', 'hl': 1, 'chips': ['~¥6,000-8,000 (Tabelog avg)', 'closed Mon · 15:00-23:00', 'cards & PayPay OK'], 'min': 2.6, 'note': 'Photos: Yu · check hours on the day'},
  {'say': "Send this to your fish-loving friend. Hours and closed days are free in my bio.", 'photo': D + 'sashimi.jpg', 'focus': (.35, .5), 'big': 'SEND THIS TO\nYOUR FISH FRIEND', 'hl': 1, 'koru': 'Fish time!', 'min': 2.4},
]}
SV = '/home/claude/render/stockv/mixkit_'
MK = 'Footage: Mixkit (free license)'
V3['f_04_local_moves'] = {'speed': 1.2, 'beats': [
  {'say': "Eat like a local in Tokyo. Three moves.", 'video': SV + '4447.mp4', 'vstart': 3, 'tag': 'TOKYO FOOD', 'big': '3 LOCAL\nMOVES', 'hl': 1, 'size': 170, 'min': 1.6, 'note': MK},
  {'say': "One. Slurp your noodles. It's normal here, and it cools them down.", 'video': SV + '51257.mp4', 'vstart': 2, 'tag': '1 / 3', 'big': 'SLURP\nIT', 'hl': 0, 'note': MK},
  {'say': "Two. Dip sushi lightly, so the rice doesn't soak up the soy sauce.", 'video': SV + '45949.mp4', 'vstart': 0, 'tag': '2 / 3', 'big': 'DIP\nLIGHTLY', 'hl': 0, 'note': MK},
  {'say': "Three. Can't read the menu? Point and say, {kore onegaishimasu|koɾɛ oʊnɛɡɑiʃimɑs}.", 'video': SV + '45915.mp4', 'vstart': 0, 'tag': '3 / 3', 'big': 'POINT +\nKORE!', 'hl': 1, 'chips': ['これお願いします', 'this one, please'], 'note': MK},
  {'say': "Follow for one Tokyo tip a day, and your trip just works.", 'video': SV + '4109.mp4', 'vstart': 5, 'big': 'FOLLOW FOR\n1 TIP A DAY', 'hl': 1, 'koru': 'See you!', 'min': 2.4, 'note': MK},
]}

# ---- auto-convert v2 scripts to v3 fast format with stock footage (format test from 11/6) ----
import random as _r, subprocess as _sp
from scripts import SCRIPTS as _S2
_dur = {}
def _vlen(p):
    if p not in _dur:
        _dur[p] = float(_sp.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout or 6)
    return _dur[p]
def from_v2(sid, clips, note='Footage: Mixkit, similar scenes, not this shop'):
    sc = _S2[sid]['scenes']; beats = []; _r.seed(sid)
    for i, s in enumerate(sc):
        v = s['v2']; clip = SV + '%s.mp4' % clips[i % len(clips)]
        b = {'say': s['say'], 'video': clip, 'vstart': round(_r.uniform(0, max(0, _vlen(clip) - 6)), 1), 'note': note}
        if v.get('kind') == 'screen':
            b.update({'big': 'HOURS FREE\nIN MY BIO', 'hl': 0, 'koru': 'Check first!', 'min': 2.4})
        else:
            b.update({'big': v.get('big', ''), 'tag': v.get('kicker'), 'hl': 0 if i else 1})
            if v.get('sub'): b['chips'] = [c.strip() for c in v['sub'].split('·')][:3]
            if v.get('koru') and 'app' not in v['koru'].lower(): b['koru'] = v['koru'].replace('\n', ' ')[:24]
        if i == 0: b['min'] = 1.8
        beats.append(b)
    return {'speed': 1.22, 'beats': beats}
CONV = {'b_05_onihei': [4231, 45921, 46019, 5761, 4109], 'b_06_tankiyo': [4447, 51238, 4451, 20085, 4109],
        'b_07_azuma': [4403, 45086, 4405, 48686, 4404], 'b_08_sarashina': [4437, 51257, 51255, 46354, 4231],
        'b_09_shinpuku': [4447, 51255, 51257, 51236, 4451], 'v2_02_mochizuki': [4437, 46354, 4231, 51241, 4109, 4448],
        'c_07_breakfast': [4231, 48686, 4454, 45086, 46015, 4437], 'c_08_late': [4447, 51257, 4451, 46122, 4109, 4448],
        'c_09_soba': [4437, 51255, 51257, 46354, 51236, 4231], 'c_10_asakusa_en': [4403, 51238, 4405, 51257, 45086, 4404],
        'c_11_ueno_drinks': [4109, 4109, 4447, 51241, 4451], 'c_12_eel_en': [4448, 46354, 4404, 51238, 4109]}
for _k, _c in CONV.items():
    V3[_k + '_v3'] = from_v2(_k, _c)

# ---- E3: ultra-short loops (7-12 s), from 11/8 ----
V3['s_01_soba510'] = {'speed': 1.25, 'beats': [
  {'say': "Soba for five hundred ten yen, at six a.m., by {Akihabara|ɑkihɑbɑɾɑ}.", 'video': SV + '51255.mp4', 'vstart': 1, 'big': 'SOBA ¥510\nAT 6AM', 'hl': 0, 'size': 170, 'min': 2.2, 'note': 'Footage: Mixkit, similar scene · price: 2025'},
  {'say': "{Minogasa|minoʊɡɑsɑ}. Ticket machine, house-made noodles.", 'video': SV + '51257.mp4', 'vstart': 3, 'tag': 'MINOGASA みのがさ', 'big': 'KAKIAGE\nSOBA', 'chips': ['opens 6:00', 'closed holidays'], 'note': 'Footage: Mixkit, similar scene'},
  {'say': "Save it for your first morning.", 'video': SV + '51255.mp4', 'vstart': 1, 'big': 'SAVE FOR\nDAY 1', 'hl': 1, 'min': 1.4},
]}
V3['s_02_notip'] = {'speed': 1.25, 'beats': [
  {'say': "Leave a tip in Tokyo, and they might run after you to give it back.", 'video': SV + '51238.mp4', 'vstart': 2, 'big': "DON'T TIP\nIN JAPAN", 'hl': 0, 'size': 170, 'min': 2.2, 'note': 'Footage: Mixkit'},
  {'say': "Say {gochisōsama deshita|ɡoʊtʃisoʊsɑmɑ dɛʃitɑ} instead.", 'video': SV + '51241.mp4', 'vstart': 1, 'big': 'SAY THIS\nINSTEAD', 'hl': 1, 'chips': ['ごちそうさまでした', 'thanks for the meal'], 'note': 'Footage: Mixkit'},
]}
V3['s_03_sunday'] = {'speed': 1.25, 'beats': [
  {'say': "One in three places I checked in east Tokyo is closed on Sunday.", 'video': SV + '4451.mp4', 'vstart': 4, 'big': '1 IN 3\nCLOSED SUNDAY', 'hl': 1, 'size': 160, 'min': 2.2, 'note': 'From 299 East Tokyo places I checked · Footage: Mixkit'},
  {'say': "Sunday list is free in my bio.", 'video': SV + '4437.mp4', 'vstart': 5, 'big': 'SUNDAY LIST:\nLINK IN BIO', 'hl': 0, 'koru': 'Free!', 'min': 1.6},
]}
V3['s_04_check'] = {'speed': 1.25, 'beats': [
  {'say': "Want the check in Tokyo? Don't wave. Say this.", 'video': SV + '51236.mp4', 'vstart': 1, 'big': 'GET THE\nCHECK FAST', 'hl': 1, 'size': 160, 'min': 2.0, 'note': 'Footage: Mixkit'},
  {'say': "{okaikei onegaishimasu|oʊkɑikɛi oʊnɛɡɑiʃimɑs}.", 'video': SV + '51241.mp4', 'vstart': 3, 'big': 'お会計\nお願いします', 'chips': ['okaikei onegaishimasu', 'the check, please'], 'min': 2.0, 'note': 'Footage: Mixkit'},
  {'say': "Then pay at the register by the door.", 'video': SV + '51236.mp4', 'vstart': 1, 'big': 'PAY AT\nTHE DOOR', 'hl': 1, 'min': 1.4},
]}

# ---- Creative challenges (C-series) ----
V3['g_01_guess_price'] = {'speed': 1.22, 'beats': [
  {'say': "Kyoto-style ramen, five minutes from {Akihabara|ɑkihɑbɑɾɑ}. Guess the price.", 'video': SV + '51255.mp4', 'vstart': 0.5, 'tag': 'GUESS THE PRICE', 'big': 'HOW MUCH?', 'hl': 0, 'size': 190, 'min': 2.0, 'note': 'Footage: Mixkit, similar scene'},
  {'say': "A, B, or C? Comment before the reveal.", 'video': SV + '51257.mp4', 'vstart': 2, 'big': 'A, B or C?', 'hl': 0, 'chips': ['A  ¥580', 'B  ¥880', 'C  ¥1,480'], 'min': 2.6, 'note': 'Footage: Mixkit, similar scene'},
  {'say': "Three. Two. One.", 'video': SV + '51255.mp4', 'vstart': 3, 'big': '3 · 2 · 1', 'hl': 0, 'size': 200, 'min': 1.4},
  {'say': "B. Eight hundred eighty yen for a small chuka soba at {Shinpuku Saikan|ʃinpuku sɑikɑn}. Yu checked.", 'video': SV + '51257.mp4', 'vstart': 5, 'tag': 'SHINPUKU SAIKAN 新福菜館', 'big': 'B · ¥880', 'hl': 0, 'size': 190, 'chips': ['small chuka soba', 'regular ¥980 · checked by Yu'], 'koru': 'Got it?', 'min': 2.6},
]}
V3['n_01_silent_6am'] = {'silent': True, 'beats': [
  {'say': '', 'video': SV + '4231.mp4', 'vstart': 1, 'big': '6:00 AM\nAKIHABARA', 'hl': 0, 'size': 170, 'min': 1.6, 'note': 'Footage: Mixkit, similar scenes'},
  {'say': '', 'video': SV + '51257.mp4', 'vstart': 1, 'big': 'SOBA ¥510', 'hl': 0, 'chips': ['Minogasa みのがさ', 'opens 6:00'], 'min': 1.8},
  {'say': '', 'video': SV + '4454.mp4', 'vstart': 2, 'big': '7:00 AM', 'hl': 0, 'chips': ['Kanda Coffee En', 'breakfast menu'], 'min': 1.6},
  {'say': '', 'video': SV + '48686.mp4', 'vstart': 1, 'big': '8:00 AM', 'hl': 0, 'chips': ['Coffee Ojo, Ueno', 'morning set'], 'min': 1.6},
  {'say': '', 'video': SV + '4437.mp4', 'vstart': 6, 'big': 'TOKYO WAKES\nUP EARLY', 'hl': 1, 'koru': 'Save it!', 'min': 1.8},
]}
V3['p_01_pov_ticket'] = {'speed': 1.22, 'beats': [
  {'say': "P O V. Your first ramen shop in Tokyo, and there's no menu. Just a machine.", 'video': SV + '4451.mp4', 'vstart': 2, 'tag': 'POV', 'big': 'NO MENU.\nJUST A MACHINE', 'hl': 1, 'min': 2.0, 'note': 'Footage: Mixkit, similar scenes'},
  {'say': "Money in first. Small notes are easier.", 'video': SV + '51236.mp4', 'vstart': 0.5, 'tag': 'STEP 1', 'big': 'MONEY IN', 'hl': 0, 'min': 1.5},
  {'say': "Press your bowl. Take the ticket.", 'video': SV + '51241.mp4', 'vstart': 1, 'tag': 'STEP 2', 'big': 'PRESS +\nTAKE TICKET', 'hl': 0, 'min': 1.5},
  {'say': "Hand it over. Sit. Slurp.", 'video': SV + '51257.mp4', 'vstart': 3, 'tag': 'STEP 3', 'big': 'HAND IT OVER.\nSLURP.', 'hl': 1, 'koru': 'Easy!', 'min': 1.8},
]}
for _k, _c in {'h_10_smoking': [4447, 45086, 4454, 48686], 'h_11_otoshi': [4109, 51238, 51241, 4451], 'h_12_ticket': [4451, 51236, 51241, 51257]}.items():
    V3[_k + '_v3'] = from_v2(_k, _c, note='Footage: Mixkit, similar scenes')

# ---- Spa Metsa Otaka series (Yu's photos, Nov 5 2026) ----
SP = Y + 'spametsa_'
SPN = 'Photos: Yu, Nov 5 2026'
V3['sp_02_saumeshi'] = {'speed': 1.2, 'beats': [
  {'say': "Japanese sauna rule: after the sauna, you eat. They call it {sa-meshi|sɑ mɛʃi}.", 'photo': SP + 'wings.jpg', 'focus': (.5, .5), 'tag': "SAUNA DAY · YU'S PICK", 'big': 'AFTER-SAUNA\nFOOD', 'hl': 1, 'size': 160, 'min': 2.0, 'note': SPN},
  {'say': "First, a cold highball.", 'photo': SP + 'highball.jpg', 'focus': (.5, .45), 'big': 'COLD\nHIGHBALL', 'hl': 0, 'note': SPN},
  {'say': "Peppery fried chicken wings.", 'photo': SP + 'wings.jpg', 'focus': (.45, .55), 'big': 'CRISPY\nWINGS', 'hl': 1, 'note': SPN},
  {'say': "Fried skewers.", 'photo': SP + 'kushikatsu.jpg', 'focus': (.55, .55), 'big': 'FRIED\nSKEWERS', 'hl': 0, 'note': SPN},
  {'say': "Soy-glazed chicken.", 'photo': SP + 'chicken.jpg', 'focus': (.45, .5), 'big': 'GLAZED\nCHICKEN', 'hl': 1, 'note': SPN},
  {'say': "Ramen egg, bamboo shoots and pork, with a beer.", 'photo': SP + 'trio.jpg', 'focus': (.4, .65), 'big': 'RAMEN EGG\n+ BEER', 'hl': 0, 'chips': ['ramen egg', 'bamboo shoots', 'pork'], 'note': SPN},
  {'say': "Then a nap in your spa pajamas. Nobody minds.", 'photo': SP + 'lounge.jpg', 'focus': (.5, .55), 'big': 'THEN\nNAP', 'hl': 1, 'koru': 'Zzz...', 'min': 2.0, 'note': SPN + ' · face blurred'},
  {'say': "Spa Metsa {Otaka|oʊtɑkɑ}. One train from {Akihabara|ɑkihɑbɑɾɑ}, two minutes from the station.", 'photo': SP + 'beer.jpg', 'focus': (.5, .45), 'tag': 'SPA METSA OTAKA', 'big': 'ONE TRAIN FROM\nAKIHABARA', 'hl': 1, 'chips': ['Tsukuba Express', '2 min walk', 'weekday ¥1,100'], 'min': 2.6, 'note': SPN + ' · prices: Time Out Tokyo / All About'},
  {'say': "Save this for your rest day in Tokyo.", 'photo': SP + 'wings.jpg', 'focus': (.35, .5), 'big': 'SAVE FOR\nYOUR REST DAY', 'hl': 1, 'koru': 'Spa day!', 'min': 2.2},
]}

# ---- 11/9: decision-settling seasonal (B) + short loop ----
MKS = 'Footage: Mixkit (free license), similar scenes, not Ueno'
V3['b_10_ginkgo_ueno'] = {'speed': 1.2, 'beats': [
  {'say': "{Ueno|uɛnoʊ} Park's ginkgo trees should turn yellow around November twenty-sixth.", 'video': SV + '33237.mp4', 'vstart': 1, 'tag': 'UENO PARK · LATE NOV', 'big': 'YELLOW AROUND\nNOV 26', 'hl': 1, 'size': 160, 'min': 2.2, 'note': 'Forecast: Japan Meteorological Corp. · Mixkit, not Ueno'},
  {'say': "Lunch after? Four places near the park, open every day.", 'video': SV + '17441.mp4', 'vstart': 1, 'big': 'LUNCH AFTER?\n4 SPOTS', 'hl': 1, 'note': MKS},
  {'say': "{Tonkatsu Yamabe|tɔnkɑtsu jɑmɑbɛ}. Yu's pick. About a thousand yen.", 'video': SV + '4451.mp4', 'vstart': 2, 'tag': '1 · TONKATSU YAMABE', 'big': 'PORK CUTLET\n~¥1,000', 'hl': 0, 'chips': ["Yu's pick", 'open daily', 'Ueno-Hirokoji 1 min'], 'note': MKS},
  {'say': "{Rokurinsha|roʊkuɾinʃɑ} dipping noodles, right inside the station.", 'video': SV + '51257.mp4', 'vstart': 2, 'tag': '2 · ROKURINSHA', 'big': 'TSUKEMEN\nIN THE STATION', 'hl': 1, 'chips': ['atre Ueno 1F', '10:00-23:00 daily'], 'note': MKS},
  {'say': "{Izuei|izuɛi}. Eel by the pond, with an English menu.", 'video': SV + '5761.mp4', 'vstart': 1, 'tag': '3 · IZUEI', 'big': 'EEL BY\nTHE POND', 'hl': 0, 'chips': ['unaju from ¥3,630', 'English menu', '11:00-21:00'], 'note': MKS},
  {'say': "Coffee {Ojo|oʊdʒoʊ}, a retro cafe from eight a.m.", 'video': SV + '48686.mp4', 'vstart': 1, 'tag': '4 · COFFEE OJO', 'big': 'RETRO CAFE\nFROM 8AM', 'hl': 1, 'chips': ['open daily', 'morning set'], 'note': MKS},
  {'say': "Send this to the friend you're going with.", 'video': SV + '25094.mp4', 'vstart': 1, 'big': 'SEND TO YOUR\nTRIP BUDDY', 'hl': 1, 'koru': 'Walkies!', 'min': 2.2, 'note': MKS},
]}
V3['s_05_cash'] = {'speed': 1.25, 'beats': [
  {'say': "Sixty-eight of the two hundred ninety-nine places I checked in east Tokyo say cash only.", 'video': SV + '4451.mp4', 'vstart': 3, 'big': '68 OF 299\nCASH ONLY', 'hl': 1, 'size': 170, 'min': 2.4, 'note': 'From 299 East Tokyo places I checked · Footage: Mixkit'},
  {'say': "Carry yen. Small notes help.", 'video': SV + '51236.mp4', 'vstart': 1, 'big': 'CARRY YEN', 'hl': 0, 'chips': ['現金だけですか？', 'cash only?'], 'min': 1.8, 'note': 'Footage: Mixkit'},
]}

# ---- 11/10: late-night series (c_08 got 4 shares) ----
MK = 'Footage: Mixkit, similar scenes, not these shops'
V3['n_02_late_ramen'] = {'speed': 1.25, 'beats': [
  {'say': "Ramen after ten p.m. near {Akihabara|ɑkihɑbɑɾɑ}? Three counters, checked by Yu, a local office worker.", 'video': SV + '4109.mp4', 'vstart': 1, 'tag': 'AKIHABARA · AFTER 10PM', 'big': 'RAMEN\nAFTER 10PM', 'hl': 1, 'size': 170, 'min': 2.4, 'note': MK},
  {'say': "{Fuku no Ken|fuku noʊ kɛn}. Pork bone ramen by the station. Last order ten thirty, every day.", 'video': SV + '46789.mp4', 'vstart': 1, 'tag': '1 · FUKU NO KEN', 'big': 'L.O. 22:30\nEVERY DAY', 'hl': 0, 'chips': ['1 min from JR', 'under ¥1,000', 'no cards'], 'note': MK},
  {'say': "{Shinpuku Saikan|ʃinpuku sɑikɑn}. Yu's pick. Dark soy ramen, eight hundred eighty yen.", 'video': SV + '46401.mp4', 'vstart': 1, 'tag': "2 · SHINPUKU SAIKAN · YU'S PICK", 'big': 'L.O. 22:30', 'hl': 1, 'chips': ['small ¥880', 'PayPay', 'no cards'], 'note': MK},
  {'say': "{Odoya|oʊdoʊjɑ}. Open until one a.m. Closed Mondays.", 'video': SV + '51250.mp4', 'vstart': 1, 'tag': '3 · ODOYA CHOKKEI', 'big': 'OPEN TILL\n1AM', 'hl': 0, 'chips': ['Tue-Sat', 'closed Mon', 'bring cash'], 'min': 2.2, 'note': MK},
]}
V3['n_03_530am'] = {'speed': 1.25, 'beats': [
  {'say': "This ramen counter in Tokyo is open until five thirty in the morning.", 'video': SV + '4451.mp4', 'vstart': 1, 'big': 'OPEN TILL\n5:30AM', 'hl': 1, 'size': 180, 'min': 2.6, 'note': MK},
  {'say': "{Garyu|gɑɾju} {Tantanmen|tɑntɑnmɛn}, {Yushima|juʃimɑ}. Monday to Saturday. Smoking allowed.", 'video': SV + '46789.mp4', 'vstart': 5, 'tag': 'GARYU TANTANMEN · YUSHIMA', 'big': 'MON-SAT', 'hl': 0, 'chips': ['Sun to 23:00', 'under ¥1,000', 'smoking OK'], 'min': 2.4, 'note': MK},
]}
V3['n_04_midnight'] = {'speed': 1.25, 'beats': [
  {'say': "Still hungry at midnight in east Tokyo? Four places still serving.", 'video': SV + '4231.mp4', 'vstart': 1, 'tag': 'EAST TOKYO · MIDNIGHT', 'big': 'STILL OPEN\nAT MIDNIGHT', 'hl': 1, 'size': 160, 'min': 2.2, 'note': MK},
  {'say': "Iekei ramen in {Ueno|uɛnoʊ}, until three, every day.", 'video': SV + '51239.mp4', 'vstart': 1, 'tag': '1 · YOKOHAMA RAMEN ASAGAYA', 'big': 'TO 3AM\nDAILY', 'hl': 0, 'chips': ['Ueno', 'cards OK'], 'note': MK},
  {'say': "A retro cafe in {Asakusa|ɑsɑkusɑ}, until three, Tuesday to Saturday.", 'video': SV + '4452.mp4', 'vstart': 2, 'tag': '2 · COFFEE LODGE AKAISHI', 'big': 'TO 3AM', 'hl': 1, 'chips': ['closed Mon', 'no cards'], 'note': MK},
  {'say': "{Gyoza|gjoʊzɑ} in {Jimbocho|dʒimboʊtʃoʊ}, until three thirty on Fridays. Closed Saturdays.", 'video': SV + '4109.mp4', 'vstart': 3, 'tag': '3 · SANKOUEN', 'big': 'FRI TO 3:30', 'hl': 0, 'chips': ['closed Sat', 'PayPay'], 'note': MK},
  {'say': "Skewers under the {Ameyoko|ɑmɛjoʊkoʊ} tracks, until midnight, since 1950.", 'video': SV + '4231.mp4', 'vstart': 6, 'tag': '4 · MOTSUYAKI DAITORYO', 'big': 'TO MIDNIGHT', 'hl': 1, 'chips': ['Ueno', 'daily'], 'min': 2.2, 'note': MK},
]}

# ---- 11/11: late-night by area (c_08 format: intro + 4 spots) ----
V3['n_05_ueno_late'] = {'speed': 1.25, 'beats': [
  {'say': "Where to eat after ten p.m. in {Ueno|uɛnoʊ}? Four places, checked by Yu, a local office worker.", 'video': SV + '4231.mp4', 'vstart': 1, 'tag': 'UENO · AFTER 10PM', 'big': 'UENO\nAFTER 10PM', 'hl': 1, 'size': 170, 'min': 2.4, 'note': MK},
  {'say': "Iekei ramen until three a.m., every day.", 'video': SV + '51239.mp4', 'vstart': 1, 'tag': '1 · YOKOHAMA RAMEN ASAGAYA', 'big': 'TO 3AM', 'hl': 0, 'chips': ['daily', 'cards OK'], 'note': MK},
  {'say': "Skewers under the {Ameyoko|ɑmɛjoʊkoʊ} tracks until midnight, since 1950.", 'video': SV + '4109.mp4', 'vstart': 2, 'tag': '2 · MOTSUYAKI DAITORYO', 'big': 'TO MIDNIGHT', 'hl': 1, 'chips': ['daily', 'from ¥180'], 'note': MK},
  {'say': "A standing bar until eleven thirty. Cash only.", 'video': SV + '4451.mp4', 'vstart': 2, 'tag': '3 · TACHINOMI TAKIOKA', 'big': 'TO 23:30', 'hl': 0, 'chips': ['standing', 'cash only', 'smoking OK'], 'note': MK},
  {'say': "Dipping noodles inside the station, last order ten thirty.", 'video': SV + '46401.mp4', 'vstart': 1, 'tag': '4 · ROKURINSHA', 'big': 'L.O. 22:30', 'hl': 1, 'chips': ['atre Ueno 1F', 'daily'], 'min': 2.2, 'note': MK},
]}
V3['n_06_asakusa_late'] = {'speed': 1.25, 'beats': [
  {'say': "Most of {Asakusa|ɑsɑkusɑ} goes dark early. These four don't.", 'video': SV + '4452.mp4', 'vstart': 1, 'tag': 'ASAKUSA · AFTER 10PM', 'big': 'ASAKUSA\nAFTER 10PM', 'hl': 1, 'size': 170, 'min': 2.4, 'note': MK},
  {'say': "A retro cafe until three a.m., Tuesday to Saturday.", 'video': SV + '4451.mp4', 'vstart': 4, 'tag': '1 · COFFEE LODGE AKAISHI', 'big': 'TO 3AM', 'hl': 0, 'chips': ['closed Mon', 'no cards'], 'note': MK},
  {'say': "{Yakiniku|jɑkiniku} until two a.m., open every day.", 'video': SV + '51241.mp4', 'vstart': 1, 'tag': '2 · HON-TOSAYA', 'big': 'TO 2AM', 'hl': 1, 'chips': ['¥6,000-8,000', 'cards OK'], 'note': MK},
  {'say': "An {izakaya|izɑkɑjɑ} on {Hoppy|hɑpi} Street with menus in English, until eleven.", 'video': SV + '4454.mp4', 'vstart': 1, 'tag': '3 · ASAKUSA SAKABA OKAMOTO', 'big': 'TO 23:00', 'hl': 0, 'chips': ['English menu', 'about ¥2,000'], 'note': MK},
  {'say': "Cook-it-yourself {okonomiyaki|oʊkoʊnoʊmijɑki} since 1937, until ten thirty.", 'video': SV + '4231.mp4', 'vstart': 5, 'tag': '4 · SOMETARO', 'big': 'TO 22:30', 'hl': 1, 'chips': ['since 1937', 'from ¥2,000'], 'min': 2.2, 'note': MK},
]}
V3['n_07_kanda_late'] = {'speed': 1.25, 'beats': [
  {'say': "Working late near Tokyo Station? {Kanda|kɑndɑ} still feeds you after ten.", 'video': SV + '4448.mp4', 'vstart': 1, 'tag': 'KANDA · AFTER 10PM', 'big': 'KANDA\nAFTER 10PM', 'hl': 1, 'size': 170, 'min': 2.4, 'note': MK},
  {'say': "Northeast Chinese food, last order ten thirty, open every day.", 'video': SV + '51257.mp4', 'vstart': 2, 'tag': '1 · AJIBO', 'big': 'L.O. 22:30', 'hl': 0, 'chips': ['daily', 'cards OK'], 'note': MK},
  {'say': "Salt and ginger ramen, weekdays until eleven. Cash only.", 'video': SV + '46789.mp4', 'vstart': 3, 'tag': '2 · MANNISH, AWAJICHO', 'big': 'WEEKDAYS\nTO 23:00', 'hl': 1, 'chips': ['cash only', '11 seats'], 'note': MK},
  {'say': "Curry that turns into a curry {izakaya|izɑkɑjɑ} on weekday nights.", 'video': SV + '51250.mp4', 'vstart': 3, 'tag': '3 · TOPCA KANDA', 'big': 'WEEKDAYS\nTO 23:00', 'hl': 0, 'chips': ['weekend to 18:00'], 'note': MK},
  {'say': "Yakitori until eleven, Monday to Friday.", 'video': SV + '4109.mp4', 'vstart': 4, 'tag': '4 · TORI TO CHUHAI TORISU', 'big': 'MON-FRI\nTO 23:00', 'hl': 1, 'chips': ['¥400 table charge', 'cards OK'], 'min': 2.2, 'note': MK},
]}

# ---- Yu's photos: Tenkaippin Akihabara (Nov 10 2026) ----
TK = Y + 'tenkaippin_'
TKN = 'Photos: Yu, Nov 10 2026'
V3['y_01_tenkaippin'] = {'speed': 1.2, 'beats': [
  {'say': "Thick {Kyoto|kjoʊtoʊ}-style ramen in {Akihabara|ɑkihɑbɑɾɑ}. Yu, a local office worker, ate here last night.", 'photo': TK + 'kotteri.jpg', 'focus': (.5, .5), 'tag': 'TENKAIPPIN · AKIHABARA', 'big': 'KOTTERI\nRAMEN', 'hl': 1, 'size': 170, 'min': 2.4, 'note': TKN},
  {'say': "You order on a tablet, with English labels.", 'photo': TK + 'tablet.jpg', 'focus': (.55, .55), 'big': 'ENGLISH\nTABLET', 'hl': 0, 'note': TKN},
  {'say': "{Kotteri|koʊttɛɾi} means rich. The chicken soup is almost as thick as gravy.", 'photo': TK + 'kotteri.jpg', 'focus': (.45, .4), 'big': 'SO THICK', 'hl': 1, 'note': TKN},
  {'say': "Cash only at this shop.", 'photo': TK + 'tablet.jpg', 'focus': (.3, .25), 'big': 'CASH ONLY', 'hl': 0, 'chips': ['お支払いは現金のみ'], 'note': TKN},
  {'say': "Garlic and chili are already in. Don't want them? Say: {ninniku nuki de|nɪnnɪku nuki dɛ}.", 'photo': TK + 'kotteri.jpg', 'focus': (.55, .65), 'big': 'NO GARLIC?', 'hl': 1, 'chips': ['ニンニク抜きで', 'ninniku nuki de'], 'min': 2.6, 'note': TKN},
  {'say': "Add fried rice. Water is self-service.", 'photo': TK + 'fried_rice.jpg', 'focus': (.5, .5), 'big': '+ FRIED RICE', 'hl': 0, 'koru': 'Slurp!', 'min': 2.2, 'note': TKN},
]}

# ---- 11/22: H4 test — exact v1 format (stock video + AI voice + big text + chips, short, no music) with new topics ----
V3['h4_01_otoshi'] = {'speed': 1.25, 'beats': [
  {'say': "Charged for a seat at a Tokyo izakaya? It happens.", 'video': SV + '4109.mp4', 'vstart': 2, 'tag': 'AKIHABARA · IZAKAYA', 'big': 'SEAT\nCHARGE?', 'hl': 1, 'size': 180, 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "{Akatsuka|ɑkɑtsukɑ}, since 1954: four hundred fifty yen per seat.", 'video': SV + '51238.mp4', 'vstart': 2, 'tag': '1 · AKATSUKA', 'big': '¥450\nPER SEAT', 'hl': 0, 'chips': ['since 1954', 'lunch: cash only'], 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "{Torahachi|toɾɑhɑtʃi}, one minute from the station: no charge at all.", 'video': SV + '4447.mp4', 'vstart': 4, 'tag': '2 · TORAHACHI', 'big': 'NO\nCHARGE', 'hl': 1, 'chips': ['1 min from JR', 'cards OK'], 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
]}
V3['h4_02_monday'] = {'speed': 1.25, 'beats': [
  {'say': "Fifty of the three hundred ten places I track in east Tokyo close on Mondays.", 'video': SV + '4451.mp4', 'vstart': 2, 'big': '50 OF 310\nCLOSED MON', 'hl': 1, 'size': 160, 'min': 2.4, 'note': 'From 310 East Tokyo places I track · Footage: Mixkit'},
  {'say': "Check the closed day before you go.", 'video': SV + '20085.mp4', 'vstart': 1, 'big': 'CHECK\nFIRST', 'hl': 0, 'chips': ['定休日は？', 'closed today?'], 'min': 1.8, 'note': 'Footage: Mixkit'},
]}
V3['h4_03_kuramae'] = {'speed': 1.25, 'beats': [
  {'say': "Sweets near {Asakusa|ɑsɑkusɑ}? {Kuramae|kuɾɑmɑɛ} is fifteen minutes' walk.", 'video': SV + '4437.mp4', 'vstart': 2, 'tag': 'NEAR ASAKUSA', 'big': 'KURAMAE\nSWEETS', 'hl': 1, 'size': 170, 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "Dandelion Chocolate. Chocolate drinks, open every day, ten to seven.", 'video': SV + '48686.mp4', 'vstart': 1, 'tag': '1 · DANDELION CHOCOLATE', 'big': 'DAILY\n10–19', 'hl': 0, 'chips': ['chocolate drinks', 'cards OK'], 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "{Clair de Lune|klɛɹ də lun}. Cakes, and a cafe from nine a.m.", 'video': SV + '45086.mp4', 'vstart': 1, 'tag': '2 · CLAIR DE LUNE', 'big': 'CAKES\nFROM 9AM', 'hl': 1, 'chips': ['cafe to 18:00', 'VISA, JCB, IC'], 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
]}
# ---- 11/23: H6 timely (Ueno Christmas Advent 2026: Nov 6–Dec 25, free; enjoytokyo / metropolis) ----
V3['h6_01_ueno_xmas'] = {'speed': 1.25, 'beats': [
  {'say': "Ueno Park has a free Christmas market until December twenty-fifth.", 'video': SV + '4447.mp4', 'vstart': 3, 'tag': 'UENO PARK · FREE', 'big': 'XMAS MARKET\nTO DEC 25', 'hl': 1, 'size': 150, 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not this event'},
  {'say': "By the {Saigo|sɑigoʊ} statue, noon to eleven p.m., every day.", 'video': SV + '46122.mp4', 'vstart': 2, 'tag': 'HAKAMAGOSHI PLAZA', 'big': '12:00–23:00', 'hl': 0, 'chips': ['every day', 'free entry'], 'note': 'Footage: Mixkit, similar scenes, not this event'},
  {'say': "After, skewers at {Daitoryo|dɑitoʊɾjoʊ} by the station, until eleven thirty.", 'video': SV + '4109.mp4', 'vstart': 4, 'tag': 'THEN: MOTSUYAKI DAITORYO', 'big': 'TO 23:30', 'hl': 1, 'chips': ['by Ueno Station', 'cash only'], 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not this shop'},
]}
# ---- 11/23 run: H4a arm (exact v1 format), 11/28 17:00. Facts: data/shops.json Kamiya Bar (checked 2026-10-31) ----
V3['h4_04_kamiya'] = {'speed': 1.25, 'beats': [
  {'say': "A bar by {Asakusa|ɑsɑkusɑ} Station, open since eighteen eighty.", 'video': SV + '4109.mp4', 'vstart': 2, 'tag': 'ASAKUSA · SINCE 1880', 'big': 'KAMIYA\nBAR', 'hl': 1, 'size': 180, 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not this bar'},
  {'say': "Order {Denki Bran|dɛnki bɹæn}, the house brandy liqueur. Four hundred yen.", 'video': SV + '51241.mp4', 'vstart': 1, 'tag': '1 · DENKI BRAN', 'big': '¥400', 'hl': 0, 'size': 200, 'chips': ['house liqueur', 'since 1880'], 'note': 'Footage: Mixkit, similar scenes, not this bar'},
  {'say': "Buy tickets at the register first. Cash only. Closed Tuesdays.", 'video': SV + '4451.mp4', 'vstart': 2, 'tag': '2 · HOW IT WORKS', 'big': 'TICKETS\nFIRST', 'hl': 1, 'chips': ['cash only', 'closed Tue'], 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not this bar'},
]}
# ---- 11/24 run: H4a arm, 11/29. r_h4_01 (charges) got 112 at ~11 h vs r_h4_03 (sweets list) 8: test whether "rule/charge surprise" topics carry the v1 format.
# Facts: data/shops.json Budouya (660 yen cover charge, evenings), Tori to Chuhai Torisu (400 yen + tax appetizer charge), Kurofunetei (no service or table charge);
# smoking: house_rules/tourist_tip of Kissa Kojo, Okamoto, Coffee-sha Kura, Galan, Takioka, Garyu, New Bamboo (all seats) + Sabo Candle (nearly all) = 8; Coffee Dokoro Bonaru non-smoking throughout.
V3['h4_05_cover'] = {'speed': 1.25, 'beats': [
  {'say': "Paying before you order anything? Some Tokyo bars add a cover charge.", 'video': SV + '4451.mp4', 'vstart': 2, 'tag': 'KANDA · UENO', 'big': 'COVER\nCHARGE?', 'hl': 1, 'size': 180, 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "{Budouya|budoːja} in {Kanda|kɑndɑ}: six hundred sixty yen in the evening. {Torisu|toɾisu}: four hundred yen plus tax.", 'video': SV + '51238.mp4', 'vstart': 2, 'tag': '1 · KANDA', 'big': '¥660\n¥400', 'hl': 0, 'chips': ['Budouya, evenings', 'Torisu, + tax'], 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "{Kurofunetei|kuɾofunetei} in {Ueno|ueno}: no service or table charge.", 'video': SV + '4447.mp4', 'vstart': 4, 'tag': '2 · KUROFUNETEI', 'big': 'NO\nCHARGE', 'hl': 1, 'chips': ['hayashi rice', 'closed Mon'], 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
]}
V3['h4_06_smoking'] = {'speed': 1.25, 'beats': [
  {'say': "Yes, some Tokyo cafés still let you smoke inside.", 'video': SV + '46015.mp4', 'vstart': 1, 'tag': 'TOKYO KISSATEN', 'big': 'SMOKING\nINSIDE', 'hl': 1, 'size': 170, 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "Eight places on my list allow it at all or nearly all seats. {Galan|ɡɑɾɑn} in {Ueno|ueno} is one.", 'video': SV + '4447.mp4', 'vstart': 4, 'tag': '1 · ON MY LIST', 'big': '8\nPLACES', 'hl': 0, 'size': 150, 'chips': ['Galan, Ueno', 'Sabo Candle, Jimbocho'], 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "Want clean air? {Bonaru|bonɑɾu} in {Ueno|ueno} is smoke-free throughout.", 'video': SV + '48686.mp4', 'vstart': 2, 'tag': '2 · SMOKE-FREE', 'big': 'BONARU', 'hl': 1, 'size': 170, 'chips': ['non-smoking', 'cash only'], 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
]}
# ---- 11/25 run: H4a arm, 11/30 17:00. Rule topic (r_h4_01 charges 112; r_v_01 late night 136). Facts: data/shops.json house_rules/tourist_tip:
# Ponta Honke "No children under school age"; Takayama Coffee "not for children under 12"; Kurofunetei "Children and strollers welcome"; Kanda Yabu Soba "Children welcome".
V3['h4_07_kids'] = {'speed': 1.25, 'beats': [
  {'say': "Travelling with kids? Some Tokyo restaurants say no.", 'video': SV + '4437.mp4', 'vstart': 2, 'tag': 'KANDA · UENO', 'big': 'NO\nKIDS?', 'hl': 1, 'size': 190, 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "{Ponta Honke|pontɑ honke}: no children under school age. {Takayama|tɑkɑjɑmɑ} Coffee: not for under twelves.", 'video': SV + '4109.mp4', 'vstart': 2, 'tag': '1 · ADULTS ONLY', 'big': 'NOT FOR\nKIDS', 'hl': 0, 'size': 160, 'chips': ['Ponta Honke, Ueno', 'Takayama Coffee, Kanda'], 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "Kids welcome: {Kurofunetei|kuɾofunetei} in {Ueno|ueno}, strollers too, and {Kanda|kɑndɑ} {Yabu|jɑbu} Soba.", 'video': SV + '51239.mp4', 'vstart': 2, 'tag': '2 · KIDS WELCOME', 'big': 'KIDS\nWELCOME', 'hl': 1, 'size': 170, 'chips': ['Kurofunetei, Ueno', 'Kanda Yabu Soba'], 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
]}
# ---- 11/26 run: H4a arm, 12/1 17:00. Rule topic. Facts: data/shops.json house_rules: Aoi Marushin "No bookings for overseas travelers";
# Ponta Honke "Bookings for 2 or more"; Kurofunetei "Bookings 11:30-17:00 are for 1 hour 20 minutes".
V3['h4_08_booking'] = {'speed': 1.25, 'beats': [
  {'say': "Can tourists book a table in Tokyo? Not everywhere.", 'video': SV + '4452.mp4', 'vstart': 2, 'tag': 'ASAKUSA · UENO', 'big': 'CAN I\nBOOK?', 'hl': 1, 'size': 180, 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "{Aoi Marushin|ɑoi mɑɾuʃin}, the tempura house in {Asakusa|ɑsɑkusɑ}: no bookings for overseas travelers.", 'video': SV + '4405.mp4', 'vstart': 2, 'tag': '1 · AOI MARUSHIN', 'big': 'NO\nBOOKINGS', 'hl': 0, 'size': 160, 'chips': ['overseas travelers', 'walk in'], 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "{Ponta Honke|pontɑ honke} books two or more only. {Kurofunetei|kuɾofunetei}: daytime bookings get one hour twenty.", 'video': SV + '51258.mp4', 'vstart': 2, 'tag': '2 · UENO', 'big': '2+ ONLY\n1H 20M', 'hl': 1, 'size': 140, 'chips': ['Ponta Honke', 'Kurofunetei'], 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
]}
# ---- 11/28 run: H4a arm (v1 format), 12/3 17:00. Rule topic. Facts: data/shops.json hours with LO (tools/sim/last_order_stat.py, 2026-11-29): 107 Tokyo shops list a last order; median 30 min before closing; 92 of 107 at least 30 min.
# 2026-11-29 fix per Yu's brief (official pages): Tatsumiya Yodobashi Akiba 11:00-23:00 (LO 22:30); Yakiton Genki: only "Mon-Sat last order 23:00" (closing time differs between listings, not stated).
V3['h4_09_last_order'] = {'speed': 1.25, 'beats': [
  {'say': "Still open? Check the last-order time.", 'video': SV + '4447.mp4', 'vstart': 4, 'tag': 'TOKYO RULE', 'big': 'LAST\nORDER', 'hl': 1, 'size': 190, 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "{Tatsumiya|tɑtsumijɑ} in {Akihabara|ɑkihɑbɑɾɑ} closes at eleven. Last order: ten-thirty.", 'video': SV + '51241.mp4', 'vstart': 1, 'tag': '1 · TATSUMIYA', 'big': '23:00\nLO 22:30', 'hl': 1, 'size': 150, 'chips': ['sukiyaki set', 'cards OK'], 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "Most places on my list stop orders thirty minutes or more before closing. Arrive early.", 'video': SV + '4451.mp4', 'vstart': 2, 'tag': '2 · ON MY LIST', 'big': '92 OF 107', 'hl': 0, 'size': 150, 'chips': ['30+ min before close'], 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
]}
# ---- 11/30 run: H4a arm (v1 format), 12/5 17:00. Rule topic. Facts: Izuei official site (izuei.co.jp/shop, /shopinfo/825), opened in Chrome 2026-11-30:
# Honten bookings by phone only; weekdays 15:00-16:30 only unaju and kabayaki; 11:00-21:00 (L.O. 20:15).
V3['h4_10_phone_booking'] = {'speed': 1.25, 'beats': [
  {'say': "Some Tokyo restaurants still take bookings by phone only.", 'video': SV + '4454.mp4', 'vstart': 2, 'tag': 'TOKYO RULE', 'big': 'PHONE\nONLY', 'hl': 1, 'size': 190, 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "{Izuei|izuei}, the eel house in {Ueno|ueno}: bookings by phone only.", 'video': SV + '4437.mp4', 'vstart': 2, 'tag': '1 · IZUEI HONTEN', 'big': 'CALL TO\nBOOK', 'hl': 1, 'size': 160, 'chips': ['eel', 'Ueno'], 'note': 'Footage: Mixkit, similar scenes, not these shops'},
  {'say': "Weekdays, three to four-thirty: eel only.", 'video': SV + '4451.mp4', 'vstart': 2, 'tag': '2 · WEEKDAYS', 'big': '15:00–16:30\nEEL ONLY', 'hl': 1, 'size': 130, 'chips': ['unaju', 'kabayaki'], 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not these shops'},
]}
# ---- 12/1 run: H4a arm (v1 format), 12/6 17:00. Rule topic (Edo rule). Facts: Komagata Dozeu official site (dozeu.com top, /food/), opened in Chrome 2026-12-01:
# founded 1801; Edo merchant-house build, no second-floor windows on the street so no one looked down on a daimyo procession; shared 'irekomi' seating;
# dozeu nabe 3,480 yen; dozeu nabe set (nabe, dengaku, dozeu soup, pickles, rice) 4,980 yen; web booking available.
V3['h4_11_no_windows'] = {'speed': 1.25, 'beats': [
  {'say': "In old Edo, you could not look down on a lord's procession.", 'video': SV + '4452.mp4', 'vstart': 2, 'tag': 'EDO RULE', 'big': 'NO\nWINDOWS', 'hl': 1, 'size': 190, 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not this shop'},
  {'say': "So {Komagata Dozeu|komɑgɑtɑ doʊzeʊ} in {Asakusa|ɑsɑkusɑ}, open since eighteen oh one, still has no upstairs windows on the street.", 'video': SV + '4403.mp4', 'vstart': 2, 'tag': '1 · KOMAGATA DOZEU', 'big': 'SINCE\n1801', 'hl': 1, 'size': 170, 'chips': ['Asakusa', 'loach hot pot'], 'note': 'Footage: Mixkit, similar scenes, not this shop'},
  {'say': "The loach hot pot set is four thousand nine hundred eighty yen.", 'video': SV + '4405.mp4', 'vstart': 2, 'tag': '2 · THE SET', 'big': '¥4,980\nSET', 'hl': 0, 'size': 170, 'chips': ['hot pot', 'rice', 'soup'], 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not this shop'},
]}
# ---- 12/2 run: H4a arm (v1 format), 12/7 17:00. Rule topic. Facts: Ueno Seiyoken official site, Honten Grill page (news/5433), opened in Chrome 2026-12-02:
# dinner 17:00(17:30)-21:00 (LO 20:00) by reservation only, book by 16:00 the day before; closed Mondays, so Tuesday dinner must be booked by Sunday 16:00;
# lunch 11:00-15:00 (LO 14:00), weekday lunch 7,000 yen (to Dec 17), tax incl., service extra.
V3['h4_12_book_by_four'] = {'speed': 1.25, 'beats': [
  {'say': "Some Tokyo dinners need a booking by four p.m. the day before.", 'video': SV + '46122.mp4', 'vstart': 2, 'tag': 'TOKYO RULE', 'big': 'BOOK BY\n16:00', 'hl': 1, 'size': 190, 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not this restaurant'},
  {'say': "{Ueno|ueno} {Seiyoken|seiːjoʊken} Grill: dinner is by reservation only.", 'video': SV + '33237.mp4', 'vstart': 2, 'tag': '1 · SEIYOKEN GRILL', 'big': 'DINNER\nBOOKED ONLY', 'hl': 1, 'size': 150, 'chips': ['Ueno Park', 'French'], 'note': 'Footage: Mixkit, similar scenes, not this restaurant'},
  {'say': "Closed Mondays, so for Tuesday dinner, book by Sunday, four p.m.", 'video': SV + '4448.mp4', 'vstart': 2, 'tag': '2 · TUESDAY', 'big': 'BOOK BY\nSUNDAY', 'hl': 1, 'size': 170, 'chips': ['closed Mon'], 'min': 2.2, 'note': 'Footage: Mixkit, similar scenes, not this restaurant'},
]}

# 2026-12-10: Monday closures (facts: official sites — Seiyoken Grill 12/2, Izuei 12/4, Isegen 12/5)
V3['h4_13_monday'] = {'speed': 1.25, 'beats': [
  {'say': "Eating out in Tokyo on a Monday? Check first.", 'video': SV + '46122.mp4', 'vstart': 2, 'tag': 'MONDAY RULE', 'big': 'CLOSED\nMONDAYS', 'hl': 1, 'size': 190, 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "{Ueno|ueno} {Seiyoken|seiːjoʊken} Grill, in Ueno Park: closed Mondays.", 'video': SV + '33237.mp4', 'vstart': 2, 'tag': '1 · SEIYOKEN GRILL', 'big': 'CLOSED\nMONDAY', 'hl': 1, 'size': 170, 'chips': ['Ueno Park', 'French'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "{Izuei|izuːeɪ} {Umegawatei|umeɡawateɪ}, the eel house in the park: closed Mondays too.", 'video': SV + '17441.mp4', 'vstart': 2, 'tag': '2 · UMEGAWATEI', 'big': 'ALSO\nCLOSED', 'hl': 1, 'size': 170, 'chips': ['Ueno Park', 'eel'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "{Isegen|iːseɪɡen} in Kanda, monkfish hot pot: closed Mondays.", 'video': SV + '35909.mp4', 'vstart': 2, 'tag': '3 · ISEGEN', 'big': 'CLOSED\nMONDAY', 'hl': 1, 'size': 170, 'chips': ['Kanda', 'hot pot'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "Open on Monday: {Izuei|izuːeɪ} Honten, by the pond, every day of the year.", 'video': SV + '4454.mp4', 'vstart': 2, 'tag': 'OPEN', 'big': 'OPEN\nEVERY DAY', 'hl': 1, 'size': 170, 'chips': ['Izuei Honten', 'eel'], 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
]}

# 2026-12-11: kids rules (facts: official sites — HOMMAGE 11/30, Asakusa Imahan 12/7)
V3['h4_14_kids'] = {'speed': 1.25, 'beats': [
  {'say': "Eating out in Tokyo with kids? Some rooms say no.", 'video': SV + '4437.mp4', 'vstart': 2, 'tag': 'KIDS RULE', 'big': 'CHECK\nTHE AGE', 'hl': 1, 'size': 190, 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "{Hommage|ɔmɑːʒ}, French in Asakusa: children from elementary school age, eating the adult course.", 'video': SV + '48686.mp4', 'vstart': 2, 'tag': '1 · HOMMAGE', 'big': 'SCHOOL AGE\nAND UP', 'hl': 1, 'size': 150, 'chips': ['Asakusa', 'French'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "{Asakusa|ɑːsɑːkuːsɑː} {Imahan|imɑːhɑːn}, the sukiyaki house: upstairs rooms are for junior high age and up.", 'video': SV + '4405.mp4', 'vstart': 2, 'tag': '2 · ASAKUSA IMAHAN', 'big': 'NO KIDS\nUPSTAIRS', 'hl': 1, 'size': 170, 'chips': ['Asakusa', 'sukiyaki'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "With younger kids, you are seated on the ground floor.", 'video': SV + '4404.mp4', 'vstart': 2, 'tag': 'WITH KIDS', 'big': 'GROUND\nFLOOR', 'hl': 1, 'size': 190, 'chips': ['Asakusa Imahan'], 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
]}

# 2026-12-12: fully booked online? walk-in seats (facts: official sites — Isegen 12/5, Kanda Yabu Soba 12/9, Asakusa Imahan 12/7)
V3['h4_15_walk_in'] = {'speed': 1.25, 'beats': [
  {'say': "Fully booked online in Tokyo? Don't give up yet.", 'video': SV + '46122.mp4', 'vstart': 2, 'tag': 'BOOKING RULE', 'big': 'FULL\nONLINE?', 'hl': 1, 'size': 190, 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "{Isegen|iːseɪɡen} in Kanda keeps seats for walk-ins, even when online slots are full.", 'video': SV + '35909.mp4', 'vstart': 2, 'tag': '1 · ISEGEN', 'big': 'WALK-IN\nSEATS', 'hl': 1, 'size': 170, 'chips': ['Kanda', 'hot pot'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "Kanda Yabu Soba seats most guests in order of arrival.", 'video': SV + '4454.mp4', 'vstart': 2, 'tag': '2 · KANDA YABU SOBA', 'big': 'FIRST\nCOME', 'hl': 1, 'size': 190, 'chips': ['Kanda', 'soba'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "{Asakusa|ɑːsɑːkuːsɑː} {Imahan|imɑːhɑːn} takes no bookings for lunch at all. Just go early.", 'video': SV + '4404.mp4', 'vstart': 2, 'tag': '3 · ASAKUSA IMAHAN', 'big': 'LUNCH\nNO BOOKING', 'hl': 1, 'size': 160, 'chips': ['Asakusa', 'sukiyaki'], 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
]}

# 2026-12-13: arrive together (facts: official sites — Isegen /info 12/5, Kanda Yabu Soba /reserve 12/9)
V3['h4_16_arrive_together'] = {'speed': 1.25, 'beats': [
  {'say': "Meeting friends for dinner in Tokyo? Arrive together.", 'video': SV + '4437.mp4', 'vstart': 2, 'tag': 'DOOR RULE', 'big': 'ARRIVE\nTOGETHER', 'hl': 1, 'size': 180, 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "{Isegen|iːseɪɡen} in Kanda: when it's busy, no saving seats inside. Your whole group goes in together.", 'video': SV + '35909.mp4', 'vstart': 2, 'tag': '1 · ISEGEN', 'big': 'NO SAVING\nSEATS', 'hl': 1, 'size': 160, 'chips': ['Kanda', 'hot pot'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "Kanda Yabu Soba: everyone must be there at the booked time, or the booking is cancelled.", 'video': SV + '4454.mp4', 'vstart': 2, 'tag': '2 · KANDA YABU SOBA', 'big': 'LATE?\nCANCELLED', 'hl': 1, 'size': 170, 'chips': ['Kanda', 'soba'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "Wait for your friends outside, then walk in together.", 'video': SV + '46122.mp4', 'vstart': 2, 'tag': 'TIP', 'big': 'MEET\nOUTSIDE', 'hl': 1, 'size': 165, 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
]}

# 2026-12-22: New Year opening (facts: official sites — Imahan 12/21, Seiyoken 12/14, Komagata Dozeu 12/21, Izuei 12/14). Cut from guide/new-year.
V3['h4_17_new_year'] = {'speed': 1.25, 'beats': [
  {'say': "Eating out in Tokyo over New Year? January first is the hard day.", 'video': SV + '4437.mp4', 'vstart': 2, 'tag': 'NEW YEAR', 'big': 'JAN 1\nIS HARD', 'hl': 1, 'size': 190, 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "{Asakusa|ɑːsɑːkuːsɑː} {Imahan|imɑːhɑːn}, the sukiyaki house, is open January first to third. But no lunch menu from December twenty fourth.", 'video': SV + '4404.mp4', 'vstart': 2, 'tag': '1 · ASAKUSA IMAHAN', 'big': 'OPEN\nJAN 1', 'hl': 1, 'size': 190, 'chips': ['Asakusa', 'sukiyaki'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "Ueno {Seiyoken|seɪjoːken} Grill: lunch only, January first to third. Book by December twenty seventh.", 'video': SV + '4454.mp4', 'vstart': 2, 'tag': '2 · SEIYOKEN GRILL', 'big': 'LUNCH\nONLY', 'hl': 1, 'size': 190, 'chips': ['Ueno', 'French'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "{Komagata|komɑːɡɑːtɑː} {Dozeu|doːzjoː}: closed the thirty first and the first, open the second and third.", 'video': SV + '35909.mp4', 'vstart': 2, 'tag': '3 · KOMAGATA DOZEU', 'big': 'OPEN\nJAN 2–3', 'hl': 1, 'size': 180, 'chips': ['Asakusa', 'since 1801'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "{Izuei|izuːeɪ} by the pond: last day the thirtieth, back on the second.", 'video': SV + '46122.mp4', 'vstart': 2, 'tag': '4 · IZUEI HONTEN', 'big': 'BACK\nJAN 2', 'hl': 1, 'size': 190, 'chips': ['Ueno', 'eel'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "Eleven places, day by day, are in our New Year guide. Book this week.", 'video': SV + '17441.mp4', 'vstart': 2, 'tag': 'TIP', 'big': 'BOOK\nTHIS WEEK', 'hl': 1, 'size': 180, 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
]}

# 2026-12-25: phone-only booking (facts: Izuei official site 12/24 and 12/4; Innsyoutei 12/23 and 12/6; JNTO "making reservations"). Cut from guide/phone-booking.
V3['h4_18_phone_only'] = {'speed': 1.25, 'beats': [
  {'say': "The restaurant you want only takes phone calls. In Japanese. Now what?", 'video': SV + '17441.mp4', 'vstart': 4, 'tag': 'PHONE ONLY', 'big': 'PHONE\nONLY?', 'hl': 1, 'size': 200, 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "First, check if you need to call at all. {Izuei|izuːeɪ}, the eel house in Ueno, books private rooms only. For a table, you just walk in.", 'video': SV + '46122.mp4', 'vstart': 5, 'tag': '1 · DO YOU NEED TO?', 'big': 'JUST\nWALK IN', 'hl': 1, 'size': 190, 'chips': ['Izuei Honten', 'Ueno', 'eel'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "Second, ask your hotel's front desk to call for you. Bring the date, the time, a second choice, and your name.", 'video': SV + '4454.mp4', 'vstart': 5, 'tag': '2 · ASK YOUR HOTEL', 'big': 'HOTEL\nCALLS', 'hl': 1, 'size': 190, 'chips': ['date', 'time', '2nd choice', 'name'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "Third, have them ask the cancel fee. One famous place in Ueno Park takes eighty percent the day before.", 'video': SV + '35909.mp4', 'vstart': 5, 'tag': '3 · ASK THE CANCEL FEE', 'big': '80%\nDAY BEFORE', 'hl': 0, 'size': 180, 'chips': ['Innsyoutei', 'course price'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "Our guide has a card in Japanese. Fill it in, and show it at the desk.", 'video': SV + '4404.mp4', 'vstart': 5, 'tag': 'SAVE THIS', 'big': 'SHOW\nTHE CARD', 'hl': 1, 'size': 190, 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
]}

# 2026-12-29: what the staff ask. Cut from guide/staff-questions. Last beat = route to the article (weekly review 12/28).
V3['h4_19_staff_asks'] = {'speed': 1.25, 'beats': [
  {'say': "You walk into a restaurant in Tokyo, and the staff ask you something. Catch just one word.", 'video': SV + '4437.mp4', 'vstart': 3, 'tag': 'WHAT DID THEY SAY?', 'big': 'CATCH\nONE WORD', 'hl': 1, 'size': 190, 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "{Nan-mei|nɑːnmeɪ}. How many people? Hold up your fingers.", 'video': SV + '17441.mp4', 'vstart': 7, 'tag': '1 · AT THE DOOR', 'big': 'NAN-MEI\nHOW MANY?', 'hl': 0, 'size': 180, 'chips': ['hold up fingers'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "{Nomimono|noʊmimoʊnoʊ}. Drinks. In a Japanese pub, you order these first.", 'video': SV + '46122.mp4', 'vstart': 8, 'tag': '2 · AT THE TABLE', 'big': 'NOMIMONO\nDRINKS', 'hl': 0, 'size': 170, 'chips': ['order these first'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "{Genkin|ɡɛnkin}. Cash. Ask at the door if you can use a card.", 'video': SV + '4454.mp4', 'vstart': 8, 'tag': '3 · AT THE TILL', 'big': 'GENKIN\nCASH', 'hl': 0, 'size': 190, 'chips': ['ask at the door'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "All twelve words, with answers you can point at. Tap the link in our profile, then Guides.", 'video': SV + '4404.mp4', 'vstart': 5, 'tag': 'LINK IN PROFILE · GUIDES', 'big': 'ALL 12\nIN PROFILE', 'hl': 1, 'size': 150, 'min': 3.2, 'chips': ['Guides', 'What the staff will ask you'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
]}

# 2027-01-01: Akihabara over New Year. Cut from guide/akihabara (facts: UDX notice of 12/25 and Yodobashi Akiba notice, both opened 12/31).
V3['h4_20_akiba_jan1'] = {'speed': 1.25, 'beats': [
  {'say': "Hungry in Akihabara on January first? Go to one of these two buildings.", 'video': SV + '46122.mp4', 'vstart': 1, 'tag': 'AKIHABARA · JAN 1', 'big': 'OPEN\nJAN 1', 'hl': 1, 'size': 200, 'min': 2.4, 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "One. {Yodobashi|joʊdoʊbɑːʃi} {Akiba|ɑːkiːbɑː}, eighth floor. The restaurant floor is open eleven to nine.", 'video': SV + '4454.mp4', 'vstart': 1, 'tag': '1 · YODOBASHI AKIBA 8F', 'big': '11:00\nTO 21:00', 'hl': 0, 'size': 180, 'chips': ['Jan 1', 'to 22:00 on Jan 2-3'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "Two. The U D X building. Six restaurants are open, with sushi, {monja|mɑːndʒə}, and pork cutlet.", 'video': SV + '46122.mp4', 'vstart': 5, 'tag': '2 · UDX, 2F AND 3F', 'big': '6 PLACES\nOPEN', 'hl': 0, 'size': 170, 'chips': ['sushi', 'monja', 'tonkatsu'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "The catch? Most other restaurants in U D X are closed that day.", 'video': SV + '4454.mp4', 'vstart': 6, 'tag': 'THE CATCH', 'big': 'THE REST\nCLOSED', 'hl': 1, 'size': 170, 'chips': ['UDX', 'Jan 1'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
  {'say': "Names and hours, day by day. Tap the link in our profile, then Guides.", 'video': SV + '46122.mp4', 'vstart': 10, 'tag': 'LINK IN PROFILE · GUIDES', 'big': 'FULL LIST\nIN PROFILE', 'hl': 1, 'size': 150, 'min': 3.2, 'chips': ['Guides', 'Akihabara'], 'note': 'Footage: Mixkit, similar scenes, not these restaurants'},
]}
