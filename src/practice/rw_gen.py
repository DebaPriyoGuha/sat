"""Reading and Writing generators built on banks of interesting, true facts (science, history, nature,
Bangladesh, space). Each bank line becomes a full SAT-style question with a solution, why each option
is right or wrong, the grammar or logic rule, and a Bangla explanation."""
import random
SEC, EOI = "Standard English Conventions", "Expression of Ideas"
STD = "Which choice completes the text so that it conforms to the conventions of Standard English?"
LOG = "Which choice completes the text with the most logical transition?"
def _it(diff, dom, skill, passage, q, opts, why, solve, expl, bn, concept, gen):
    return dict(kind="rw", diff=diff, domain=dom, skill=skill, passage=passage, q=q, opts=opts, ans=[0], why=why,
                solve=solve, expl=expl, bn=bn, concept=concept, gen=gen)

# ---------- 1. Boundaries: two complete sentences (clause 1, clause 2) ----------
JOIN = [
("Octopuses have three hearts", "two pump blood to the gills, and one pumps it to the rest of the body", 1),
("Honey found in ancient Egyptian tombs was still edible after thousands of years", "its low water content and high acidity stop bacteria from growing", 2),
("A day on Venus is longer than a year on Venus", "the planet spins so slowly that it orbits the Sun before completing one rotation", 2),
("The Sundarbans is the largest mangrove forest in the world", "it stretches across the coasts of Bangladesh and India", 1),
("Bananas are slightly radioactive", "they contain potassium-40, a natural radioactive form of potassium", 2),
("Tardigrades can survive in the vacuum of space", "these tiny animals dry out and enter a state in which their metabolism almost stops", 2),
("Light from the Sun takes about eight minutes to reach Earth", "we always see the Sun as it was a few minutes ago", 2),
("The Great Wall of China is not visible to the naked eye from the Moon", "it is long but far too narrow to be seen from that distance", 2),
("Sharks existed before trees", "the oldest shark fossils are about 450 million years old, while the first trees appeared about 385 million years ago", 3),
("Rabindranath Tagore won the Nobel Prize in Literature in 1913", "he was the first non-European to receive the award", 1),
("Sound cannot travel through empty space", "it needs a material such as air or water to carry its vibrations", 1),
("A teaspoon of material from a neutron star would weigh billions of tons on Earth", "the star packs more mass than the Sun into a ball about 20 kilometers wide", 3),
("Some bamboo species can grow almost a meter in a single day", "their stems grow in many segments at the same time", 2),
("The Padma Bridge opened in 2022", "it gave the southwest of Bangladesh a direct road and rail link across the Padma River to the capital", 1),
("Water expands when it freezes", "ice is less dense than liquid water and floats on top of lakes", 2),
("Koalas sleep up to twenty hours a day", "their diet of eucalyptus leaves gives them very little energy", 1),
("The human brain uses about twenty percent of the body's energy", "it makes up only about two percent of body weight", 3),
("Mount Everest grows a few millimeters each year", "the Indian plate is still pushing slowly into the Eurasian plate", 2),
("Crows can recognize individual human faces", "researchers wearing masks found that crows remembered and scolded them for years", 2),
("The Hubble Space Telescope orbits Earth about fifteen times a day", "each orbit takes roughly ninety-five minutes", 1),
("Jagadish Chandra Bose studied radio waves in the 1890s", "his work on microwaves came decades before radar was developed", 2),
("Hummingbirds can fly backward", "their wings rotate at the shoulder, creating lift on both the forward and the back stroke", 2),
("Saturn would float in a bathtub large enough to hold it", "its average density is lower than that of water", 2),
("The shortest war in recorded history lasted less than an hour", "the Anglo-Zanzibar War of 1896 ended after about forty minutes", 2),
("Glass is made mostly from sand", "heating silica sand with soda and lime produces a clear, hard material", 1),
("Fingerprints form before birth", "they are set in the womb by about the seventeenth week", 1),
("A bolt of lightning is about five times hotter than the surface of the Sun", "it can heat the air around it to roughly 30,000 degrees Celsius", 2),
("Many desert plants open their pores only at night", "this lets them take in carbon dioxide while losing less water", 3),
("The Moon is slowly moving away from Earth", "laser measurements show that the distance grows by about four centimeters each year", 2),
("Penguins cannot fly", "their wings have evolved into stiff flippers that work well for swimming", 1),
("The Indus Valley city of Mohenjo-daro had covered drains more than 4,000 years ago", "its planners built a citywide system to carry wastewater away from houses", 2),
("Antarctica is the largest desert on Earth", "it receives very little precipitation, even though it is covered in ice", 3),
("Elephants can hear sounds through their feet", "they sense low-frequency vibrations that travel through the ground", 2),
("A single cloud can weigh more than a million pounds", "the tiny water droplets inside it are spread over a huge volume of air", 2),
("The Sundarbans is home to the Irrawaddy dolphin", "this rare dolphin lives in both rivers and coastal waters", 2),
("Diamonds and pencil graphite are both made of pure carbon", "the difference lies in how their atoms are arranged", 2),
("The Eiffel Tower grows taller in summer", "heat makes its iron expand by up to fifteen centimeters", 2),
("Starfish have no brain", "a ring of nerves around the mouth coordinates their many tube feet", 2),
("The first computer bug was a real insect", "in 1947, engineers found a moth stuck in a relay of the Harvard Mark II computer", 3),
("Rain has a smell", "scientists call it petrichor, from oils and soil bacteria released when drops hit dry ground", 2),
("Venus spins in the opposite direction to most planets", "on Venus, the Sun rises in the west and sets in the east", 2),
("Jamdani weaving from Bangladesh is on UNESCO's list of intangible cultural heritage", "weavers create the patterns by hand on the loom without drawing them first", 3),
("Hilsa fish swim from the Bay of Bengal into the rivers of Bangladesh to spawn", "the government bans hilsa fishing during the main breeding season", 2),
]
CAP = lambda s: s[0].upper() + s[1:]
def g_join(r):
    out = []
    for i, (a, b, d) in enumerate(JOIN):
        w1 = a.split()[-1]; w2 = b.split()[0]; head = " ".join(a.split()[:-1])
        if r.random() < 0.5: right, rname = f"{w1}; {w2}", "a semicolon"
        else: right, rname = f"{w1}. {CAP(w2)}", "a period"
        opts = [right, f"{w1}, {w2}", f"{w1} {w2}", f"{w1}, and, {w2}" if r.random() < .5 else f"{w1}: and {w2}"]
        why = [f"Correct: {rname} correctly separates two complete sentences.", "Comma splice: a comma alone cannot join two complete sentences.",
               "Run-on sentence: two complete sentences with no punctuation between them.", "Extra punctuation around 'and' breaks the sentence incorrectly."]
        rest = " ".join(b.split()[1:])
        out.append(_it(d, SEC, "Boundaries", f"{head} ______ {rest}.", STD, opts, why,
            f"Both parts are complete sentences: \"{a}\" and \"{CAP(b)}\". Separate them with a period or a semicolon: <b>{right}</b>.",
            "Two complete sentences (independent clauses) can be joined by a period, a semicolon, or a comma + and/but/so. A comma alone is never enough.",
            "দুটি স্বাধীন বাক্যাংশ (প্রতিটির নিজস্ব কর্তা ও ক্রিয়া আছে) শুধু কমা দিয়ে জোড়া যায় না; দাঁড়ি বা সেমিকোলন লাগে, অথবা কমা + and/but/so।",
            "Independent clause + independent clause: use . or ; or , and. Never just a comma (comma splice) or nothing (run-on).", "join"))
    return out

# ---------- 2. Boundaries: nonessential phrase needs a pair of commas ----------
APPOS = [
("Marie Curie", "the first person to win Nobel Prizes in two different sciences", "discovered the elements polonium and radium", 2),
("The axolotl", "a salamander native to lakes near Mexico City", "can regrow lost limbs and even parts of its heart", 2),
("Kalpana Chawla", "an aerospace engineer born in India", "flew on two Space Shuttle missions", 1),
("The Rosetta Stone", "a granite slab carved in 196 BCE", "helped scholars finally read Egyptian hieroglyphs", 2),
("Begum Rokeya", "a pioneering writer and educator from Bengal", "wrote the 1905 story 'Sultana's Dream' about a world run by women", 2),
("The blue whale", "the largest animal known to have ever lived", "has a heart roughly the size of a small car", 1),
("Srinivasa Ramanujan", "a mathematician with almost no formal training", "produced thousands of results that experts still study today", 2),
("The James Webb Space Telescope", "launched on December 25, 2021", "observes the universe mainly in infrared light", 2),
("Fazlur Rahman Khan", "a Bangladeshi American structural engineer", "designed the tube system used in many of the world's tallest buildings", 2),
("The platypus", "one of only a few mammals that lay eggs", "finds its food by sensing electric fields in the water", 1),
("Ada Lovelace", "the daughter of the poet Lord Byron", "wrote what many consider the first computer program in the 1840s", 2),
("Venus", "the hottest planet in the solar system", "is covered by thick clouds of sulfuric acid", 1),
("Ibn al-Haytham", "an eleventh-century scholar in Cairo", "explained that we see because light enters the eye", 2),
("The Atacama Desert", "one of the driest places on Earth", "hosts some of the world's most powerful telescopes", 2),
("Muhammad Yunus", "the founder of Grameen Bank", "shared the 2006 Nobel Peace Prize with the bank itself", 2),
("Mantis shrimp", "small but fierce marine crustaceans", "strike their prey with the speed of a bullet", 3),
("Alan Turing", "a British mathematician", "helped break wartime codes and laid foundations for computer science", 1),
("The Svalbard Global Seed Vault", "a storage site dug into an Arctic mountain", "keeps backup copies of more than a million seed samples", 3),
]
def g_appos(r):
    out = []
    for subj, ap, rest, d in APPOS:
        w = ap.split()[-1]; pre = " ".join(ap.split()[:-1])
        opts = [f"{w},", f"{w}", f"{w};", f"{w}:"]
        why = ["Correct: the comma closes the extra phrase that began with a comma.", "Missing the second comma: the extra phrase must be closed.",
               "A semicolon would cut off the subject from its verb.", "A colon cannot come between a subject and its verb."]
        out.append(_it(d, SEC, "Boundaries", f"{subj}, {pre} ______ {rest}.", STD, opts, why,
            f"\"{ap}\" is extra information about {subj}, opened by a comma. It must be closed by a matching comma before the verb: <b>{w},</b>",
            "Test: remove the phrase between the commas. The sentence still works: \"" + f"{subj} {rest}." + "\"",
            "অতিরিক্ত তথ্যের অংশ (appositive) দুই পাশে কমা দিয়ে আলাদা করতে হয়; শুরুতে কমা থাকলে শেষেও কমা লাগবে।",
            "Nonessential (extra) information is set off by a PAIR of commas (or a pair of dashes, or parentheses). Never mix the two marks.", "appos"))
    return out

# ---------- 3. Form, Structure, and Sense: subject-verb agreement and finite verbs ----------
SVA = [
("The collection of ancient coins in the city museum", "s", ("includes", "include", "including", "to include"), "pieces from more than forty countries", 2),
("The bright colors of a poison dart frog", "p", ("warn", "warns", "warning", "to warn"), "predators that the frog is toxic", 3),
("Each of the planets in our solar system", "s", ("orbits", "orbit", "orbiting", "to orbit"), "the Sun in the same direction", 3),
("The roots of a single rye plant, if laid end to end,", "p", ("stretch", "stretches", "stretching", "to stretch"), "for hundreds of kilometers", 3),
("A flock of starlings", "s", ("moves", "move", "moving", "to move"), "like a single liquid shape across the evening sky", 2),
("The songs that humpback whales sing", "p", ("change", "changes", "changing", "to change"), "slowly from one year to the next", 2),
("The number of languages spoken in Papua New Guinea", "s", ("is", "are", "being", "to be"), "greater than 800", 3),
("Scientists studying the deep ocean", "p", ("have", "has", "having", "to have"), "found fish that glow to attract prey", 1),
("The discovery of penicillin by Alexander Fleming", "s", ("was", "were", "being", "to be"), "partly an accident: mold had grown on a forgotten dish", 2),
("Rice terraces carved into the hills of Bali", "p", ("share", "shares", "sharing", "to share"), "water through a 1,000-year-old system called subak", 2),
("The team of engineers who built the Padma Bridge", "s", ("was", "were", "being", "to be"), "led by Bangladeshi and international experts", 3),
("Tiny glass beads called microtektites", "p", ("form", "forms", "forming", "to form"), "when a meteorite strikes Earth and melts the rock", 2),
("Neither the cat nor the dogs", "p", ("were", "was", "being", "to be"), "afraid of the thunderstorm", 3),
("The study of ancient climates", "s", ("relies", "rely", "relying", "to rely"), "on clues such as tree rings and ice cores", 2),
("The fireflies in the forests of the Great Smoky Mountains", "p", ("flash", "flashes", "flashing", "to flash"), "in sync for a few weeks each summer", 2),
("Every one of the paintings in the exhibition", "s", ("was", "were", "being", "to be"), "made with natural pigments", 3),
("Monarch butterflies", "p", ("travel", "travels", "traveling", "to travel"), "up to 4,800 kilometers to spend the winter in Mexico", 1),
("The library, together with its two reading rooms,", "s", ("closes", "close", "closing", "to close"), "at eight every evening", 3),
("Bees", "p", ("communicate", "communicates", "communicating", "to communicate"), "the location of flowers through a 'waggle dance'", 1),
("The length of a day on Mars", "s", ("is", "are", "being", "to be"), "only about 40 minutes longer than a day on Earth", 2),
("The ruins at Paharpur, a UNESCO World Heritage Site in Bangladesh,", "p", ("include", "includes", "including", "to include"), "a huge Buddhist monastery from the eighth century", 3),
("A pair of identical twins", "s", ("does", "do", "doing", "to do"), "not have identical fingerprints", 3),
("Volcanoes on Jupiter's moon Io", "p", ("erupt", "erupts", "erupting", "to erupt"), "lava fountains many kilometers high", 2),
]
def g_sva(r):
    out = []
    for subj, num, (ok, bad, ing, inf), rest, d in SVA:
        head = "plural" if num == "p" else "singular"
        opts = [ok, bad, ing, inf]
        why = [f"Correct: the {head} verb agrees with the {head} subject.", f"This verb is {'singular' if num == 'p' else 'plural'}, but the subject is {head}.",
               "An -ing form cannot be the main verb of a sentence by itself.", "A 'to' form (infinitive) cannot be the main verb of a sentence."]
        out.append(_it(d, SEC, "Form, Structure, and Sense", f"{subj} ______ {rest}.", STD, opts, why,
            f"Find the true subject (ignore phrases between the subject and the verb). The subject is {head}, so the verb is <b>{ok}</b>.",
            "Cross out prepositional phrases (of..., in..., with...) and extra clauses. Words like each, every one, the number, a pair are singular; 'neither... nor' agrees with the nearer noun.",
            "ক্রিয়াপদ কর্তার সাথে মিলবে (একবচন/বহুবচন)। মাঝখানের of..., in... অংশ বাদ দিয়ে আসল কর্তা খুঁজুন। -ing বা to-রূপ বাক্যের মূল ক্রিয়া হতে পারে না।",
            "Subject-verb agreement: the verb matches the subject's number, not the noun closest to it. Every sentence needs one finite (main) verb.", "sva"))
    return out

# ---------- 4. Transitions ----------
TR = {"contrast": ["However,", "Nevertheless,", "In contrast,", "Still,"], "addition": ["Moreover,", "Additionally,", "Furthermore,", "In addition,"],
      "result": ["Therefore,", "As a result,", "Consequently,", "Thus,"], "example": ["For example,", "For instance,"],
      "sequence": ["Later,", "Afterward,", "Finally,", "Then,"], "similar": ["Similarly,", "Likewise,"]}
TR_MEAN = {"contrast": "shows a contrast or surprise", "addition": "adds a further point in the same direction", "result": "shows a result or consequence",
           "example": "introduces an example", "sequence": "shows a later step in time", "similar": "shows a similar case"}
TR_BN = {"contrast": "বৈপরীত্য", "addition": "অতিরিক্ত তথ্য", "result": "ফলাফল", "example": "উদাহরণ", "sequence": "সময়ের ক্রম", "similar": "সাদৃশ্য"}
TRANS = [
("Most metals are solid at room temperature.", "mercury is a liquid and flows like water.", "contrast", 1),
("Many people believe that goldfish have a three-second memory.", "experiments show that goldfish can remember trained tasks for months.", "contrast", 2),
("The Arctic tern migrates between the Arctic and Antarctica every year.", "it may travel the equivalent of three trips to the Moon and back in its lifetime.", "result", 3),
("Some animals use tools to get food.", "sea otters use rocks to crack open shellfish.", "example", 1),
("Plastic bags take hundreds of years to break down.", "many countries have banned or taxed them.", "result", 1),
("Bangladesh banned thin plastic bags in 2002.", "it was one of the first countries in the world to do so.", "addition", 2),
("Tea originated in China.", "it is now grown widely in India, Sri Lanka, Kenya and the hills of Sylhet.", "contrast", 2),
("The first step in making paper by hand is soaking plant fibers in water.", "the fibers are beaten into a pulp and pressed into sheets.", "sequence", 1),
("Dolphins sleep with one half of their brain at a time.", "some birds rest one brain half during long flights.", "similar", 2),
("Electric cars produce no exhaust while driving.", "they are quieter than cars with gasoline engines.", "addition", 1),
("The Wright brothers' first powered flight in 1903 lasted only 12 seconds.", "within fifty years, jet airliners were crossing oceans.", "contrast", 3),
("Bats are the only mammals capable of true flight.", "they make up about a fifth of all mammal species.", "addition", 2),
("Coral reefs cover less than one percent of the ocean floor.", "they support about a quarter of all marine species.", "contrast", 2),
("Some plants can defend themselves chemically.", "tomato plants release chemicals that make them taste bad to caterpillars.", "example", 2),
("Light travels faster than sound.", "we see lightning before we hear thunder.", "result", 1),
("Satellite images showed that a glacier had retreated two kilometers.", "researchers traveled there to measure the ice directly.", "sequence", 2),
("Early maps of the world were often based on travelers' stories.", "many showed lands and monsters that did not exist.", "result", 2),
("In chess, the queen is the most powerful piece.", "in the board game shogi, the most valuable piece is the king, which cannot be captured without ending the game.", "contrast", 3),
("Fruit flies share about 60 percent of their genes with humans.", "they are widely used to study human diseases.", "result", 2),
("The Silk Road carried silk and spices between Asia and Europe.", "it spread ideas, religions and inventions such as paper.", "addition", 2),
("Owls can turn their heads about 270 degrees.", "their eyes are fixed in place and cannot move in their sockets.", "contrast", 3),
("Sunflowers track the Sun across the sky when they are young.", "mature sunflowers stop moving and mostly face east.", "contrast", 3),
("The ancient Greeks estimated Earth's size using shadows.", "Eratosthenes compared the Sun's angle in two cities to calculate the circumference.", "example", 2),
("Seeds were collected from plants all over the country.", "they were dried, labeled and stored in a cold vault.", "sequence", 1),
("Many deserts are hot during the day.", "temperatures in some deserts can drop below freezing at night.", "contrast", 1),
("Vaccines train the immune system to recognize germs.", "a vaccinated person often fights off an infection before becoming sick.", "result", 2),
("Rice is the main food for more than half of the world's people.", "wheat is a basic food for billions in Europe, North America and South Asia.", "similar", 3),
("The printing press made books cheaper.", "more people learned to read.", "result", 1),
("Some species of jellyfish can reverse their life cycle.", "these jellyfish can return to an earlier stage of life when stressed.", "addition", 3),
("Most snakes hatch from eggs.", "some, such as boa constrictors, give birth to live young.", "contrast", 2),
("The Moon has no atmosphere to spread heat.", "its surface can swing from about 120 °C in sunlight to −130 °C in shadow.", "result", 2),
("Ancient Egyptians used honey to treat wounds.", "modern studies show that some honeys can kill harmful bacteria.", "addition", 3),
("Some trees communicate danger through chemicals.", "acacias attacked by giraffes release a gas that warns nearby acacias.", "example", 2),
("First, the astronauts tested their suits inside the airlock.", "they opened the hatch and stepped into space.", "sequence", 1),
("Bengali was declared a state language of Pakistan in 1956 after years of protest.", "February 21 is now observed worldwide as International Mother Language Day.", "addition", 3),
("Penicillin saved millions of lives in World War II.", "overuse of antibiotics has since helped bacteria become resistant.", "contrast", 2),
("A cheetah can reach 100 kilometers per hour.", "it can keep that speed for only about 30 seconds.", "contrast", 1),
("Paper money was first widely used in China during the Song dynasty.", "European travelers such as Marco Polo were amazed to see it.", "result", 3),
("Earth's magnetic field shields the planet from harmful solar particles.", "it helps many animals, such as sea turtles, find their way.", "addition", 2),
("The volunteers cleaned the riverbank for three months.", "they planted native grasses to hold the soil in place.", "sequence", 1),
("Water boils at 100 °C at sea level.", "on top of Mount Everest it boils at about 70 °C because the air pressure is lower.", "contrast", 2),
("The town had no streetlights for decades.", "residents could see the Milky Way clearly on most nights.", "result", 2),
("Some languages, such as Mandarin, use pitch to change the meaning of words.", "Yoruba, spoken in Nigeria, uses tones to tell words apart.", "similar", 3),
("Many of the world's oldest universities were founded as religious schools.", "Al-Qarawiyyin in Morocco, founded in 859, began as a mosque school.", "example", 2),
("A smartphone today has more computing power than the computers used for the Apollo Moon landings.", "the Apollo guidance computer had about 4 kilobytes of memory.", "example", 3),
]
def g_trans(r):
    out = []
    for a, b, rel, d in TRANS:
        right = r.choice(TR[rel]); others = [k for k in TR if k != rel]; r.shuffle(others)
        wr = [(r.choice(TR[k]), k) for k in others[:3]]
        opts = [right] + [w for w, _ in wr]
        why = [f"Correct: it {TR_MEAN[rel]}, which is how the second sentence relates to the first."] + [f"'{w[:-1]}' {TR_MEAN[k]}, but that is not the relationship here." for w, k in wr]
        out.append(_it(d, EOI, "Transitions", f"{a} ______ {b}", LOG, opts, why,
            f"The second sentence {TR_MEAN[rel].replace('shows', 'gives').replace('adds', 'is')} compared with the first. So the transition is <b>{right[:-1]}</b>.",
            "Read both sentences without the blank and name the relationship (contrast, addition, result, example, time, similarity) before looking at the options.",
            f"দুটি বাক্যের সম্পর্ক: {TR_BN[rel]}। তাই সংযোজক শব্দ '{right[:-1]}' সঠিক।",
            "Transition families: contrast (however, nevertheless), addition (moreover, additionally), result (therefore, as a result), example (for example), time (later, finally), similarity (similarly, likewise).", "trans"))
    return out

# ---------- 5. Rhetorical Synthesis ----------
SYN = [
(["The Mpemba effect is the observation that, under some conditions, hot water can freeze faster than cold water.", "It is named after Erasto Mpemba, a Tanzanian student.", "In 1963, Mpemba noticed it while making ice cream at school.", "Scientists still debate its exact causes."],
 {"introduce the effect to an audience unfamiliar with it": "The Mpemba effect is the surprising observation that hot water can, under some conditions, freeze faster than cold water.",
  "emphasize who noticed the effect and how": "Tanzanian student Erasto Mpemba noticed the effect in 1963 while making ice cream at school.",
  "emphasize that the effect is not fully understood": "Although named in the 1960s, the Mpemba effect still puzzles scientists, who debate its exact causes.",
  "present the year the effect was noticed": "The effect was noticed in 1963."}),
(["The Bengal tiger is the national animal of Bangladesh.", "The Sundarbans is one of the largest remaining tiger habitats.", "A 2018 survey counted 114 tigers in the Bangladesh Sundarbans.", "A 2024 survey counted 125."],
 {"emphasize the increase in the number of tigers": "The number of tigers in the Bangladesh Sundarbans rose from 114 in 2018 to 125 in 2024.",
  "introduce the Sundarbans to an unfamiliar audience": "The Sundarbans, a vast mangrove forest, is one of the largest remaining habitats of the Bengal tiger.",
  "emphasize the tiger's national importance": "The Bengal tiger is the national animal of Bangladesh.",
  "present the 2018 survey result": "A 2018 survey found 114 tigers."}),
(["Voyager 1 was launched by NASA in 1977.", "In 2012, it became the first human-made object to enter interstellar space.", "It carries a 'Golden Record' with sounds and images from Earth.", "Its radio signals take more than 22 hours to reach Earth."],
 {"emphasize the spacecraft's historic achievement": "In 2012, Voyager 1 became the first human-made object to reach interstellar space.",
  "emphasize how far away the spacecraft is": "Voyager 1 is so far away that its radio signals need more than 22 hours to reach Earth.",
  "describe what the spacecraft carries": "Voyager 1 carries a Golden Record of sounds and images from Earth.",
  "state when the spacecraft was launched": "NASA launched Voyager 1 in 1977."}),
(["Wood Wide Web is a nickname for networks of fungi that connect tree roots.", "Through these networks, trees can exchange water, sugar and chemical signals.", "Ecologist Suzanne Simard studied these networks in Canadian forests.", "Some scientists think the evidence for sharing between trees has been overstated."],
 {"present the idea and a reason for caution": "Fungal networks may let trees exchange water and sugar, but some scientists think this evidence has been overstated.",
  "introduce the networks to an unfamiliar audience": "Underground, networks of fungi connect tree roots, letting trees exchange water, sugar and chemical signals.",
  "identify who studied the networks and where": "Ecologist Suzanne Simard studied fungal networks in Canadian forests.",
  "state the nickname for the networks": "The networks are nicknamed the Wood Wide Web."}),
(["Muslin was a very fine cotton cloth made in the Dhaka region.", "It was so light that a long piece could reportedly pass through a ring.", "Its production died out in the nineteenth century.", "Researchers in Bangladesh are now trying to revive it using a rare local cotton plant."],
 {"emphasize the cloth's remarkable quality": "Dhaka muslin was so fine and light that a long piece could reportedly pass through a ring.",
  "emphasize current efforts to bring the cloth back": "Researchers in Bangladesh are trying to revive Dhaka muslin by growing a rare local cotton plant.",
  "explain what muslin was": "Muslin was a fine cotton cloth from the Dhaka region.",
  "state when production ended": "Muslin production ended in the nineteenth century."}),
(["The Fibonacci sequence begins 1, 1, 2, 3, 5, 8, and each term is the sum of the two before it.", "Leonardo of Pisa (Fibonacci) described it in Europe in 1202.", "Indian mathematicians had described the same pattern centuries earlier in studying poetry rhythms.", "The pattern appears in the spirals of sunflower seeds and pinecones."],
 {"emphasize that the pattern was known before Fibonacci": "Centuries before Fibonacci described it in 1202, Indian mathematicians had found the same pattern in poetry rhythms.",
  "connect the sequence to nature": "The Fibonacci pattern appears in nature, in the spirals of sunflower seeds and pinecones.",
  "explain how the sequence is formed": "In the Fibonacci sequence, each term is the sum of the two terms before it.",
  "state when Fibonacci described the sequence": "Fibonacci described the sequence in 1202."}),
(["Crows in Japan have been seen placing walnuts on roads.", "Cars drive over the nuts and crack them.", "The crows wait for traffic lights to turn red before collecting the nuts.", "The behavior suggests crows can plan and learn from their surroundings."],
 {"explain what the behavior suggests about crows": "By using traffic to crack walnuts and waiting for red lights, crows in Japan show that they can plan and learn from their surroundings.",
  "describe the behavior step by step": "Crows in Japan place walnuts on roads, let cars crack them, and collect the nuts when the light turns red.",
  "state where the behavior was observed": "The behavior was observed in Japan.",
  "identify what the crows eat": "The crows eat walnuts."}),
(["Stephen Hawking predicted in 1974 that black holes should give off faint radiation.", "This 'Hawking radiation' would make black holes slowly lose mass.", "It has never been directly observed.", "Physicists have created lab models that behave in similar ways."],
 {"emphasize that the prediction remains unconfirmed": "Although Stephen Hawking predicted it in 1974, Hawking radiation has never been directly observed.",
  "explain what the radiation would do": "Hawking radiation would make black holes slowly lose mass.",
  "describe how physicists have studied the idea": "Physicists have built lab models that behave like Hawking radiation.",
  "state when the prediction was made": "Hawking made the prediction in 1974."}),
]
def g_syn(r):
    out = []
    for notes, goals in SYN:
        keys = list(goals)
        for gi in r.sample(range(len(keys)), 2):
            goal = keys[gi]; right = goals[goal]; wr = [(goals[k], k) for k in keys if k != goal]
            opts = [right] + [s for s, _ in wr]
            why = ["Correct: this sentence does exactly what the goal asks."] + [f"This sentence would {k}, not {goal}." for _, k in wr]
            d = 2 if "emphasize" in goal and "and" not in goal else 3 if "caution" in goal or "suggests" in goal else 1 if "state" in goal else 2
            out.append(_it(d, EOI, "Rhetorical Synthesis", "While researching a topic, a student has taken the following notes:<ul>" + "".join(f"<li>{n}</li>" for n in notes) + "</ul>",
                f"The student wants to {goal}. Which choice most effectively uses relevant information from the notes to accomplish this goal?", opts, why,
                f"Read the goal first: '{goal}'. Only one option does that: <b>{right}</b>",
                "Rhetorical Synthesis: ignore which sentence is most interesting. Choose the one that meets the stated goal.",
                f"লক্ষ্য: '{goal}'। যে বাক্য ঠিক এই কাজটি করে সেটিই উত্তর; শুধু সত্য তথ্য হলে চলবে না।",
                "All options are usually true. The answer is the one that matches the GOAL (audience, emphasis, comparison).", "syn"))
    return out

def gen(seed=1600):
    r = random.Random(seed)
    return g_join(r) + g_appos(r) + g_sva(r) + g_trans(r) + g_syn(r)

if __name__ == "__main__":
    from collections import Counter
    it = gen(); print(len(it), Counter(i["skill"] for i in it), Counter(i["diff"] for i in it))

# ---------- 6. More conventions: possessives, pronouns, tense, colons, modifiers ----------
RULES = {
"poss": ("Boundaries" if False else "Form, Structure, and Sense", "Possessives: 'its' = belonging to it; 'it's' = it is. Singular noun + 's (the bee's); plural noun ending in s + ' (the bees'). 'Their' = belonging to them.",
         "অধিকারবাচক রূপ: its = এর, it's = it is। একবচনে 's, s-এ শেষ বহুবচনে শুধু '।", "Check whether the word shows ownership (possessive) or is just a plural."),
"pron": ("Form, Structure, and Sense", "A pronoun must agree in number with the noun it replaces: singular noun → it/its; plural noun → they/their.",
         "সর্বনাম যে বিশেষ্যের বদলে বসে তার সাথে বচনে মিলবে: একবচন → it/its, বহুবচন → they/their।", "Find the noun the pronoun refers to and check its number."),
"tense": ("Form, Structure, and Sense", "Verb tense must fit the time words in the text (in 1969 → past; currently → present; by next year → future).",
          "সময়সূচক শব্দ দেখে ক্রিয়ার কাল ঠিক করুন: 1969 সালে → অতীত, এখন → বর্তমান।", "Look for time clues such as dates, 'currently', 'since' and 'by the time'."),
"colon": ("Boundaries", "A colon comes after a complete sentence to introduce a list, an explanation or an example. Do not put a colon between a verb and its object.",
          "কোলন (:) একটি সম্পূর্ণ বাক্যের পরে তালিকা বা ব্যাখ্যা আনে; ক্রিয়া ও কর্মের মাঝে কোলন বসে না।", "Ask: is the part before the punctuation a complete sentence?"),
"mod": ("Form, Structure, and Sense", "A modifying phrase at the start of a sentence must be followed right away by the noun it describes (no dangling modifiers).",
        "বাক্যের শুরুর বর্ণনামূলক অংশের ঠিক পরেই যাকে বর্ণনা করছে সেই বিশেষ্য বসবে।", "Ask: who or what is doing the action in the opening phrase?"),
"list": ("Boundaries", "Items in a list are separated by commas. When items already contain commas, separate them with semicolons.",
         "তালিকার উপাদান কমা দিয়ে আলাদা হয়; উপাদানের ভেতরে কমা থাকলে সেমিকোলন লাগে।", "Count the items and check how they are separated."),
}
EXPL = [
("The honeybee colony protects ______ queen fiercely, surrounding her with guards at all times.", ["its", "it's", "their", "its'"], "poss", 1),
("Scientists studying the ______ flight patterns found that the birds use Earth's magnetic field to navigate.", ["geese's", "geeses", "geeses'", "geese"], "poss", 2),
("The ______ nests, built from twigs and mud by both parents, can last for many years.", ["eagles'", "eagles", "eagle's's", "eagles's"], "poss", 2),
("The city of Petra in Jordan is famous for ______ buildings carved directly into rose-colored cliffs.", ["its", "it's", "their", "they're"], "poss", 1),
("When the two rival teams finally met, ______ coaches shook hands before the match.", ["their", "there", "they're", "its"], "poss", 1),
("Every winter, monarch butterflies cluster on fir trees in Mexico, where ______ bodies are protected from freezing by the forest canopy.", ["their", "its", "it's", "there"], "pron", 2),
("The International Space Station travels at about 28,000 kilometers per hour; ______ crew sees around sixteen sunrises every day.", ["its", "their", "it's", "they're"], "pron", 2),
("Fireflies produce light through a chemical reaction; ______ glow wastes almost no energy as heat.", ["their", "its", "it's", "they're"], "pron", 2),
("The jury reached ______ decision after three days of discussion.", ["its", "their", "it's", "they're"], "pron", 3),
("In 1969, Neil Armstrong and Buzz Aldrin ______ the first humans to walk on the Moon.", ["became", "become", "will become", "are becoming"], "tense", 1),
("The Bangladesh national cricket team ______ its first Test match in 2000, against India in Dhaka.", ["played", "plays", "will play", "has been playing"], "tense", 1),
("Since its launch in 1990, the Hubble Space Telescope ______ more than a million observations.", ["has made", "made", "will make", "makes"], "tense", 2),
("By the time the rescue team arrived, the flood waters ______ already begun to fall.", ["had", "have", "will have", "are"], "tense", 3),
("Researchers currently ______ that the Amazon rainforest produces much of its own rainfall.", ["think", "thought", "had thought", "will have thought"], "tense", 2),
("The museum's collection includes three famous objects ______ a meteorite from Mars, a dinosaur egg and a 2,000-year-old map.", ["objects:", "objects", "objects, including:", "objects; such as"], "colon", 2),
("The recipe needs ______ flour, sugar, eggs and butter.", ["only", "only:", "only;", "only, and:"], "colon", 2),
("Marie Curie made a remarkable choice ______ she refused to patent the process for isolating radium, so other scientists could use it freely.", ["choice:", "choice", "choice, and", "choice, she"], "colon", 3),
("Desert foxes have one striking feature ______ huge ears that release body heat.", ["feature:", "feature;", "feature, and", "feature that is:"], "colon", 2),
("Hiking through the rainforest, ______", ["the researchers spotted a rare orchid.", "a rare orchid was spotted by the researchers.", "a rare orchid caught the researchers' eye.", "the rare orchid was hard to miss."], "mod", 3),
("Built in the seventeenth century, ______", ["the Lalbagh Fort in Dhaka was never completed.", "historians say that the Lalbagh Fort in Dhaka was never completed.", "nobody completed the Lalbagh Fort in Dhaka.", "visitors learn that the Lalbagh Fort was never completed."], "mod", 3),
("Known for its long migration, ______", ["the Arctic tern flies from pole to pole each year.", "scientists track the Arctic tern from pole to pole.", "pole-to-pole flights are made by the Arctic tern.", "people admire the Arctic tern's flights."], "mod", 3),
("The tour visited Paris, France; Rome, Italy; ______ Lisbon, Portugal.", ["and", "and;", ", and", "and,"], "list", 3),
("Octopuses can taste with their arms, change color in milliseconds ______ squeeze through any hole larger than their beak.", ["and", "and:", "and;", ", and;"], "list", 2),
]
def g_expl(r):
    out = []
    for passage, opts, rk, d in EXPL:
        skill, rule, bn, tip = RULES[rk]
        why = [f"Correct: {rule.split('.')[0].lower()}."] + [f"'{o}' breaks the rule: {rule.split(':')[0].lower() if ':' in rule.split('.')[0] else rule.split('.')[0].lower()}." for o in opts[1:]]
        out.append(_it(d, SEC, skill, passage, STD, opts, why, f"{rule} So the answer is <b>{opts[0]}</b>.", tip, bn, rule, "expl_" + rk))
    return out
_old_gen = gen
def gen(seed=1600):
    return _old_gen(seed) + g_expl(random.Random(seed + 1))

# ---------- extra banks ----------
import rw_bank2 as _b2, rw_bank3 as _b3
for _n in ("JOIN", "APPOS", "SVA", "TRANS", "EXPL", "SYN"):
    _seen = {str(x[0])[:25] for x in globals()[_n]}
    for _b in (_b2, _b3):
        _new = [x for x in getattr(_b, _n, []) if str(x[0])[:25] not in _seen]
        globals()[_n].extend(_new); _seen |= {str(x[0])[:25] for x in _new}
