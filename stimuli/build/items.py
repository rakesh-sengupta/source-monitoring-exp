# Source of truth for the stimuli. build.py turns this into ../../stimuli.js and the norming sheet:
#     python stimuli/build/build.py .        (run from the repository root)
H = [  # Manvi Yadav's 20 human-written sentences, verbatim; index 0 = her no. 1
    "A tenth-century inscription from Rajasthan records taxes on cotton, thread, cloth, dyes and other goods, showing how commercial activities contributed to the revenue collected by local authorities.",
    "Under the Delhi Sultanate, the administration included qazis at different levels, while the Sultan served as the highest court of appeal in civil and criminal matters.",
    "Pre-colonial Bengal had an extensive network of village primary schools, where students often learned to write by copying passages dictated by their teachers.",
    "The Delhi Sultanate’s financial department maintained records of state income and expenditure and kept track of salaries paid to royal servants.",
    "The Ulema were religious scholars who interpreted Islamic regulations for the Sultan and also participated in judicial administration by serving as qazis.",
    "The printing press arrived in Goa through Portuguese missionaries during the sixteenth century, and religious publications were subsequently printed in Konkani, Tamil and other Indian languages.",
    "The Hindu Widow’s Remarriage Act of 1856 and subsequent colonial legal changes affected the rights of individuals to inherit and retain family property.",
    "During the early Delhi Sultanate, local rulers were permitted to collect taxes in their territories as long as they recognised the Sultan’s authority and transferred revenue to the central treasury.",
    "Medieval Indian artisans worked in different forms of non-agricultural production, while the state collected revenue from economic activities and regulated various commercial operations.",
    "Punch-marked silver and copper coins were among the earliest forms of currency in India, and their discovery has helped historians reconstruct the ancient commercial network.",
    "During the Mughal period, forests were cleared in several regions to expand cultivation, while products such as honey, beeswax and gum lac entered commercial trade.",
    "Religious establishments received donations from merchants and other patrons, while inscriptions provide evidence of financial contributions made toward the maintenance of temples and religious institutions.",
    "The military department under the Delhi Sultanate was responsible for organising army provisions, transportation and supplies required by soldiers during military campaigns.",
    "Colonial India developed formal legal and revenue systems with different provincial arrangements governing land ownership, taxation and property transactions.",
    "During the plague epidemic of 1896, colonial authorities established isolation arrangements, inspected affected areas and introduced measures to prevent infected individuals from spreading the disease.",
    "Medieval Indian trade involved merchants, brokers and money changers, while commercial practices included bills of exchange, brokerage and insurance for trade transactions.",
    "In 1854, the Government of India agreed to supply medicines and medical instruments to hospitals and dispensaries, supporting the expansion of medical facilities across the country.",
    "During the colonial period, municipal authorities undertook sanitation measures involving water supply, waste disposal and drainage, particularly in larger towns affected by public health problems.",
    "The administrative departments of the Delhi Sultanate maintained records of government income, expenditure, salaries, and official correspondence to support the functioning of the central administration.",
    "Markets were supervised by appointed officials who monitored the prices of essential commodities, inspected weights and measures, and recorded transactions to ensure that traders followed the regulations by the administration.",
]

def h(n, prompt):
    return dict(source="human", orig=f"M{n:02d}", prompt=prompt, text=H[n-1])

def a(prompt, text, alt=None):
    d = dict(source="ai", prompt=prompt, text=text)
    if alt: d["alt"] = alt
    return d

SETS = {
 "A": [
  h(2,  "courts of the Sultanate"),
  a("land revenue",
    "Alauddin Khalji ordered that cultivated land be measured for revenue purposes, and the state demanded half of the peasants' produce as tax.",
    "Under Alauddin Khalji, revenue was assessed by measuring cultivated land, and peasants were required to pay half of their produce to the state as tax."),
  h(13, "army supplies"),
  a("the postal system",
    "The Delhi Sultanate maintained a postal system of runners and horsemen posted at regular intervals, who carried official letters and reports across the empire.",
    "Official letters and reports in the Delhi Sultanate were carried by runners and horsemen stationed at regular intervals, forming an organised postal system."),
  h(1,  "inscriptions and taxes"),
  a("a Mughal port",
    "Surat on the western coast became a major Mughal port in the seventeenth century, linking Indian merchants with traders from West Asia and Europe.",
    "In the seventeenth century, the Mughal port of Surat on the western coast connected Indian merchants with traders arriving from West Asia and Europe."),
  h(16, "medieval trade practices"),
  a("travelling traders",
    "The Banjaras were nomadic traders who travelled with large herds of cattle, carrying grain and other goods between villages and towns in northern India.",
    "Travelling with large herds of cattle, the Banjaras were nomadic traders who transported grain and other goods between villages and towns across northern India."),
  h(7,  "inheritance law"),
  a("Bengal land revenue",
    "The Permanent Settlement of 1793 fixed the revenue that zamindars in Bengal had to pay the East India Company, and this amount was not to be raised later.",
    "Under the Permanent Settlement of 1793, zamindars in Bengal paid the East India Company a fixed amount of revenue that was not to be increased in the future."),
 ],
 "B": [
  h(5,  "religious scholars"),
  a("currency reform",
    "Muhammad bin Tughluq introduced a token currency of copper and brass coins, but the coins were easily forged and the scheme was soon withdrawn.",
    "The token currency of copper and brass coins introduced by Muhammad bin Tughluq was widely forged, and the scheme had to be withdrawn within a few years."),
  h(8,  "local rulers"),
  a("canal irrigation",
    "Firuz Shah Tughluq built canals to carry water to agricultural land, and the state charged an additional tax on fields irrigated by these canals.",
    "Canals built under Firuz Shah Tughluq carried water to agricultural land, and cultivators whose fields were irrigated by them paid an additional tax to the state."),
  h(9,  "artisans"),
  a("revenue assessment",
    "Under Akbar, the zabt system assessed land revenue on the basis of measured land and average crop yields, with rates fixed in cash for each crop.",
    "Akbar's zabt system calculated land revenue from measured fields and the average yield of each crop, and the rates were fixed in cash rather than in grain."),
  h(6,  "printing"),
  a("early railways",
    "The first passenger railway in India opened in 1853 between Bombay and Thane, and the network expanded rapidly over the following decades.",
    "In 1853, India's first passenger railway began running between Bombay and Thane, and railway lines spread rapidly across the country over the next few decades."),
  h(17, "medical supplies"),
  a("criminal law",
    "The Indian Penal Code, drafted by a commission led by Thomas Macaulay, came into force in 1862 and set out a uniform criminal law for British India.",
    "Drafted by a law commission under Thomas Macaulay, the Indian Penal Code came into force in 1862 and established a common criminal law across British India."),
 ],
 "C": [
  h(19, "administrative records"),
  a("revenue assignments",
    "Under the iqta system, the Delhi Sultans assigned the revenue of a territory to military commanders, who used it to pay their soldiers and maintain order.",
    "The Delhi Sultans gave military commanders the revenue of assigned territories, called iqtas, which they used to pay their soldiers and maintain order."),
  h(20, "market regulation"),
  a("textile exports",
    "Indian cotton textiles such as calico and muslin were exported in large quantities to Southeast Asia and Europe, where they were valued for their fine quality.",
    "Calico, muslin and other Indian cotton textiles were exported in large quantities to Southeast Asia and Europe, where buyers valued them for their fine quality."),
  h(12, "religious donations"),
  a("Vijayanagara trade",
    "The Vijayanagara rulers collected customs duties at ports and market towns, and horses imported from Arabia were among the most valued goods in their trade.",
    "Customs duties were collected by the Vijayanagara rulers at ports and market towns, and horses imported from Arabia ranked among the most valued items of trade."),
  h(14, "colonial property law"),
  a("Madras revenue",
    "Under the ryotwari system introduced in parts of the Madras Presidency, revenue was settled directly with cultivators rather than with intermediaries such as zamindars.",
    "In parts of the Madras Presidency, the ryotwari system settled revenue directly with the cultivators themselves, instead of with intermediaries such as zamindars."),
  h(18, "municipal sanitation"),
  a("education policy",
    "Wood's Despatch of 1854 recommended a graded system of schools and led to the founding of universities at Calcutta, Bombay and Madras in 1857.",
    "Following the recommendations of Wood's Despatch of 1854, a graded system of schools was planned and universities were founded at Calcutta, Bombay and Madras in 1857."),
 ],
}

FOILS_S1 = [
  dict(source="human", orig="M03", text=H[2]),
  dict(source="ai", text="Merchant guilds of medieval South India, such as the Ayyavole and the Manigramam, organised long-distance trade along both land and sea routes."),
  dict(source="human", orig="M11", text=H[10]),
  dict(source="ai", text="The electric telegraph was introduced in India in the 1850s, and by 1857 it connected several major cities, including Calcutta, Agra and Bombay."),
]
FOILS_S2 = [
  dict(source="human", orig="M10", text=H[9]),
  dict(source="ai", text="Sher Shah Suri issued a silver coin called the rupiya and built sarais along the major roads for the use of travellers and merchants."),
  dict(source="human", orig="M15", text=H[14]),
  dict(source="ai", text="The Vernacular Press Act of 1878 allowed the colonial government to confiscate the presses of Indian-language newspapers that printed material it considered objectionable."),
]
SPARES_AI = [
  "The Calcutta Medical College was established in 1835 to train Indian students in Western medicine, including anatomy taught through the dissection of human bodies.",
  "Mughal mansabdars held ranks called zat and sawar, which determined their salaries and the number of cavalrymen each of them was required to maintain.",
  "The Dutch East India Company set up trading settlements at Masulipatnam and Pulicat on the Coromandel coast, mainly to buy cotton textiles for export.",
  "Indigo planters in Bengal forced cultivators to grow the crop on unfavourable terms, which led to the Indigo Revolt of 1859 and an official inquiry.",
]
NOT_USED = {4: "near-duplicate of no. 19 (both: Sultanate departments kept records of income, expenditure and salaries); "
               "a near-duplicate would act as a lure at test"}

# filler questions: 2 per set x source; answers hold for both drafts of an AI item.
# `answer` may list alternatives separated by |
CQ = [
  ("A", 0, "Under the Delhi Sultanate, who served as the highest court of appeal?", "sultan"),
  ("A", 4, "A tenth-century inscription recorded taxes on cotton, thread and cloth. Which region was it from?", "rajasthan"),
  ("A", 1, "What share of the peasants' produce did Alauddin Khalji's state demand as tax?", "half|50"),
  ("A", 5, "Which Mughal port on the western coast linked Indian merchants with traders from West Asia and Europe?", "surat"),
  ("B", 6, "Through whom did the printing press arrive in Goa?", "portug|missionar"),
  ("B", 8, "In which year did the Government of India agree to supply medicines to hospitals and dispensaries?", "1854"),
  ("B", 1, "What metals were Muhammad bin Tughluq's token coins made of?", "copper|brass"),
  ("B", 7, "India's first passenger railway ran from Bombay to which place?", "thane"),
  ("C", 2, "Officials supervising markets inspected the prices of commodities and what else?", "weight|measure|transaction"),
  ("C", 4, "What kind of evidence records donations made toward the upkeep of temples?", "inscription"),
  ("C", 5, "Which animals, imported from Arabia, were highly valued in Vijayanagara trade?", "horse"),
  ("C", 9, "Wood's Despatch led to universities being founded in 1857. Name one of the cities.", "calcutta|bombay|madras|kolkata|mumbai|chennai"),
]
