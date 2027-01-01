#!/usr/bin/env python3
"""TikTok stories before and after each video / film part (Omar, 23 Dec 2026). Posted by hand by Omar. One line per story, soft wording. Renders tools/story.js in Arabic -> stories/tt_pairs/<date>_<name>_1before|2after.jpg"""
import json,subprocess,os,sys
os.chdir('/home/claude/btbtp-media/tools');S='../scenes/'
V=[
('poops','2026-12-26',S+'ai40_poop_hard.jpg',S+'ai40_poop_liquid.jpg','مين تعبان أكتر؟','نزل الفيديو: معركة بالمعدة.'),
('bottle','2026-12-29',S+'ai42_bottle_phone_sofa_prograf.jpg',S+'ai28_kidney_prograf_clock.jpg','مين عم ينقّ عالكنباية؟','نزل الفيديو: القنينة معصّبة.'),
('lab','2026-12-30',S+'ai33_reception_whisper.jpg',S+'ai33_reception_whisper.jpg','شو همستلي بالمختبر؟','نزل الفيديو: همسة المختبر.'),
('tank','2027-01-02',S+'ai38_tank_still.jpg',S+'ai38_tank_still.jpg','شو قصة هالخزّان؟','نزل الفيديو: السؤال المحرج.'),
('grapefruit','2027-01-05',S+'ai45_p1_flirt.jpg',S+'ai45_p4_heartbroken.jpg','قصة حب بالمطبخ… بتزبط؟','نزل الفيديو: حب ما كمّل.'),
('backtowork','2027-01-06',S+'ai46_p2_bloodcell_bed.jpg',S+'ai46_p1_megaphone.jpg','مين رح يوعّيه؟','نزل الفيديو: الكل عالشغل.'),
('shy','2027-01-09',S+'ai44_kidney_listen.jpg',S+'ai44_kidney_thumbsup_scar.jpg','شو السؤال اللي خجّل الكلوة؟','نزل الفيديو: الخالات سمعوا كل شي.'),
('firstday','2027-01-12',S+'ai47_p1_office.jpg',S+'ai47_p4_buried.jpg','أوّل يوم شغل… شو لقيت؟','نزل الفيديو: أوّل يوم شغل.'),
('thieves','2027-01-13',S+'ai48_p3_spoon_thief.jpg',S+'ai48_p4_masks_off.jpg','شو عم يسرق؟','نزل الفيديو: حراميّين بقلب الجسم.'),
('wifi','2027-01-16',S+'ai49_p1_souad.jpg',S+'ai49_p3_list.jpg','ليش سعاد ضايعة؟','نزل الفيديو: سعاد والواي فاي.'),
('cage','2027-01-19',S+'ai50_p1_cage.jpg',S+'ai50_p4_open_door.jpg','الباب مسكّر أو مفتوح؟','نزل الفيديو: القفص المفتوح.'),
('film1','2027-01-20',S+'lf1_gasp_vertical.jpg','../video/lf1_stills/S1_aunties_smaller.jpg','مين دفع الحساب؟','نزل الجزء الأوّل: وقفنا عن الشغل.'),
('film2','2027-01-23',S+'lf1_heart_vertical.jpg',S+'lf1_heart_vertical.jpg','مين جايي يشتكي؟','نزل الجزء التاني: القلب معصّب.'),
('film3','2027-01-26','../video/lf1_stills/S3_dialysis_room.jpg','../video/lf1_stills/S4_banana_out.jpg','مين الضيف الجديد؟','نزل الجزء التالت: وصلت الماكينة.'),
('film4','2027-01-27',S+'e12_arrive.png',S+'e12_retire.png','مين عم يدقّ الباب؟','نزل الجزء الأخير: الكلوة الجديدة.'),
('salt1','2027-01-30','../refs/salt_villain_master.jpg',S+'salt_p2_disguise.jpg','مين قاعد عطاولتك؟','نزل الفيديو: المتنكّر بالخزانة.'),
('salt2','2027-02-02',S+'salt2_p2_fridge.jpg',S+'salt2_p1_bread.jpg','مين ساكن بالبرّاد؟','نزل الفيديو: الملح وصل قبلك.'),
('salt3','2027-02-03',S+'salt3_p2_suitcase.jpg',S+'salt3_p1_jealous.jpg','لوين رايح بالشنطة؟','نزل الفيديو: مين قاعد محلّي؟'),
('baby','2027-02-06',S+'ai54_p1_sneak.jpg',S+'ai54_p2_chase.jpg','شو عم توشوشو؟','نزل الفيديو: العريس هرب.'),
('promise','2027-01-01',S+'ai55_p1_goodbye.jpg',S+'gemini_kidney_promise_orig.jpg','باي باي لمين؟','نزل الفيديو: وعد الكلوة.'),
('sheep','2027-01-08',S+'ai56_p1_sheep.jpg',S+'ai56_p3_secret.jpg','مين عم يدقّ دربكّة هون؟','نزل الفيديو: خروف الدبكة.'),
('court','2027-01-15',S+'ai57_p2_complainants.jpg',S+'ai57_p1_court.jpg','مين جايي يشتكي عالدوا؟','نزل الفيديو: الدوا بالمحكمة.'),
('toilet','2027-01-22',S+'ai58_p1_toilet.jpg',S+'ai58_p3_party.jpg','مين نقل يسكن بالحمّام؟','نزل الفيديو: حلّ عنّي.'),
('mosquito','2027-01-14',S+'mosquito_p1_critic.jpg',S+'mosquito_p2_takeaway.jpg','مين قرصت هالناموسة؟','نزل الفيديو: الناموسة الذوّاقة.')]
if __name__=='__main__':
    out='../stories/tt_pairs';os.makedirs(out,exist_ok=True);only=sys.argv[1:]
    for n,d,p1,p2,a,b in V:
        if only and n not in only: continue
        for k,(p,eb,t) in enumerate(((p1,'بعد شوي عالصفحة',a),(p2,'جديد',b)),1):
            assert os.path.exists(p),p
            json.dump(dict(photo=p,pos='50%',eyebrow=eb,ar=t,en=''),open('_tt.json','w'));subprocess.run(['node','story.js','_tt.json',f'{out}/{d}_{n}_{k}{"before" if k==1 else "after"}.jpg','ar'],check=True)
    os.remove('_tt.json')
