"""Write the curated study dataset. All discussion and article text is paraphrased."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
rows = []

def add(genre, text, reference, tone, intent, status, notes=""):
    rows.append(dict(id=f"E{len(rows)+1:02}", genre=genre, text=text,
                     reference=reference, tone=tone, intent=intent,
                     text_status=status, notes=notes))

discussion = [
    ("Where are the couches?", "A student wants to know where to find a comfortable chair on campus after studying in Butler.", "neutral", "request"),
    ("Finals until the evening of the 23rd", "An exam scheduled just before the holiday makes getting home difficult. The student wishes the schedule were kinder.", "lighthearted", "complaint"),
    ("Strange encounter on campus?", "A student describes an unusual conversation about a puppy and asks whether others have had a similar encounter.", "neutral", "sharing"),
    ("Production crew on campus", "A student was redirected by a film crew on the way to class and wonders what production was filming.", "lighthearted", "request"),
    ("Dodge weight room private lessons", "A student complains that a small private class reserves the shared gym and makes it difficult to plan a workout.", "lighthearted", "complaint"),
    ("Campus club dilemma", "A student jokingly asks which of two very specific campus clubs to join when there is time for only one.", "lighthearted", "request"),
    ("Academic advisor robot", "A student built a virtual academic advisor after frustrating advising experiences and asks peers to test it.", "lighthearted", "request"),
    ("Graduation dinner", "A student asks for the time of a graduation dinner because the invitation and signup omit it.", "neutral", "request"),
    ("Physics prerequisites", "A student asks how to register for a physics course when the registration system does not recognize an alternative prerequisite.", "neutral", "request"),
    ("Anyone happy at Columbia?", "An incoming student has seen many negative accounts of campus life and asks for positive experiences and advice about making friends.", "mixed", "request"),
]
for reference, text, tone, intent in discussion:
    add("discussion", text, reference, tone, intent, "paraphrase",
        "Sensitive context generalized." if reference == "Anyone happy at Columbia?" else "")

satire = [
    ("Free Peptide Injections", "A mock university announcement presents a peptide program as a grand health initiative. An exaggerated official defends it with bizarre claims.", "absurd", "mock announcement"),
    ("Designer Bag Security", "A fictional trustee justifies closed campus gates by claiming that designer handbags require special protection.", "deadpan", "institutional parody"),
    ("A Letter Home", "A student writes a dramatic confession to their parents about staying up late to finish a discussion post and drinking sugary soda.", "exaggerated", "parody letter"),
    ("Public-Public Safety", "Administrators announce another layer of protection for campus guards, followed by still more layers of protection.", "absurd", "institutional parody"),
    ("Parents Weekend", "A mock survival guide treats a visit from divorced parents as an elaborate scheduling emergency.", "exaggerated", "parody guide"),
    ("Limerick to the John Jay Shitter", "A comic verse uses rhyme and bathroom imagery to describe an undignified incident.", "absurd", "comic verse"),
    ("I live in ignominy", "A poem dramatizes the embarrassment of greeting an old friend who walks past without responding.", "exaggerated", "comic verse"),
    ("Broadway Arsonist Housing", "A fictional character celebrates destroying a residence hall, then discovers that finding housing in New York is difficult.", "ironic", "fictional satire"),
    ("Butler Library Facade Update", "A mock renovation announcement replaces a classical philosopher on the library facade with a contemporary rapper.", "deadpan", "mock announcement"),
    ("Unused Fed Headlines", "A collection of invented headlines combines campus complaints with impossible events, including a giant mechanical statue.", "absurd", "satirical headlines"),
]
for reference, text, tone, intent in satire:
    add("satire", text, "Columbia Federalist: " + reference, tone, intent, "paraphrase",
        "Summary of a satirical piece; paraphrasing may remove stylistic cues.")

# Public caption text from the local teaching snapshot. The image is not included.
captions = [
    ("HL-01", "called on to explain so im standing up pretending i know", "lighthearted"),
    ("HL-02", "played the shorts energy yesterday now acting betrayed by snow", "lighthearted"),
    ("HL-03", "This is what happens when you forget your ID once", "deadpan"),
    ("HL-04", "thinking it's a charge on my student account until the minus says refund", "lighthearted"),
    ("HL-05", "why am i trying to look hot for a doorbell", "lighthearted"),
    ("HL-06", "cramming at 3am for the exam you forgot was today", "lighthearted"),
    ("HL-07", "when campus wifi freezes right as they call on you during the video call", "lighthearted"),
    ("HL-08", "i love learning but i love an a more", "ironic"),
    ("HL-09", "took a five-minute study break and immediately passed out on the couch", "lighthearted"),
    ("HL-10", "when the final says optional and means it only raises your grade", "lighthearted"),
]
for reference, text, tone in captions:
    add("caption", text, "Teaching snapshot caption " + reference, tone,
        "captioning", "verbatim", "Associated image unavailable in this text-only study.")

with (ROOT / "dataset.csv").open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
print(f"Wrote {len(rows)} examples to dataset.csv")
