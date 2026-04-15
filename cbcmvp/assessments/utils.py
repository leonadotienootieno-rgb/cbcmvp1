from weasyprint import HTML
from django.template.loader import render_to_string
from django.conf import settings
import os

ANSWER_WEIGHTS = {
    "A": 4,
    "B": 3,
    "C": 2,
    "D": 1,
}

CBC_QUESTION_SET = [
    {"id": "q1", "text": "I enjoy experimenting and doing science projects."},
    {"id": "q2", "text": "I like solving problems using math or logic."},
    {"id": "q3", "text": "I enjoy drawing, painting, or creating art."},
    {"id": "q4", "text": "I like helping others or being involved in community work."},
    {"id": "q5", "text": "I enjoy working with my hands or fixing things."},
    {"id": "q6", "text": "I like leading groups or organizing events."},
    {"id": "q7", "text": "I enjoy reading and writing stories or essays."},
    {"id": "q8", "text": "I like conducting experiments and analyzing results."},
    {"id": "q9", "text": "I enjoy solving puzzles or programming challenges."},
    {"id": "q10", "text": "I enjoy acting, performing, or public speaking."},
    {"id": "q11", "text": "I enjoy researching new topics."},
    {"id": "q12", "text": "I enjoy building or constructing things."},
    {"id": "q13", "text": "I enjoy debating ideas with others."},
    {"id": "q14", "text": "I enjoy caring for people or animals."},
    {"id": "q15", "text": "I enjoy organizing information neatly."},
    {"id": "q16", "text": "I enjoy designing digital or creative projects."},
    {"id": "q17", "text": "I enjoy managing money or planning budgets."},
    {"id": "q18", "text": "I enjoy teamwork and collaboration."},
    {"id": "q19", "text": "I enjoy learning about technology."},
    {"id": "q20", "text": "I enjoy planning and organizing events."},
    {"id": "q21", "text": "I enjoy observing and studying nature."},
    {"id": "q22", "text": "I enjoy creating videos or digital content."},
    {"id": "q23", "text": "I enjoy persuading people with ideas."},
    {"id": "q24", "text": "I enjoy learning new languages."},
    {"id": "q25", "text": "I enjoy working outdoors."},
    {"id": "q26", "text": "I enjoy problem-solving under pressure."},
    {"id": "q27", "text": "I enjoy caring for the environment."},
    {"id": "q28", "text": "I enjoy teaching others new skills."},
    {"id": "q29", "text": "I enjoy analyzing patterns and trends."},
    {"id": "q30", "text": "I enjoy working independently on tasks."},
]

UNI_QUESTION_SET = [
    {"id": "q1", "text": "I enjoy working with numbers and analyzing data."},
    {"id": "q2", "text": "I like designing and building solutions with technology."},
    {"id": "q3", "text": "I enjoy reading literature and writing essays."},
    {"id": "q4", "text": "I care about health, medicine, or wellbeing."},
    {"id": "q5", "text": "I enjoy studying societies and human behavior."},
    {"id": "q6", "text": "I enjoy solving real-world engineering problems."},
    {"id": "q7", "text": "I like forecasting trends and planning financial decisions."},
    {"id": "q8", "text": "I like learning about biology, chemistry, or life sciences."},
    {"id": "q9", "text": "I enjoy writing clearly and communicating ideas."},
    {"id": "q10", "text": "I enjoy experimenting to understand how things work."},
    {"id": "q11", "text": "I enjoy coding, building apps, or working with computers."},
    {"id": "q12", "text": "I enjoy presenting ideas and teaching others."},
    {"id": "q13", "text": "I like leading projects and collaborating with teams."},
    {"id": "q14", "text": "I enjoy creating visual or digital designs."},
    {"id": "q15", "text": "I like researching technical or scientific topics."},
    {"id": "q16", "text": "I enjoy studying business ideas and how organizations work."},
    {"id": "q17", "text": "I care about the environment, sustainability, and natural systems."},
    {"id": "q18", "text": "I enjoy helping others learn and grow."},
    {"id": "q19", "text": "I enjoy solving problems using data and statistics."},
    {"id": "q20", "text": "I enjoy applying math to real-world problems."},
    {"id": "q21", "text": "I am interested in law, justice, or public policy."},
    {"id": "q22", "text": "I enjoy working in laboratories or scientific research."},
    {"id": "q23", "text": "I enjoy building websites or solving computing challenges."},
    {"id": "q24", "text": "I enjoy studying art, media, or creative production."},
    {"id": "q25", "text": "I enjoy learning how communities develop and change."},
    {"id": "q26", "text": "I like planning budgets and managing resources."},
    {"id": "q27", "text": "I enjoy studying ecosystems, agriculture, or natural resources."},
    {"id": "q28", "text": "I enjoy caring for patients or supporting wellbeing."},
    {"id": "q29", "text": "I enjoy exploring psychology and how people think."},
    {"id": "q30", "text": "I enjoy planning buildings, spaces, or interior design."},
]

QUESTION_SETS = {
    "CBC": CBC_QUESTION_SET,
    "UNI": UNI_QUESTION_SET,
}

PATHWAY_QUESTIONS = {
    "CBC": {
        "q1": ["STEM"],
        "q2": ["STEM"],
        "q3": ["Creative Arts"],
        "q4": ["Social & Community"],
        "q5": ["Technical & Trades"],
        "q6": ["Business & Leadership"],
        "q7": ["Humanities & Communication"],
        "q8": ["STEM"],
        "q9": ["ICT & Digital"],
        "q10": ["Creative Arts"],
        "q11": ["STEM"],
        "q12": ["Technical & Trades"],
        "q13": ["Humanities & Communication"],
        "q14": ["Health & Support"],
        "q15": ["Business & Administration"],
        "q16": ["ICT & Digital"],
        "q17": ["Business & Administration"],
        "q18": ["Social & Community"],
        "q19": ["ICT & Digital"],
        "q20": ["Business & Administration"],
        "q21": ["Agriculture & Environment"],
        "q22": ["ICT & Digital", "Creative Arts"],
        "q23": ["Business & Administration"],
        "q24": ["Humanities & Communication"],
        "q25": ["Agriculture & Environment"],
        "q26": ["STEM", "Technical & Trades"],
        "q27": ["Agriculture & Environment"],
        "q28": ["Health & Support", "Social & Community"],
        "q29": ["STEM", "Business & Administration"],
        "q30": ["Independent & Research"],
    },
    "UNI": {
        "q1": ["Business & Economics"],
        "q2": ["Engineering & Technology"],
        "q3": ["Humanities & Social Sciences"],
        "q4": ["Health Sciences"],
        "q5": ["Humanities & Social Sciences"],
        "q6": ["Engineering & Technology"],
        "q7": ["Business & Economics"],
        "q8": ["Health Sciences"],
        "q9": ["Humanities & Social Sciences"],
        "q10": ["Engineering & Technology"],
        "q11": ["Computer Science & ICT"],
        "q12": ["Education & Teaching"],
        "q13": ["Business & Economics"],
        "q14": ["Creative & Design"],
        "q15": ["Computer Science & ICT"],
        "q16": ["Business & Economics"],
        "q17": ["Environmental & Natural Sciences"],
        "q18": ["Education & Teaching"],
        "q19": ["Business & Economics"],
        "q20": ["Engineering & Technology"],
        "q21": ["Law & Public Policy"],
        "q22": ["Health Sciences"],
        "q23": ["Computer Science & ICT"],
        "q24": ["Creative & Design"],
        "q25": ["Humanities & Social Sciences"],
        "q26": ["Business & Economics"],
        "q27": ["Environmental & Natural Sciences"],
        "q28": ["Health Sciences"],
        "q29": ["Humanities & Social Sciences"],
        "q30": ["Architecture & Built Environment"],
    },
}

PATHWAY_DESCRIPTIONS = {
    "STEM": "Strong interest in science, technology, engineering, and mathematics.",
    "Creative Arts": "A talent for visual, performing, or literary arts.",
    "Social & Community": "A drive to support people and work in community-focused roles.",
    "Technical & Trades": "Enjoys hands-on problem solving and practical skills.",
    "Business & Leadership": "Drawn to organizing, leading, and influencing teams.",
    "Humanities & Communication": "Prefers language, writing, and understanding people.",
    "Health & Support": "Interested in care, wellbeing, and helping others grow.",
    "Business & Administration": "Good at planning, organizing, and financial decisions.",
    "ICT & Digital": "Enjoys technology, digital creation, and systems thinking.",
    "Agriculture & Environment": "Likes nature, outdoor work, and sustainable systems.",
    "Independent & Research": "Prefers working alone on deep thinking and analysis.",
    "Business & Economics": "Well suited for commerce, finance, and organizational studies.",
    "Engineering & Technology": "A strong fit for engineering, applied sciences, and technical design.",
    "Health Sciences": "Suited for medicine, nursing, nutrition, and allied health courses.",
    "Humanities & Social Sciences": "Good fit for arts, social studies, education, and communication.",
    "Computer Science & ICT": "A strong preference for computing, data, and digital systems.",
    "Creative & Design": "A great match for creative arts, design, media, and architecture.",
    "Environmental & Natural Sciences": "Suited to environmental studies, biology, and natural resource courses.",
    "Law & Public Policy": "Fit for law, governance, policy, and legal studies.",
    "Education & Teaching": "A strong match for teaching, training, and educational development.",
    "Architecture & Built Environment": "Suited for architecture, construction, and spatial design fields.",
}


def get_question_set(assessment_type):
    return QUESTION_SETS.get(assessment_type, QUESTION_SETS["CBC"])


def generate_pdf(student):
    html_string = render_to_string(
        "pdf_template.html",
        {"student": student}
    )

    pdf_dir = os.path.join(settings.MEDIA_ROOT, "pdfs")
    os.makedirs(pdf_dir, exist_ok=True)

    safe_name = student.name.replace(" ", "_")
    filename = f"{safe_name}_report.pdf"
    pdf_file_path = os.path.join(pdf_dir, filename)

    HTML(string=html_string).write_pdf(pdf_file_path)

    return os.path.join("pdfs", filename)


def calculate_scores(answers, assessment_type):
    mapping = PATHWAY_QUESTIONS.get(assessment_type, PATHWAY_QUESTIONS["CBC"])
    letter_counts = {"A": 0, "B": 0, "C": 0, "D": 0}
    pathway_scores = {pathway: 0 for pathway in PATHWAY_DESCRIPTIONS}

    for question, answer in answers.items():
        normalized = answer.upper().strip()
        weight = ANSWER_WEIGHTS.get(normalized, 0)

        if normalized in letter_counts:
            letter_counts[normalized] += 1

        for pathway in mapping.get(question, []):
            pathway_scores[pathway] += weight

    return {
        "letters": letter_counts,
        "pathways": pathway_scores,
    }


def determine_pathways(pathway_scores):
    ranked = sorted(
        pathway_scores.items(),
        key=lambda item: (-item[1], item[0])
    )
    primary = ranked[0][0]
    secondary = None
    if len(ranked) > 1 and ranked[1][1] > 0:
        secondary = ranked[1][0]
    return primary, secondary


def describe_pathway(pathway_name):
    return PATHWAY_DESCRIPTIONS.get(pathway_name, "A pathway based on your fit and interests.")
