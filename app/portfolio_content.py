"""Owner-supplied portfolio facts for the public homepage; no course records."""
from app.result_content import RESULTS

TUTOR = {
    'name': 'Boburbek Noraliyev',
    'first_name': 'Boburbek',
    'sat': 1530,
    'sat_rw': 740,
    'sat_math': 790,
    'ielts': '8.5',
    'university': 'University of Szeged',
    'scholarship': 'Stipendium Hungaricum',
    'city': 'Szeged, Hungary',
    'teaching_since': 2024,
    # Owner-supplied for the resume and its PDF.
    'email': 'noraliyevboburbek0717@gmail.com',
    'languages': (('English', 'IELTS 8.5'), ('Russian', 'comfortable')),
    'record_date': 'November 2026',  # update with the facts
    'portfolio_url': 'https://boburbek0717.github.io/Student_Attendance_App/',
    # Shown only when filled in, e.g. {'label': 'Message me on Telegram', 'href': 'https://t.me/<handle>'}.
    'contact': None,
    # Links to free practice and the course portal; hidden while those parts are not in use.
    'app_links': False,
}

# One line of context per result: verbatim from the student's own quote, or an owner-supplied fact
# the figures do not show. Full quotes stay behind the "In their own words" disclosure.
RESULT_NOTES = {
    1: '“I never imagined I could feel so comfortable with math.”',
    2: '“I achieved my score after just four months of individual lessons.”',
    3: '“I kept working hard, tried again, and earned a score high enough to qualify for a scholarship at a state university.”',
    5: 'Just 10 points from a perfect Math score.',
    8: 'Improved from 1280 to 1360.',
}


def portfolio_figures():
    """Figures derived from the published results, so the page cannot drift from them."""
    totals = [row['ebrw'] + row['math'] for row in RESULTS]
    best = max(RESULTS, key=lambda row: row['ebrw'] + row['math'])
    top_math = max(row['math'] for row in RESULTS)
    ranked = sorted(RESULTS, key=lambda row: (-(row['ebrw'] + row['math']), row['name']))
    return {
        'count': len(RESULTS),
        'average': f"{sum(totals) / len(totals):.1f}",
        'best': best,
        'best_total': best['ebrw'] + best['math'],
        'top_math': top_math,
        'top_math_count': sum(row['math'] == top_math for row in RESULTS),
        'ranked': [dict(row, total=row['ebrw'] + row['math'], note=RESULT_NOTES.get(row['id'], ''))
                   for row in ranked],
    }
