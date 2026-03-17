import random

BOARD_SYLLABUS = {
    'CBSE': {
        '1':  {'Mathematics': ['Numbers 1-100','Addition','Subtraction','Shapes'], 'English': ['Alphabet','Phonics','Simple Words'], 'EVS': ['My Family','Plants Around Us','Animals']},
        '2':  {'Mathematics': ['Numbers 1-1000','Multiplication Intro','Measurement'], 'English': ['Reading Sentences','Grammar Basics'], 'EVS': ['Food We Eat','Water','Our Helpers']},
        '3':  {'Mathematics': ['4-Digit Numbers','Multiplication','Division Intro','Fractions'], 'English': ['Comprehension','Nouns & Verbs'], 'EVS': ['Plants & Animals','Earth & Sky']},
        '4':  {'Mathematics': ['Large Numbers','Fractions','Geometry Basics'], 'English': ['Tenses','Adjectives'], 'Science': ['Food & Digestion','Teeth & Microbes'], 'Social Studies': ['Maps','Our State']},
        '5':  {'Mathematics': ['LCM & HCF','Decimals','Area & Perimeter'], 'English': ['Comprehension','Letter Writing'], 'Science': ['Rocks & Minerals','Force & Motion'], 'Social Studies': ['India – Physical Features','Our Constitution']},
        '6':  {'Mathematics': ['Integers','Algebra Intro','Ratio & Proportion','Basic Geometry'], 'Science': ['Food – Where Does It Come From','Fibre to Fabric','Sorting Materials'], 'Social Studies': ['History of Ancient India','Globe & Maps']},
        '7':  {'Mathematics': ['Integers','Fractions & Decimals','Simple Equations','Lines & Angles'], 'Science': ['Nutrition in Plants','Heat','Acids Bases Salts','Weather & Climate'], 'Social Studies': ['Medieval India','Inside Our Earth']},
        '8':  {'Mathematics': ['Rational Numbers','Linear Equations','Squares & Cubes','Mensuration'], 'Science': ['Crop Production','Microorganisms','Force & Pressure','Stars & Solar System'], 'Social Studies': ['Modern India','Resources & Development']},
        '9':  {'Mathematics': ['Number Systems','Polynomials','Coordinate Geometry','Triangles','Statistics'], 'Science': ['Matter in Our Surroundings','Atoms & Molecules','Motion','Gravitation','Tissues'], 'Social Studies': ['French Revolution','India – Size & Location','Poverty']},
        '10': {'Mathematics': ['Real Numbers','Polynomials','Quadratic Equations','Arithmetic Progressions','Trigonometry','Circles','Statistics','Probability'], 'Science': ['Chemical Reactions','Acids Bases Salts','Metals & Non-Metals','Carbon Compounds','Life Processes','Electricity','Light'], 'Social Studies': ['Nationalism in India','Resources & Development','Democracy & Diversity']},
        '11': {'Mathematics': ['Sets','Relations & Functions','Trigonometry','Complex Numbers','Permutations & Combinations','Binomial Theorem','Limits'], 'Physics': ['Units & Measurement','Kinematics','Laws of Motion','Work Energy Power','Gravitation','Thermodynamics'], 'Chemistry': ['Some Basic Concepts','Atomic Structure','Chemical Bonding','States of Matter','Thermodynamics','Equilibrium'], 'Biology': ['Cell – Unit of Life','Biomolecules','Plant Kingdom','Animal Kingdom','Morphology of Plants']},
        '12': {'Mathematics': ['Relations & Functions','Inverse Trigonometry','Matrices','Determinants','Continuity & Differentiability','Integrals','Differential Equations','Vectors','3D Geometry','Probability'], 'Physics': ['Electric Charges','Current Electricity','Magnetism','Electromagnetic Induction','Optics','Dual Nature','Atoms','Nuclei','Semiconductors'], 'Chemistry': ['Solid State','Solutions','Electrochemistry','Chemical Kinetics','Surface Chemistry','Organic Chemistry','Biomolecules','Polymers'], 'Biology': ['Reproduction','Genetics & Evolution','Human Health','Biotechnology','Ecology']},
    },
    'ICSE': {
        '1':  {'Mathematics': ['Counting','Addition','Subtraction'], 'English': ['Phonics','Reading'], 'EVS': ['Myself','My School']},
        '2':  {'Mathematics': ['Numbers to 999','Multiplication Intro'], 'English': ['Sentences','Punctuation'], 'EVS': ['Plants','Animals','Water']},
        '3':  {'Mathematics': ['4-Digit Numbers','Division','Fractions'], 'English': ['Comprehension','Grammar'], 'Science': ['Plants','Animals','Matter']},
        '4':  {'Mathematics': ['Large Numbers','Decimals','Geometry'], 'English': ['Tenses','Composition'], 'Science': ['Human Body','Environment'], 'History & Civics': ['Our Country','Local Government']},
        '5':  {'Mathematics': ['LCM HCF','Fractions','Area'], 'English': ['Essay Writing','Grammar'], 'Science': ['Food','Rocks','Simple Machines'], 'History & Civics': ['Ancient Civilisations','Indian History']},
        '6':  {'Mathematics': ['Integers','Algebra','Ratio','Geometry'], 'Physics': ['Matter','Force','Energy'], 'Chemistry': ['Elements Compounds Mixtures','Water'], 'Biology': ['Cell','Photosynthesis'], 'History & Civics': ['Ancient India','Medieval India']},
        '7':  {'Mathematics': ['Rational Numbers','Equations','Mensuration'], 'Physics': ['Motion','Sound','Light'], 'Chemistry': ['Acids Bases Salts','Air'], 'Biology': ['Nutrition','Respiration'], 'History & Civics': ['Mughal Empire','British Rule']},
        '8':  {'Mathematics': ['Squares Cubes','Linear Equations','Geometry','Statistics'], 'Physics': ['Force & Pressure','Electricity','Magnetism'], 'Chemistry': ['Atomic Structure','Periodic Table','Metals'], 'Biology': ['Transport in Plants','Nervous System'], 'History & Civics': ['Indian Independence','Constitution']},
        '9':  {'Mathematics': ['Rational & Irrational Numbers','Compound Interest','Expansions','Triangles','Statistics','Probability'], 'Physics': ['Measurements','Motion','Laws of Motion','Fluids','Heat'], 'Chemistry': ['Mole Concept','Atomic Structure','Chemical Bonding','Acids Bases Salts'], 'Biology': ['Cell Cycle','Tissues','Nutrition','Respiration'], 'History & Civics': ['The Harappan Civilisation','Vedic Age','Rise of Nationalism']},
        '10': {'Mathematics': ['Commercial Mathematics','Algebra','Geometry','Mensuration','Trigonometry','Statistics','Probability'], 'Physics': ['Force & Work','Light','Sound','Electricity','Radioactivity'], 'Chemistry': ['Periodic Table','Chemical Bonding','Electrolysis','Metallurgy','Organic Chemistry'], 'Biology': ['Cell Division','Genetics','Absorption','Excretion','Nervous System'], 'History & Civics': ['Rise of Nationalism','World War I & II','United Nations']},
        '11': {'Mathematics': ['Sets','Functions','Trigonometry','Complex Numbers','Permutations','Binomial Theorem','Calculus Intro'], 'Physics': ['Units','Kinematics','Dynamics','Work Energy','Gravitation','Thermodynamics'], 'Chemistry': ['Atomic Structure','Bonding','States of Matter','Thermodynamics','Equilibrium'], 'Biology': ['Cell Biology','Biomolecules','Plant Physiology','Human Physiology']},
        '12': {'Mathematics': ['Calculus','Vectors','3D Geometry','Probability','Statistics'], 'Physics': ['Electrostatics','Current Electricity','Optics','Modern Physics','Semiconductors'], 'Chemistry': ['Electrochemistry','Chemical Kinetics','Organic Chemistry','Polymers','Biomolecules'], 'Biology': ['Reproduction','Genetics','Evolution','Biotechnology','Ecology']},
    },
    'State Board': {
        '1':  {'Mathematics': ['Numbers','Addition','Subtraction'], 'Language': ['Alphabet','Reading'], 'EVS': ['Family','Nature']},
        '2':  {'Mathematics': ['Numbers to 100','Multiplication'], 'Language': ['Sentences','Stories'], 'EVS': ['Plants','Animals']},
        '3':  {'Mathematics': ['Division','Fractions','Shapes'], 'Language': ['Grammar','Comprehension'], 'Science': ['Living Things','Water','Air']},
        '4':  {'Mathematics': ['Large Numbers','Decimals','Measurement'], 'Language': ['Tenses','Composition'], 'Science': ['Human Body','Plants'], 'Social Studies': ['Our State','Maps']},
        '5':  {'Mathematics': ['LCM HCF','Area','Fractions'], 'Language': ['Essay','Letter Writing'], 'Science': ['Food','Soil','Simple Machines'], 'Social Studies': ['India','History Intro']},
        '6':  {'Mathematics': ['Integers','Algebra','Ratio','Geometry'], 'Science': ['Food','Fibre','Sorting Materials','Motion & Measurement'], 'Social Studies': ['Ancient India','Globe']},
        '7':  {'Mathematics': ['Fractions','Equations','Lines & Angles','Mensuration'], 'Science': ['Nutrition','Heat','Acids Bases','Weather'], 'Social Studies': ['Medieval India','Our Environment']},
        '8':  {'Mathematics': ['Rational Numbers','Squares','Linear Equations','Mensuration'], 'Science': ['Crop Production','Microorganisms','Force','Stars'], 'Social Studies': ['Modern India','Resources']},
        '9':  {'Mathematics': ['Real Numbers','Polynomials','Linear Equations','Triangles','Statistics'], 'Science': ['Matter','Atoms','Motion','Gravitation','Tissues'], 'Social Studies': ['India – Geography','Democratic Politics','Economics Intro']},
        '10': {'Mathematics': ['Real Numbers','Quadratic Equations','Arithmetic Progressions','Trigonometry','Circles','Statistics','Probability'], 'Science': ['Chemical Reactions','Acids Bases Salts','Metals','Carbon Compounds','Life Processes','Electricity','Light'], 'Social Studies': ['Nationalism','Resources','Democracy','Economic Development']},
        '11': {'Mathematics': ['Sets','Functions','Trigonometry','Complex Numbers','Permutations','Binomial Theorem','Limits'], 'Physics': ['Units','Kinematics','Laws of Motion','Work Energy','Gravitation','Thermodynamics'], 'Chemistry': ['Basic Concepts','Atomic Structure','Bonding','States of Matter','Thermodynamics'], 'Biology': ['Cell','Biomolecules','Plant Kingdom','Animal Kingdom']},
        '12': {'Mathematics': ['Calculus','Vectors','3D Geometry','Probability'], 'Physics': ['Electrostatics','Current Electricity','Optics','Modern Physics','Semiconductors'], 'Chemistry': ['Electrochemistry','Kinetics','Organic Chemistry','Polymers','Biomolecules'], 'Biology': ['Reproduction','Genetics','Evolution','Biotechnology','Ecology']},
    }
}

IMPORTANT_TOPICS = {
    'CBSE': {
        '9':  ['Polynomials','Triangles','Motion','Gravitation','Atoms & Molecules','French Revolution'],
        '10': ['Quadratic Equations','Trigonometry','Chemical Reactions','Electricity','Nationalism in India','Probability'],
        '11': ['Complex Numbers','Limits','Kinematics','Thermodynamics','Atomic Structure','Chemical Bonding'],
        '12': ['Integrals','Differential Equations','Probability','Current Electricity','Optics','Electrochemistry','Genetics & Evolution'],
    },
    'ICSE': {
        '9':  ['Compound Interest','Triangles','Laws of Motion','Mole Concept','Chemical Bonding','Rise of Nationalism'],
        '10': ['Trigonometry','Probability','Light','Organic Chemistry','Genetics','Rise of Nationalism'],
        '11': ['Complex Numbers','Calculus Intro','Kinematics','Thermodynamics','Atomic Structure'],
        '12': ['Calculus','Probability','Optics','Modern Physics','Electrochemistry','Genetics'],
    },
    'State Board': {
        '9':  ['Polynomials','Triangles','Motion','Atoms','Gravitation','India – Geography'],
        '10': ['Quadratic Equations','Trigonometry','Chemical Reactions','Electricity','Life Processes','Probability'],
        '11': ['Limits','Kinematics','Thermodynamics','Atomic Structure','Bonding'],
        '12': ['Calculus','Probability','Optics','Electrochemistry','Genetics','Evolution'],
    }
}

# Legacy level-based syllabus (for undergraduate/graduate)
LEVEL_SYLLABUS = {
    'undergraduate': {
        'Computer Science': ['Data Structures and Algorithms','Object-Oriented Programming','Database Management Systems','Operating Systems','Computer Networks','Software Engineering','Web Development','Artificial Intelligence Basics'],
        'Mathematics': ['Linear Algebra','Differential Equations','Real Analysis','Abstract Algebra','Discrete Mathematics','Numerical Methods','Probability Theory','Mathematical Statistics'],
        'Engineering': ['Engineering Mechanics','Thermodynamics','Fluid Mechanics','Circuit Theory','Control Systems','Digital Electronics','Signals and Systems'],
    },
    'graduate': {
        'Research Methods': ['Research Methodology','Statistical Analysis','Literature Review Techniques','Thesis Writing','Data Collection Methods','Qualitative Research','Quantitative Research'],
        'Advanced Topics': ['Machine Learning','Deep Learning','Natural Language Processing','Computer Vision','Advanced Algorithms','Distributed Systems','Cloud Computing','Blockchain Technology'],
        'Specialized Studies': ['Advanced Mathematics','Quantum Computing','Bioinformatics','Computational Biology','Advanced Physics','Nanotechnology'],
    }
}

SCHOOL_LEVELS = {'elementary', 'middle_school', 'high_school'}

def get_syllabus_for_board_class(board, class_grade):
    return BOARD_SYLLABUS.get(board, {}).get(str(class_grade), {})

def get_important_topics(board, class_grade):
    return IMPORTANT_TOPICS.get(board, {}).get(str(class_grade), [])

def get_syllabus_for_level(academic_level):
    return LEVEL_SYLLABUS.get(academic_level, {})

def get_all_topics_for_level(academic_level):
    syllabus = get_syllabus_for_level(academic_level)
    topics = []
    for subject_topics in syllabus.values():
        topics.extend(subject_topics)
    return topics

def get_random_suggestions(academic_level, count=5):
    all_topics = get_all_topics_for_level(academic_level)
    if len(all_topics) <= count:
        return all_topics
    return random.sample(all_topics, count)
