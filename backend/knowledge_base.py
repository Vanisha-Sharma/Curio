QUESTIONS = [
    {
        "id": 1,
        "text": "I enjoy building or fixing things with my hands.",
        "type": "R"
    },
    {
        "id": 2,
        "text": "I like solving complex mathematical or scientific problems.",
        "type": "I"
    },
    {
        "id": 3,
        "text": "I enjoy drawing, painting, writing, or making music.",
        "type": "A"
    },
    {
        "id": 4,
        "text": "I like helping people with their personal problems.",
        "type": "S"
    },
    {
        "id": 5,
        "text": "I enjoy leading a group or convincing people of my ideas.",
        "type": "E"
    },
    {
        "id": 6,
        "text": "I like organising files, data, or following clear instructions.",
        "type": "C"
    },
    {
        "id": 7,
        "text": "I enjoy working with machines, tools, or electronics.",
        "type": "R"
    },
    {
        "id": 8,
        "text": "I like doing experiments or researching how things work.",
        "type": "I"
    },
    {
        "id": 9,
        "text": "I enjoy expressing myself through creative projects.",
        "type": "A"
    },
    {
        "id": 10,
        "text": "I like teaching or explaining things to others.",
        "type": "S"
    },
    {
        "id": 11,
        "text": "I enjoy starting new projects or businesses.",
        "type": "E"
    },
    {
        "id": 12,
        "text": "I like keeping detailed records and working with spreadsheets.",
        "type": "C"
    },
    {
        "id": 13,
        "text": "I enjoy physical outdoor activities or working with nature.",
        "type": "R"
    },
    {
        "id": 14,
        "text": "I like analysing information and finding patterns in data.",
        "type": "I"
    },
    {
        "id": 15,
        "text": "I enjoy performing in front of an audience.",
        "type": "A"
    },
    {
        "id": 16,
        "text": "I like working in teams and supporting others.",
        "type": "S"
    },
    {
        "id": 17,
        "text": "I enjoy negotiating, selling, or making business deals.",
        "type": "E"
    },
    {
        "id": 18,
        "text": "I like following step-by-step procedures carefully.",
        "type": "C"
    }
]

# Maps top 2 RIASEC types → recommended stream
STREAM_MAP = {
    ("R", "I"): "Science — PCM (Physics, Chemistry, Maths)",
    ("I", "R"): "Science — PCM (Physics, Chemistry, Maths)",
    ("R", "A"): "Vocational — Engineering / Design",
    ("A", "R"): "Vocational — Engineering / Design",
    ("I", "A"): "Science — PCB (Physics, Chemistry, Biology)",
    ("A", "I"): "Science — PCB (Physics, Chemistry, Biology)",
    ("I", "S"): "Science — PCB (Physics, Chemistry, Biology)",
    ("S", "I"): "Science — PCB (Physics, Chemistry, Biology)",
    ("I", "E"): "Science — PCM (Physics, Chemistry, Maths)",
    ("E", "I"): "Commerce with Mathematics",
    ("A", "S"): "Arts / Humanities",
    ("S", "A"): "Arts / Humanities",
    ("A", "E"): "Arts / Humanities",
    ("E", "A"): "Commerce",
    ("S", "E"): "Arts / Humanities",
    ("E", "S"): "Commerce",
    ("E", "C"): "Commerce",
    ("C", "E"): "Commerce",
    ("S", "C"): "Arts / Humanities",
    ("C", "S"): "Commerce",
    ("R", "C"): "Vocational — Technical",
    ("C", "R"): "Vocational — Technical",
    ("I", "C"): "Science — PCM (Physics, Chemistry, Maths)",
    ("C", "I"): "Science — PCM (Physics, Chemistry, Maths)",
    ("A", "C"): "Arts / Humanities",
    ("C", "A"): "Arts / Humanities",
    ("R", "S"): "Vocational — Agriculture / Environment",
    ("S", "R"): "Vocational — Agriculture / Environment",
    ("R", "E"): "Vocational — Engineering / Design",
    ("E", "R"): "Commerce",
    ("I", "S"): "Science — PCB (Physics, Chemistry, Biology)",
    ("S", "I"): "Science — PCB (Physics, Chemistry, Biology)",
}

# Career suggestions per stream
CAREER_MAP = {
    "Science — PCM (Physics, Chemistry, Maths)": {
        "careers": [
            "Software Engineer", "Data Scientist", "Civil Engineer",
            "Mechanical Engineer", "AI/ML Engineer", "Research Scientist",
            "Mathematician", "Pilot", "Space Scientist (ISRO)", "Actuary"
        ],
        "description": "Opens doors to engineering, technology, research, and applied sciences. Strong foundation for JEE and B.Tech programs."
    },
    "Science — PCB (Physics, Chemistry, Biology)": {
        "careers": [
            "Doctor (MBBS)", "Dentist", "Pharmacist", "Nurse",
            "Biologist", "Microbiologist", "Environmental Scientist",
            "Biotechnologist", "Psychologist", "Veterinary Doctor"
        ],
        "description": "Ideal for medical and life sciences. Prepares you for NEET and careers in healthcare, research, and environment."
    },
    "Commerce": {
        "careers": [
            "Chartered Accountant (CA)", "Business Analyst", "Banker",
            "Economist", "Marketing Manager", "HR Manager",
            "Entrepreneur", "Financial Advisor", "Company Secretary", "Investment Banker"
        ],
        "description": "Best for business, finance, and management. Opens paths to CA, MBA, and corporate careers."
    },
    "Commerce with Mathematics": {
        "careers": [
            "Chartered Accountant (CA)", "Investment Banker", "Data Analyst",
            "Actuary", "Economist", "Financial Engineer",
            "Business Analyst", "Statistician", "Quantitative Analyst"
        ],
        "description": "A powerful combo for finance, data, and analytical business roles."
    },
    "Arts / Humanities": {
        "careers": [
            "Civil Services (IAS/IPS)", "Journalist", "Lawyer",
            "Psychologist", "Teacher", "Social Worker",
            "Writer / Author", "Historian", "Political Scientist",
            "UX Researcher", "Content Creator", "Filmmaker"
        ],
        "description": "Diverse and underrated stream. Opens paths to UPSC, law, media, social impact, and creative industries."
    },
    "Vocational — Engineering / Design": {
        "careers": [
            "Product Designer", "Industrial Designer", "Architect",
            "Game Designer", "UI/UX Designer", "Fashion Designer",
            "Animation Artist", "3D Modeller", "Fabrication Engineer"
        ],
        "description": "Combines technical skills with creativity. Great for NID, NIFT, architecture colleges."
    },
    "Vocational — Technical": {
        "careers": [
            "Electrician", "IT Technician", "Auto Mechanic",
            "CNC Operator", "Plumber", "Web Developer (self-taught)",
            "Hardware Engineer", "CCTV Technician", "Drone Operator"
        ],
        "description": "Hands-on technical trades with strong job market demand. ITI and polytechnic pathways available."
    },
    "Vocational — Agriculture / Environment": {
        "careers": [
            "Agricultural Scientist", "Organic Farmer", "Forest Officer",
            "Wildlife Biologist", "Soil Scientist", "Agronomist",
            "Horticulturalist", "Environmental Consultant", "Fisheries Officer"
        ],
        "description": "For those passionate about nature, food, and sustainability. B.Sc Agriculture is a strong pathway."
    }
}

# Supported languages
SUPPORTED_LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Marathi": "mr",
    "Gujarati": "gu",
    "Japanese": "ja",
    "Korean": "ko"
}

# Greeting messages per language (pre-translated to avoid API call for first message)
GREETINGS = {
    "en": "Hello! I'm Curio, your career guidance assistant. I'll ask you 18 questions to understand your interests and recommend the best stream and careers for you after Class 10 or 12. Ready to begin?",
    "hi": "नमस्ते! मैं Curio हूँ, आपका करियर मार्गदर्शन सहायक। मैं आपसे 18 प्रश्न पूछूँगा ताकि आपकी रुचियों को समझ सकूँ और कक्षा 10 या 12 के बाद आपके लिए सबसे अच्छा स्ट्रीम और करियर की सिफारिश कर सकूँ। क्या आप शुरू करने के लिए तैयार हैं?",
    "mr": "नमस्कार! मी Curio आहे, तुमचा करिअर मार्गदर्शन सहाय्यक। मी तुम्हाला 18 प्रश्न विचारेन जेणेकरून तुमच्या आवडी समजून घेता येतील आणि इयत्ता 10 किंवा 12 नंतर तुमच्यासाठी सर्वोत्तम प्रवाह आणि करिअर शिफारस करता येईल. तयार आहात का?",
    "gu": "નમસ્કાર! હું ક્યુરિયો છું, તમારો કારકિર્દી માર્ગદર્શન સહાયક. હું તમારી રુચિઓને સમજવા માટે 18 પ્રશ્નો પૂછીશ અને 10 થી 12 પછી તમારા માટે શ્રેષ્ઠ સ્ટ્રીમ અને કારકિર્દીની ભલામણ કરીશ. શરૂ કરવા તૈયાર છો?",
    "ja": "こんにちは！Curioです。キャリアガイダンスアシスタントです。あなたの興味を理解するために18の質問をし、10または12クラス後に最適なストリームとキャリアをおすすめします。始めますか？",
    "ko": "안녕하세요! 저는 Curio, 여러분의 진로 지도 조력자입니다. 여러분의 관심사를 파악하기 위해 18개의 질문을 드리고 10학년 또는 12학년 후에 최적의 학과와 직업을 추천해드리겠습니다. 시작할 준비 되셨나요?"
}
