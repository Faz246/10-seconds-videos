import json,subprocess,re
C="#shorts #youtubeshorts #shortsvideo #didyouknow #facts #amazingfacts #interestingfacts #science #sciencefacts #education #learning #knowledge #curiosity #explained #animation #funfacts #dailyfacts #todayilearned"
U="https://raw.githubusercontent.com/Faz246/10-seconds-videos/videos/week2/"
V=[
dict(date="2027-01-01",slot="early",f="fri_bite.mp4",region="Indonesia and Malaysia",title="Which Animal Bites Hardest? 🐊🦛🦁 10 Seconds to Answer #Shorts",
 d="Which animal has the strongest bite: lion, hyena, hippo or saltwater crocodile? You have 10 seconds.\n\nThe saltwater crocodile wins. Scientists measured about 16,460 newtons (3,700 pounds of force), the strongest bite ever measured in a living animal. Great white sharks may come close or beat it, but that number is from a computer model, not a measurement.\n\nDid you pick the croc? Tell us in the comments.\n\nSubscribe for a new quiz every week.\n\nSources: Erickson et al., PLoS ONE (2012), National Geographic, BBC Science Focus, Discover Wildlife.",
 h=C+" #quiz #10secondstoanswer #animalquiz #trivia #quiztime #animals #animalfacts #crocodile #saltwatercrocodile #hippo #lion #hyena #biteforce #strongestbite #wildlife #dangerousanimals #predators #reptiles #buaya #guesstheanswer",
 lang="id",lt="Hewan Mana yang Gigitannya Paling Kuat? 🐊🦛🦁 10 Detik",ld="Singa, hyena, kuda nil atau buaya muara: gigitan siapa yang paling kuat? Kamu punya 10 detik.\n\nJawabanmu benar? Tulis di komentar.",
 tags=["strongest bite force","which animal has the strongest bite","strongest bite in the world","animal bite force","saltwater crocodile bite force","crocodile vs hippo","hippo bite force","lion vs hyena bite","animal quiz","10 seconds to answer","crocodile bite","strongest animal bite","gigitan buaya","buaya muara"]),
dict(date="2027-01-02",slot="early",f="sat_sun.mp4",region="Europe",title="Why Is It Winter When Earth Is Closest to the Sun? ☀️❄️ #Shorts",
 d="Earth is closest to the Sun in early January, so why is it winter in the north? In 2027 the closest point, called perihelion, is on 3 January at about 02:33 UTC, when the Sun is about 147.1 million km away. In July it is about 152.1 million km.\n\nDistance is not the reason for the seasons. Earth leans, and in January the north tips away from the Sun, so its sunlight arrives low and spreads out. In the south it is summer.\n\nIs it winter or summer where you live? Tell us in the comments.\n\nSubscribe for a new \"why\" every day.\n\nSources: NASA Space Place, EarthSky, OpenStax Astronomy.",
 h=C+" #perihelion #earth #sun #winter #summer #seasons #space #astronomy #solarsystem #planets #orbit #january #spacefacts #quiz #10secondstoanswer #geography #earthfacts #erde #sonne",
 lang="de",lt="Der Sonne am nächsten: Warum ist trotzdem Winter? ☀️❄️",ld="Anfang Januar ist die Erde der Sonne am nächsten, trotzdem ist es bei uns Winter. Der Grund ist nicht der Abstand, sondern die geneigte Erdachse.\n\nHast du es gewusst? Schreib es in die Kommentare.",
 tags=["perihelion 2027","earth closest to the sun","why is it winter when earth is closest to the sun","perihelion","what causes seasons","why do we have seasons","earth tilt","earth orbit","closest to the sun january","winter explained","space facts","perihel 2027","warum ist es im winter kalt"]),
dict(date="2027-01-03",slot="late",f="sun_tornado.mp4",th="sun_tornado_thumb.png",region="Worldwide / India and United States",title="12 Types of Tornado Explained 🌪️ From Dust Devil to Multi-Vortex",
 d="The types of tornado, explained in about four minutes: dust devil, gustnado, fire whirl, landspout, waterspout, rope, cone, stovepipe, wedge, multi-vortex, satellite and rain-wrapped. Three of them are only look-alikes.\n\n0:00 What makes a tornado real?\n0:23 Dust devil\n0:38 Gustnado\n0:52 Fire whirl and fire tornado\n1:08 Landspout\n1:23 Waterspout\n1:39 How the big ones form\n1:58 Rope\n2:11 Cone\n2:23 Stovepipe\n2:34 Wedge\n2:50 Multi-vortex tornado\n3:06 Satellite tornado\n3:19 Rain-wrapped tornado\n3:33 One tornado, many shapes\n3:48 If a warning comes\n\nWhich one would scare you most? Tell us in the comments.\n\nSubscribe for more \"why\" videos.\n\nDrawings are not to scale. Sources: NOAA National Severe Storms Laboratory, US National Weather Service, NOAA Ocean Service, Library of Congress, Penn State Meteorology, AccuWeather, The Weather Channel, CDC.",
 h="#tornado #tornadoes #typesoftornadoes #multivortextornado #firetornado #firenado #firewhirl #waterspout #landspout #dustdevil #gustnado #wedgetornado #ropetornado #supercell #storm #thunderstorm #weather #extremeweather #severeweather #meteorology #stormchasing #science #sciencefacts #nature #earthscience #geography #education #explained #animation #learning #facts #didyouknow #curiosity #tornadosafety #whirlwind",
 lang="hi",lt="बवंडर कितने तरह के होते हैं? 🌪️ 12 प्रकार आसान भाषा में",ld="धूल का छोटा बवंडर, आग का बवंडर, पानी पर बनने वाला बवंडर और विशाल वेज टॉरनेडो: 12 प्रकार, करीब चार मिनट में।\n\nआपको सबसे डरावना कौन सा लगा? कमेंट में बताएँ।",
 tags=["types of tornadoes","multi vortex tornado","fire tornado","firenado","fire whirl","waterspout","landspout","dust devil","gustnado","wedge tornado","rope tornado","how do tornadoes form","tornado explained","tornado types"]),
dict(date="2027-01-04",slot="early",f="mon_lava.mp4",region="Japan",title="Why Does Lava Shoot Up Like a Fountain? 🌋 Kilauea #Shorts",
 d="Why does lava shoot up like a fountain at Kilauea, Hawaii? Deep down, gas is dissolved in the magma. As the magma rises, the pressure drops, the gas forms bubbles that swell, and they drive the lava out, much like a shaken soda bottle.\n\nOn 28 December 2026, a Kilauea lava fountain reached more than 200 m and lasted about two hours. Scientists are still studying what starts and stops each one.\n\nWould you watch one from a safe distance? Tell us in the comments.\n\nSubscribe for a new \"why\" every day.\n\nSources: US Geological Survey (Hawaiian Volcano Observatory), Science News.",
 h=C+" #volcano #lava #kilauea #hawaii #lavafountain #magma #eruption #volcanoes #geology #earthscience #nature #hawaiivolcano #volcanofacts #naturefacts #geography #earth #火山 #溶岩 #キラウエア",
 lang="ja",lt="なぜ溶岩は噴水のように噴き上がるの？🌋 キラウエア火山",ld="地下深くでは、ガスがマグマに溶けています。マグマが上がると圧力が下がり、泡がふくらんで溶岩を押し出します。振った炭酸飲料と似ています。\n\n安全な場所から見てみたいですか？コメントで教えてください。",
 tags=["kilauea","kilauea eruption","lava fountain","why does lava shoot up","how do volcanoes erupt","hawaii volcano","kilauea lava fountain","volcano eruption explained","lava","magma vs lava","volcano facts","キラウエア火山","溶岩"])]
S=json.load(open('../../schedule.json')); keys={(s['date'],s['slot']) for s in S}; past=open('../../past_titles.txt').read()
W=[]
for v in V:
    p='../'+v['f']; q=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,pix_fmt:format=duration,size','-of','json',p])); s=[x for x in q['streams'] if x['codec_type']=='video'][0]
    e=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','volumedetect','-vn','-f','null','-'],capture_output=True,text=True).stderr; mean,mx=[float(re.search(k+r': (-?[\d.]+)',e)[1]) for k in('mean_volume','max_volume')]
    dur=float(q['format']['duration']); mb=int(q['format']['size'])/1048576; h=v['h'].split(); tl=len(','.join(v['tags'])); desc=v['d']+'\n\n'+v['h']
    print(v['f'],s['width'],s['height'],dur,f'{mb:.1f}MB',mean,mx,'title',len(v['title']),'hash',len(h),'tags',len(v['tags']),tl,'desc',len(desc.encode()))
    short=v['slot']=='early'
    assert len(set(h))==len(h)<=58 and tl<480 and 10<=len(v['tags'])<=14 and len(v['title'])<100 and len(v['lt'])<100 and len(desc.encode())<5000 and mb<40 and mx<-1 and -16<mean<-12 and len(q['streams'])==2
    assert (11<=dur<=14.05 and s['height']==1920 and v['title'].endswith('#Shorts')) if short else (185<=dur<=300 and s['height']==1080)
    assert '<' not in desc and '>' not in desc
    o=dict(date=v['date'],approved=True,region=v['region'],youtube_id=None,video_url=U+v['f'],title=v['title'],description=desc,language_code=v['lang'],localized_title=v['lt'],localized_description=v['ld'],slot=v['slot'],tags=v['tags'])
    if 'th' in v:o['thumbnail_url']=U+v['th']
    if (v['date'],v['slot']) not in keys: S.append(o)
    line=v['date']+'  '+v['title'].replace(' #Shorts','')
    if line not in past: W.append(line)
json.dump(S,open('../../schedule.json','w'),ensure_ascii=False,indent=1)
bus='2026-12-25  10 Seconds Before a Bus Tire Blows Out 🚌💥'
if bus not in past: W.insert(0,bus)
open('../../past_titles.txt','w').write(past.rstrip('\n')+'\n'+'\n'.join(W)+'\n')
