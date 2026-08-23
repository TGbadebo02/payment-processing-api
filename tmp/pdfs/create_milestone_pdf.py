from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas
from pathlib import Path


OUT = Path("output/pdf/payment-processing-api-milestones.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

W, H = A4
NAVY = HexColor("#17233C")
BLUE = HexColor("#2563EB")
PALE_BLUE = HexColor("#EAF1FF")
GREEN = HexColor("#198754")
PALE_GREEN = HexColor("#E7F6ED")
GRAY = HexColor("#667085")
LIGHT = HexColor("#EEF1F5")
WHITE = HexColor("#FFFFFF")


def rounded_box(c, x, y, w, h, fill, radius=10, stroke=None):
    c.setFillColor(fill)
    c.setStrokeColor(stroke or fill)
    c.roundRect(x, y, w, h, radius, fill=1, stroke=1 if stroke else 0)


def text(c, x, y, value, size=10, color=NAVY, font="Helvetica"):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawString(x, y, value)


def centered(c, x, y, w, value, size=10, color=NAVY, font="Helvetica"):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawString(x + (w - stringWidth(value, font, size)) / 2, y, value)


c = canvas.Canvas(str(OUT), pagesize=A4)
c.setTitle("Payment Processing API - Project Milestones")
c.setAuthor("Payment Processing API project")

# Header
c.setFillColor(NAVY)
c.rect(0, H - 150, W, 150, fill=1, stroke=0)
text(c, 42, H - 54, "PAYMENT PROCESSING API", 10, HexColor("#AFC7FF"), "Helvetica-Bold")
text(c, 42, H - 88, "Project Milestones", 26, WHITE, "Helvetica-Bold")
text(c, 42, H - 112, "A simple roadmap from foundation to a demo-ready MVP", 11, HexColor("#D8E1F3"))
rounded_box(c, W - 169, H - 105, 127, 34, BLUE, 17)
centered(c, W - 169, H - 93, 127, "CURRENT: FOUNDATION", 8.5, WHITE, "Helvetica-Bold")

# Snapshot
text(c, 42, H - 182, "Where the project is now", 15, NAVY, "Helvetica-Bold")
cards = [
    ("DONE", "Project setup", "Spring Boot + Java 21", PALE_GREEN, GREEN),
    ("DONE", "Database setup", "PostgreSQL + Flyway", PALE_GREEN, GREEN),
    ("NEXT", "First API feature", "User registration", PALE_BLUE, BLUE),
]
gap = 10
card_w = (W - 84 - 2 * gap) / 3
for i, (tag, title, detail, bg, accent) in enumerate(cards):
    x = 42 + i * (card_w + gap)
    rounded_box(c, x, H - 260, card_w, 58, bg, 8)
    text(c, x + 10, H - 219, tag, 7.5, accent, "Helvetica-Bold")
    text(c, x + 10, H - 237, title, 10, NAVY, "Helvetica-Bold")
    text(c, x + 10, H - 252, detail, 8, GRAY)

# Roadmap
text(c, 42, H - 296, "Milestone roadmap", 15, NAVY, "Helvetica-Bold")
milestones = [
    ("1", "Foundation", "Set up the app, database, and first migration.", "COMPLETE", GREEN),
    ("2", "Users & security", "Register users, hash passwords, and add JWT login.", "NEXT", BLUE),
    ("3", "Accounts", "Create accounts, view balances, and add simulated funds.", "PLANNED", GRAY),
    ("4", "Transfers", "Move funds safely and prevent invalid or double spending.", "PLANNED", GRAY),
    ("5", "Transaction history", "Record each debit and credit in an immutable history.", "PLANNED", GRAY),
    ("6", "Release-ready MVP", "Add tests, API docs, Docker setup, and usage guidance.", "PLANNED", GRAY),
]
start_y = H - 334
row_h = 52
for i, (number, title, desc, status, accent) in enumerate(milestones):
    y = start_y - i * row_h
    if i < len(milestones) - 1:
        c.setStrokeColor(LIGHT)
        c.setLineWidth(2)
        c.line(58, y - 39, 58, y - 53)
    c.setFillColor(accent if status != "PLANNED" else WHITE)
    c.setStrokeColor(accent if status != "PLANNED" else HexColor("#B7C0CE"))
    c.circle(58, y - 17, 13, fill=1, stroke=1)
    centered(c, 45, y - 21, 26, number, 9, WHITE if status != "PLANNED" else GRAY, "Helvetica-Bold")
    text(c, 82, y - 10, title, 11, NAVY, "Helvetica-Bold")
    text(c, 82, y - 27, desc, 8.5, GRAY)
    badge_w = 53
    rounded_box(c, W - 42 - badge_w, y - 25, badge_w, 18,
                PALE_GREEN if status == "COMPLETE" else PALE_BLUE if status == "NEXT" else LIGHT, 9)
    centered(c, W - 42 - badge_w, y - 19, badge_w, status, 6.8, accent, "Helvetica-Bold")

# Definition of success
box_y = 86
rounded_box(c, 42, box_y, W - 84, 82, HexColor("#F7F8FA"), 10)
text(c, 56, box_y + 59, "MVP SUCCESS LOOKS LIKE", 8, BLUE, "Helvetica-Bold")
text(c, 56, box_y + 40, "A user can register, log in, create an account, fund it, transfer", 9.5, NAVY)
text(c, 56, box_y + 25, "simulated money, and view a reliable transaction history.", 9.5, NAVY)
text(c, 56, box_y + 8, "Quality gates: secure access, correct balances, tests, and clear API documentation.", 8, GRAY)

# Footer
c.setStrokeColor(LIGHT)
c.line(42, 59, W - 42, 59)
text(c, 42, 39, "Portfolio project - simulated funds only", 7.5, GRAY)
right = "Prepared 23 August 2026  |  Page 1 of 1"
c.setFont("Helvetica", 7.5)
c.setFillColor(GRAY)
c.drawRightString(W - 42, 39, right)

c.showPage()
c.save()
print(OUT.resolve())
