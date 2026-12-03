"""Words in Context bank 3 (same format as rw_wic.BANK)."""
from sat_words import W
import rw_wic2, rw_wic  # rw_wic2 adds its words to W first

W3 = {
"benign": ("harmless; gentle", "নিরীহ, ক্ষতিহীন", "বিনাইন"),
"detrimental": ("causing harm", "ক্ষতিকর", "ডেট্রিমেন্টাল"),
"negligible": ("so small it can be ignored", "নগণ্য", "নেগলিজিবল"),
"considerable": ("large in size or amount", "উল্লেখযোগ্য, যথেষ্ট", "কনসিডারেবল"),
"elusive": ("hard to find, catch, or understand", "অধরা", "ইলুসিভ"),
"conspicuous": ("easy to notice", "সুস্পষ্ট, চোখে পড়ার মতো", "কনস্পিকুয়াস"),
"dubious": ("doubtful; probably not true", "সন্দেহজনক", "ডিউবিয়াস"),
"plausible": ("seeming reasonable or likely", "যুক্তিসংগত, সম্ভাব্য", "প্লজিবল"),
"collaborative": ("done by people working together", "যৌথ, সহযোগিতামূলক", "কোলাবোরেটিভ"),
"solitary": ("done alone; living alone", "একাকী", "সলিটারি"),
"competitive": ("trying to win against others", "প্রতিযোগিতামূলক", "কম্পিটিটিভ"),
"robust": ("strong and not easily broken or disproved", "মজবুত, শক্তিশালী", "রোবাস্ট"),
"flimsy": ("weak and easily broken", "ঠুনকো", "ফ্লিমজি"),
"versatile": ("able to be used in many ways", "বহুমুখী", "ভার্সেটাইল"),
"specialized": ("designed for one particular purpose", "বিশেষায়িত", "স্পেশালাইজড"),
"rudimentary": ("basic; not developed", "প্রাথমিক, মৌলিক", "রুডিমেন্টারি"),
"sophisticated": ("advanced and complex", "উন্নত, জটিল", "সফিস্টিকেটেড"),
"dwindle": ("to become gradually smaller", "ক্রমশ কমে যাওয়া", "ডুইন্ডল"),
"flourish": ("to grow well; to be successful", "বিকশিত হওয়া", "ফ্লারিশ"),
"stabilize": ("to become steady", "স্থিতিশীল হওয়া", "স্টেবিলাইজ"),
"praised": ("spoken of with approval", "প্রশংসিত", "প্রেইজড"),
"overlooked": ("not noticed or given attention", "উপেক্ষিত", "ওভারলুকড"),
"exaggerated": ("made to seem larger than it is", "অতিরঞ্জিত", "এগজ্যাজারেটেড"),
"ephemeral": ("lasting a very short time", "ক্ষণস্থায়ী", "এফেমেরাল"),
"enduring": ("lasting a long time", "স্থায়ী", "এনডিউরিং"),
"cooperative": ("willing to work with others", "সহযোগিতাপূর্ণ", "কোঅপারেটিভ"),
"defiant": ("openly refusing to obey", "অবাধ্য, বিদ্রোহী", "ডিফায়েন্ট"),
"apprehensive": ("worried that something bad may happen", "শঙ্কিত", "অ্যাপ্রিহেনসিভ"),
"confident": ("feeling sure", "আত্মবিশ্বাসী", "কনফিডেন্ট"),
"impartial": ("not favoring one side", "নিরপেক্ষ", "ইমপার্শিয়াল"),
"biased": ("unfairly favoring one side", "পক্ষপাতদুষ্ট", "বায়াসড"),
"illuminate": ("to make clear; to light up", "আলোকিত করা, স্পষ্ট করা", "ইলুমিনেট"),
"blur": ("to make less clear", "ঝাপসা করা", "ব্লার"),
"austere": ("plain and without decoration", "সাদামাটা, আড়ম্বরহীন", "অস্টিয়ার"),
"ornate": ("decorated with a lot of detail", "অলংকৃত", "অরনেট"),
"ample": ("more than enough", "প্রচুর", "অ্যাম্পল"),
"meager": ("too small in amount", "অপর্যাপ্ত, সামান্য", "মিগার"),
"deteriorate": ("to become worse", "অবনতি হওয়া", "ডিটেরিওরেট"),
"improve": ("to become better", "উন্নতি হওয়া", "ইমপ্রুভ"),
"vindicated": ("shown to be right after doubt", "সঠিক প্রমাণিত", "ভিন্ডিকেটেড"),
"discredited": ("shown to be wrong; no longer trusted", "অবিশ্বাসযোগ্য প্রমাণিত", "ডিসক্রেডিটেড"),
"concealed": ("hidden", "লুকানো", "কনসিলড"),
"adaptable": ("able to change to suit new conditions", "খাপ খাওয়াতে সক্ষম", "অ্যাডাপটেবল"),
"rigid": ("not able to bend or change", "অনমনীয়", "রিজিড"),
}
W.update(W3)

BANK = [
("Once thought to be ______ to crops, some insects are now known to protect plants by eating the pests that attack them.", "detrimental", ["benign", "negligible", "versatile"], "'Once thought... now known to protect': the blank is the opposite, harmful.", "একসময় ক্ষতিকর ভাবা হলেও কিছু পোকা আসলে ফসল রক্ষা করে।", 2),
("The effect of the new fertilizer on yields was ______: harvests rose by less than one percent, a change too small to matter to farmers.", "negligible", ["considerable", "detrimental", "conspicuous"], "Too small to matter: tiny.", "নতুন সারের প্রভাব নগণ্য ছিল, ফলন ১ শতাংশেরও কম বাড়ে।", 2),
("The snow leopard is so ______ that many researchers who study it for years have never seen one in the wild.", "elusive", ["conspicuous", "cooperative", "benign"], "Never seen even by experts: hard to find.", "তুষার চিতা এত অধরা যে অনেক গবেষক বছরের পর বছর একটিও দেখেননি।", 1),
("The peacock's tail is anything but subtle; its ______ colors make the bird easy to spot from far away.", "conspicuous", ["elusive", "concealed", "austere"], "Easy to spot: very noticeable.", "ময়ূরের পেখমের রং চোখে পড়ার মতো, দূর থেকেও দেখা যায়।", 2),
("Historians consider the letter's claims ______, since it was written decades after the events by someone who was not present.", "dubious", ["plausible", "robust", "impartial"], "Written long after by someone absent: doubtful.", "ঘটনার বহু পরে অনুপস্থিত কারও লেখা, তাই চিঠির দাবি সন্দেহজনক।", 2),
("Although no one has proved it, the idea that the comet brought water to the early Earth is ______, given that comets contain large amounts of ice.", "plausible", ["dubious", "negligible", "rigid"], "'Although not proved' + a reason supporting it: reasonable.", "প্রমাণিত না হলেও ধূমকেতুতে প্রচুর বরফ থাকায় ধারণাটি যুক্তিসংগত।", 3),
("Unlike lions, which hunt in groups, tigers are mostly ______ hunters that stalk their prey alone.", "solitary", ["collaborative", "cooperative", "competitive"], "Hunting alone: solitary.", "সিংহ দলে শিকার করে, কিন্তু বাঘ একা শিকার করে।", 1),
("The discovery was a ______ effort: more than a thousand scientists from forty countries contributed to the experiment.", "collaborative", ["solitary", "competitive", "defiant"], "Many scientists contributed together.", "হাজারের বেশি বিজ্ঞানী একসাথে কাজ করেছেন; এটি যৌথ প্রচেষ্টা।", 1),
("The results proved ______: the same pattern appeared when other teams repeated the study with different methods and samples.", "robust", ["flimsy", "ephemeral", "dubious"], "Held up under different methods: strong.", "ভিন্ন পদ্ধতিতেও একই ফল, তাই ফলাফল মজবুত।", 3),
("Bamboo is remarkably ______: it is used to build houses, scaffolding, furniture, and even bicycles.", "versatile", ["specialized", "flimsy", "rigid"], "Used in many ways.", "বাঁশ বহুমুখী: ঘর, ভারা, আসবাব, এমনকি সাইকেলেও ব্যবহৃত হয়।", 1),
("The woodpecker's skull is highly ______ for its lifestyle, with spongy bone that absorbs the shock of thousands of pecks a day.", "specialized", ["versatile", "rudimentary", "flimsy"], "Built for one particular purpose.", "কাঠঠোকরার মাথার খুলি তার জীবনযাপনের জন্য বিশেষায়িত।", 3),
("The first steam engines were ______ machines that wasted most of their fuel, but later designs became far more efficient.", "rudimentary", ["sophisticated", "versatile", "robust"], "'But later designs... more efficient': first ones were basic.", "প্রথম বাষ্পীয় ইঞ্জিন ছিল প্রাথমিক মানের, পরে অনেক উন্নত হয়।", 2),
("Ancient Polynesian navigators used ______ methods, reading stars, swells, and bird flight to cross thousands of kilometers of open ocean.", "sophisticated", ["rudimentary", "flimsy", "arbitrary"], "Reading stars, swells, and birds to cross oceans: advanced and complex.", "পলিনেশিয়ান নাবিকরা তারা, ঢেউ ও পাখি দেখে পথ চলত; তাদের পদ্ধতি ছিল উন্নত।", 3),
("As the lake dried up, the fish population began to ______, falling from thousands to only a few hundred.", "dwindle", ["flourish", "stabilize", "improve"], "Falling from thousands to hundreds: become smaller.", "হ্রদ শুকিয়ে মাছের সংখ্যা কমতে থাকে।", 1),
("Freed from grazing goats, native plants on the island began to ______, covering hills that had been bare for decades.", "flourish", ["dwindle", "deteriorate", "stabilize"], "Covering bare hills: growing well.", "ছাগল সরানোর পর দ্বীপের গাছপালা বিকশিত হয়।", 2),
("For years her research was ______, but after it helped explain a new disease, scientists around the world began citing it.", "overlooked", ["praised", "exaggerated", "vindicated"], "'For years... but after': at first not noticed.", "বছরের পর বছর তার গবেষণা উপেক্ষিত ছিল, পরে সবাই উদ্ধৃত করে।", 2),
("Rainbows are ______: they appear only while sunlight and raindrops meet at the right angle and vanish within minutes.", "ephemeral", ["enduring", "conspicuous", "rigid"], "Vanish within minutes: short-lived.", "রংধনু ক্ষণস্থায়ী, কয়েক মিনিটেই মিলিয়ে যায়।", 2),
("The friendship between the two poets proved ______, lasting more than fifty years despite long periods apart.", "enduring", ["ephemeral", "flimsy", "competitive"], "Lasting fifty years: long-lasting.", "দুই কবির বন্ধুত্ব পঞ্চাশ বছর টিকেছিল; স্থায়ী।", 1),
("Before her first public speech, the young activist was ______, worried that the crowd would not take her seriously.", "apprehensive", ["confident", "defiant", "indifferent"], "Worried: anxious about what might happen.", "প্রথম বক্তৃতার আগে তরুণ কর্মী শঙ্কিত ছিলেন।", 2),
("A judge must remain ______, deciding the case only on the evidence and not on personal feelings about either side.", "impartial", ["biased", "apprehensive", "defiant"], "Not influenced by feelings about either side: fair.", "বিচারককে নিরপেক্ষ থাকতে হয়।", 1),
("The new telescope images ______ the structure of the distant galaxy, revealing spiral arms that earlier pictures had shown only as a blur.", "illuminate", ["blur", "exaggerate", "conceal"], "Revealing what was blurry: make clear.", "নতুন ছবি গ্যালাক্সির গঠন স্পষ্ট করে।", 2),
("The monastery's rooms are ______, with bare stone walls and only a simple bed and table in each.", "austere", ["ornate", "lavish", "conspicuous"], "Bare walls, simple furniture: plain.", "মঠের ঘরগুলো সাদামাটা, শুধু খাট আর টেবিল।", 2),
("In contrast to the plain exterior, the palace's interior is ______, with carved ceilings, colored glass, and gold-painted walls.", "ornate", ["austere", "meager", "rudimentary"], "'In contrast to plain' + carvings and gold: richly decorated.", "সাদামাটা বাইরের বিপরীতে প্রাসাদের ভেতরটা অলংকৃত।", 1),
("The village's water supply was ______ during the dry season, forcing families to walk hours each day to a distant well.", "meager", ["ample", "considerable", "enduring"], "Walking hours for water: too little.", "শুকনো মৌসুমে গ্রামের পানি অপর্যাপ্ত ছিল।", 2),
("Without regular repairs, the old manuscripts began to ______, their pages cracking and their ink fading.", "deteriorate", ["improve", "flourish", "stabilize"], "Cracking and fading: becoming worse.", "মেরামত ছাড়া পুরোনো পাণ্ডুলিপির অবনতি হয়।", 2),
("Wegener was ______ decades after his death, when new evidence from the ocean floor showed that the continents really do move.", "vindicated", ["discredited", "overlooked", "concealed"], "Shown to be right after doubt.", "মৃত্যুর বহু বছর পর ওয়েগেনার সঠিক প্রমাণিত হন।", 3),
("The study was later ______ when investigators found that much of its data had been invented.", "discredited", ["vindicated", "praised", "exaggerated"], "Invented data: no longer trusted.", "তথ্য বানানো প্রমাণ হওয়ায় গবেষণাটি অবিশ্বাসযোগ্য হয়।", 2),
("Crows are highly ______ birds, thriving in forests, farmland, and crowded cities alike.", "adaptable", ["rigid", "specialized", "solitary"], "Thriving in very different places: able to adjust.", "কাক বন, খেত, শহর সবখানে মানিয়ে নেয়।", 1),
("The factory's schedule was so ______ that workers could not change their shifts even for medical appointments.", "rigid", ["adaptable", "versatile", "benign"], "Could not change at all: inflexible.", "কারখানার সময়সূচি এত অনমনীয় ছিল যে শিফট বদলানো যেত না।", 2),
("Most spiders are ______ to humans; only a few species have venom strong enough to cause serious harm.", "benign", ["detrimental", "defiant", "conspicuous"], "Only a few cause harm, so most are harmless.", "বেশিরভাগ মাকড়সা মানুষের জন্য নিরীহ।", 2),
]

def gen(seed=0):
    old = rw_wic.BANK
    rw_wic.BANK = BANK
    try:
        out = rw_wic.gen(seed)
    finally:
        rw_wic.BANK = old
    return out
