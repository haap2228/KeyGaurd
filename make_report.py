"""Creates the submission PDF. Change the 2 lines below, then run: python make_report.py"""
YOUR_NAME = "YourName"
GITHUB_LINK = "https://github.com/YourUsername/KeyGuard"   # paste your real repository link

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image,
                                Table, TableStyle, PageBreak, ListFlowable, ListItem)

OUTPUT = "CS_KeyGuard_" + YOUR_NAME.replace(" ", "") + ".pdf"
styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=styles["Heading1"], textColor=colors.HexColor("#1b2a49"), fontSize=16, spaceBefore=10)
BODY = ParagraphStyle("B", parent=styles["Normal"], fontSize=10.5, leading=15, spaceAfter=6)
CAP = ParagraphStyle("C", parent=BODY, fontSize=9, textColor=colors.grey, alignment=1)
TITLE = ParagraphStyle("T", parent=styles["Title"], textColor=colors.HexColor("#1b2a49"), fontSize=26)

story = []

def para(t): story.append(Paragraph(t, BODY))
def head(t): story.append(Paragraph(t, H1))
def bullets(items):
    story.append(ListFlowable([ListItem(Paragraph(i, BODY)) for i in items], bulletType="bullet", leftIndent=16))
def shot(file, caption):
    path = os.path.join("screenshots", file)
    if os.path.exists(path):
        img = Image(path, width=15*cm, height=15*cm*0.6)
        img._restrictSize(15*cm, 9*cm)
        story.append(img)
    story.append(Paragraph(caption, CAP))
    story.append(Spacer(1, 8))

# ---------- Cover ----------
story.append(Spacer(1, 4*cm))
story.append(Paragraph("KeyGuard", TITLE))
story.append(Paragraph("A Keylogger Detection and Awareness Tool", ParagraphStyle("s", parent=BODY, fontSize=14, alignment=1)))
story.append(Spacer(1, 1*cm))
story.append(Paragraph("Cyber Security Capstone Project", ParagraphStyle("s2", parent=BODY, fontSize=12, alignment=1)))
story.append(Paragraph("Topic: System Safety", ParagraphStyle("s3", parent=BODY, fontSize=12, alignment=1)))
story.append(Spacer(1, 1*cm))
story.append(Paragraph("Submitted by: <b>" + YOUR_NAME + "</b>", ParagraphStyle("s4", parent=BODY, fontSize=12, alignment=1)))
story.append(PageBreak())

# ---------- 1 ----------
head("1. Selected Problem Statement and Reason for Selection")
para("<b>Problem statement selected:</b> Area - System Safety. \"Users are unaware of hidden malicious activities like keylogging.\"")
para("<b>What it focuses on:</b> A keylogger is a hidden program that secretly records every key a person presses. "
     "This project focuses on helping ordinary users find such hidden programs on their own computer and learn how to stay safe.")
para("<b>Why this issue is important:</b> Keyloggers steal passwords, bank details, card numbers and private messages "
     "without the victim ever noticing. Most people only find out after money or an account is lost. "
     "I chose this topic because it is a real, common threat and a simple detection tool can already help beginners.")

# ---------- 2 ----------
head("2. Problem Statement Explained")
bullets([
    "<b>What is the problem?</b> Hidden programs record keystrokes and send them to attackers. The user sees nothing unusual on screen.",
    "<b>Where does it exist?</b> On personal laptops and PCs, shared computers in cyber cafes, colleges and offices, and public computers.",
    "<b>Who is affected?</b> Students, online banking users, working professionals, and anyone who types passwords on a computer.",
    "<b>Why is it serious?</b> It silently captures everything typed, so even strong passwords are useless once they are recorded.",
    "<b>What if it is not solved?</b> Accounts get hacked, money is stolen, identities are misused and private data is leaked.",
])

# ---------- 3 ----------
head("3. Proposed Solution")
para("<b>What the project is:</b> KeyGuard is a simple web application built with Python and Flask. It scans the programs running on the user's computer and flags the ones that look like keyloggers. It also has a safety-tips page.")
para("<b>How the system works:</b>")
bullets([
    "The user opens the web app and clicks <b>Start Scan</b>.",
    "The backend uses the <i>psutil</i> library to list every running program.",
    "Each program is checked against 3 simple rules: (1) name matches a known keylogger word, (2) it uses a key-capturing library such as pynput, (3) it runs from an unusual folder such as Temp or Downloads.",
    "Each rule adds to a risk score, which becomes SAFE, LOW, MEDIUM or HIGH.",
    "The result and the reasons are shown on the screen and every scan is saved in a SQLite database.",
])
para("<b>How it helps:</b> The user can quickly see if something suspicious is running and understands <i>why</i> it was flagged, which also teaches them about keyloggers.")
para("<b>Who will use it:</b> Students, home users, and anyone who wants a quick safety check of their computer.")
para("<b>Note:</b> KeyGuard only detects. It does not record any keystrokes itself.")

# ---------- 4 ----------
head("4. Project Features")
feats = [
    ("One-click System Scan", "Checks all running programs on the computer in a few seconds."),
    ("Risk Level Detection", "Gives each flagged program a HIGH, MEDIUM or LOW label using a simple scoring system."),
    ("Reason for Every Alert", "Shows exactly why a program was flagged so the user can understand and decide."),
    ("Scan History Dashboard", "Saves the date, number of programs scanned and suspicious count of each scan in a database."),
    ("Safety Awareness Page", "Explains warning signs of keyloggers and simple steps to protect and recover."),
    ("Safe Demo Test", "A harmless test program lets anyone see the detection working without using real malware."),
]
t = Table([["Feature", "Description"]] + [[Paragraph("<b>%s</b>" % a, BODY), Paragraph(b, BODY)] for a, b in feats], colWidths=[4.5*cm, 11.5*cm])
t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1b2a49")), ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                       ("GRID", (0,0), (-1,-1), 0.5, colors.lightgrey), ("VALIGN", (0,0), (-1,-1), "TOP")]))
story.append(t)

# ---------- 5 ----------
head("5. Technology Stack")
bullets([
    "<b>Python 3</b> - main programming language",
    "<b>Flask</b> - lightweight web framework for the web pages",
    "<b>psutil</b> - reads the list of running programs",
    "<b>SQLite</b> - built-in database for scan history",
    "<b>HTML and CSS</b> - user interface",
    "<b>Git and GitHub</b> - version control and hosting the source code",
])

# ---------- 6 ----------
story.append(PageBreak())
head("6. Project Screenshots (Proof of Work)")
shot("home.png", "Figure 1: Homepage with explanation and Start Scan button")
shot("scan.png", "Figure 2: Scan result showing a flagged program (HIGH risk) and the reason")
story.append(PageBreak())
shot("history.png", "Figure 3: Backend data - scan history saved in the SQLite database")
shot("awareness.png", "Figure 4: Safety awareness page")

# ---------- 7 ----------
head("7. Open Source Repository")
para("The complete source code and a README with run instructions are available on GitHub:")
para("<link href='%s' color='blue'>%s</link>" % (GITHUB_LINK, GITHUB_LINK))

# ---------- 8 ----------
head("8. Future Scope")
bullets([
    "Check startup programs and browser extensions, which are common hiding places.",
    "Detect programs that hook the keyboard using deeper system checks.",
    "Add email or desktop alerts when a HIGH risk program is found.",
    "Let users update the keylogger list online and add a one-click option to end a program.",
    "Build a mobile app and a version for Linux and macOS, and add machine learning to spot unknown threats.",
])

SimpleDocTemplate(OUTPUT, pagesize=A4, leftMargin=2.5*cm, rightMargin=2.5*cm, topMargin=2*cm, bottomMargin=2*cm,
                  title="KeyGuard - Cyber Security Capstone", author=YOUR_NAME).build(story)
print("Created", OUTPUT)
