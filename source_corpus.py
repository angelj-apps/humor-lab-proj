"""Short excerpts from the material supplied in the conversation.

Captions are read from the public teaching snapshot excerpts in dataset.csv.
No usernames are retained. Excerpts are not full articles or threads.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent

REDDIT = [
    ("Where are the couches?", "We all know butler is all tables and chairs, but where can I sit on a couch or comfortable soft chair??"),
    ("Finals until the evening of the 23rd", "I am so burnt out and realized that my christmas eve flight will likely be delayed...and no one is on campus."),
    ("Strange encounter on campus?", "The other day, I saw someone playing with a puppy on campus. I went up to her; we talked for a while, and I asked what year she was in."),
    ("Production crew on campus", "Today, as I was walking to class along the main thoroughfare in front of Avery, I was abruptly accosted by two members of a production crew who shouted and angrily screamed at me to “walk around!”"),
    ("Dodge weight room private lessons", "They close the whole room off for like ten people to putz around while everyone else has to twiddle their thumbs outside with nowhere else to go."),
    ("Campus club dilemma", "I only have time to join one life changing organization. Which is a better choice? 🤔"),
    ("Academic advisor robot", "My academic advisor was so unhelpful that I built a robot to do their job. I'd love some people to audit it for me."),
    ("Graduation dinner", "Neither the flyers nor the signup lists an actual time for the event. It says there’s a zoom link but none has been sent."),
    ("Physics prerequisites", "On Vergil, it won't let me register for 1402 right now and says that 1401 is a prerequisite. I think 1601 should meet that too."),
    ("Anyone not depressed as hell?", "Anyone happy at Columbia? Tips on how to be happy there?"),
]

FEDERALIST = [
    ("Columbia to Offer Free Peptide Injections", "Columbia University announced this week that, along with its yearly flu shot program, the University would also be offering free peptide injections in partnership with the U.S. Department of Health and Human Services."),
    ("Columbia Cites Designer Bag Security as Part of Continued Gate Closure", "When pressed about what is taking the administration so long, a trustee cited “the general safety of Columbia’s students and faculty.”"),
    ("A Letter Home", "I did a bad thing. I stayed up past midnight last Saturday. I was in a total flow state in Butler, and I couldn’t stop working on my discussion post!"),
    ("Columbia to Fund Public-Public Safety", "JUST IN—Following extensive deliberation and consideration, administrators at Columbia have unveiled a brand-new plan to be even more publicly safe: Public Safety for Public Safety (or, Public-Safety-Squared)."),
    ("How to Survive Parents’ Weekend With Divorced Parents", "Both of your parents said they wanted to visit you for Family Days, and you failed to talk them out of it!"),
    ("Limerick to the John Jay Shitter", "There once was a little old shitter,\n\nWho had a really loose sphincter,\n\nMiraLAX™ from the store,\n\nThey shat on the floor"),
    ("I live in ignominy", "Who is that I see coming towards me?\n\nMy eyes squint; my head inclining—\n\nIs there a chance—no wait—could it be?"),
    ("Broadway Arsonist Struggles to Find Housing", "“I never thought I’d get this far,” admitted the fabled “Broadway arsonist” this morning after finally succeeding in burning down Broadway Hall."),
    ("Butler Library’s Long Overdue Façade Update", "It is clear that President Mnookin is on the same wavelength, as she announced that refurbishment will begin next week to remove Aristotle (who?) from the façade and replace him with one of the most consequential intellectuals of the modern era: Cardi B."),
    ("Open Writing Call: Unused Fed Headlines Up for Grabs", "$20 Million Vanishes From Columbia Endowment – In Other News, 40-Foot-Tall Mechanical Statue Of Chef Mike Riding A Fire-Breathing Elephant Erected On College Walk"),
]

def load_corpus():
    rows = []
    for source, entries in [("Reddit", REDDIT), ("Federalist", FEDERALIST)]:
        for title, text in entries:
            rows.append({"id": f"S{len(rows)+1:02}", "source": source,
                         "reference": title, "text": text, "unit": "excerpt"})
    with (ROOT / "dataset.csv").open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            if row["genre"] == "caption":
                rows.append({"id": f"S{len(rows)+1:02}", "source": "Humor Lab",
                             "reference": row["reference"], "text": row["text"],
                             "unit": "caption"})
    return rows
