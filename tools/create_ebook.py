"""Create the coordinated PDF cover and private finished e-book."""

from pathlib import Path

from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(r"C:\Users\PC\Downloads\Gdzie_znikaja_Twoje_pieniadze_ebook.pdf")
OUTPUT_DIR = ROOT / "private-product"
COVER_PDF = OUTPUT_DIR / "okladka-budzet-na-spokojnie.pdf"
FINISHED_PDF = OUTPUT_DIR / "Gdzie-znikaja-twoje-pieniadze-edycja-z-okladka.pdf"

FONT_REGULAR = Path(r"C:\Windows\Fonts\segoeui.ttf")
FONT_BOLD = Path(r"C:\Windows\Fonts\segoeuib.ttf")

INK = colors.HexColor("#173336")
GREEN = colors.HexColor("#51766A")
SAGE = colors.HexColor("#DCE7DE")
GOLD = colors.HexColor("#D4B16E")
PAPER = colors.HexColor("#F6F5F0")
WHITE = colors.HexColor("#FFFDF6")
MUTED = colors.HexColor("#687772")


def build_cover() -> None:
    pdfmetrics.registerFont(TTFont("Segoe", str(FONT_REGULAR)))
    pdfmetrics.registerFont(TTFont("Segoe-Bold", str(FONT_BOLD)))
    width, height = A4
    page = canvas.Canvas(str(COVER_PDF), pagesize=A4, pageCompression=1)
    page.setTitle("Gdzie znikają Twoje pieniądze? - Budżet na Spokojnie")
    page.setAuthor("Budżet na Spokojnie")
    page.setSubject("30-dniowy system kontroli wydatków i planowania domowego budżetu")

    # Calm, solid background and a restrained editorial frame.
    page.setFillColor(INK)
    page.rect(0, 0, width, height, fill=1, stroke=0)
    page.setStrokeColor(colors.HexColor("#315153"))
    page.setLineWidth(0.6)
    page.line(48, 65, 48, height - 65)
    page.setFillColor(GOLD)
    page.circle(48, height - 59, 2.4, fill=1, stroke=0)

    # Brand lockup.
    page.setFillColor(GREEN)
    page.circle(76, height - 66, 14, fill=1, stroke=0)
    page.setFillColor(WHITE)
    page.setFont("Segoe-Bold", 14)
    page.drawCentredString(76, height - 71, "B")
    page.setFont("Segoe-Bold", 10)
    page.setFillColor(WHITE)
    page.drawString(99, height - 69, "BUDŻET NA SPOKOJNIE")
    page.setFont("Segoe", 8)
    page.setFillColor(colors.HexColor("#AFC2B8"))
    page.drawRightString(width - 48, height - 69, "PORADNIK PRAKTYCZNY")

    # Small edition marker.
    page.setFillColor(colors.HexColor("#1D4142"))
    page.roundRect(62, 685, 134, 25, 12.5, fill=1, stroke=0)
    page.setFillColor(colors.HexColor("#D7E2D9"))
    page.setFont("Segoe-Bold", 8)
    page.drawCentredString(129, 694, "SYSTEM NA 30 DNI")

    # Product title and factual subtitle.
    page.setFillColor(WHITE)
    page.setFont("Segoe-Bold", 39)
    page.drawString(62, 618, "Gdzie znikają")
    page.drawString(62, 568, "Twoje pieniądze?")
    page.setFillColor(GOLD)
    page.roundRect(64, 545, 83, 3.5, 1.7, fill=1, stroke=0)
    page.setFillColor(colors.HexColor("#DAE3DD"))
    page.setFont("Segoe", 13)
    page.drawString(62, 510, "30-dniowy system kontroli wydatków")
    page.drawString(62, 490, "i planowania domowego budżetu")

    # Purposeful, vector-drawn 4-step diagram instead of a generic AI image.
    card_x, card_y, card_w, card_h = 62, 188, width - 112, 262
    page.setFillColor(colors.HexColor("#091E21"))
    page.roundRect(card_x + 7, card_y - 8, card_w, card_h, 13, fill=1, stroke=0)
    page.setFillColor(PAPER)
    page.roundRect(card_x, card_y, card_w, card_h, 13, fill=1, stroke=0)
    page.setFillColor(GREEN)
    page.roundRect(card_x, card_y + card_h - 5, card_w, 5, 2.5, fill=1, stroke=0)
    page.setFillColor(MUTED)
    page.setFont("Segoe-Bold", 7.5)
    page.drawString(card_x + 23, card_y + card_h - 30, "OD DANYCH DO DECYZJI")
    page.setStrokeColor(colors.HexColor("#D6DED6"))
    page.setLineWidth(0.8)
    page.line(card_x + 23, card_y + card_h - 43, card_x + card_w - 23, card_y + card_h - 43)

    labels = [("01", "Zbierz"), ("02", "Opisz"), ("03", "Policz"), ("04", "Zdecyduj")]
    start_y = card_y + 173
    for index, (number, label) in enumerate(labels):
        y = start_y - index * 36
        if index < len(labels) - 1:
            page.setStrokeColor(colors.HexColor("#C9D6CD"))
            page.setLineWidth(1)
            page.line(card_x + 37, y - 5, card_x + 37, y - 31)
        page.setFillColor(SAGE if index < 3 else colors.HexColor("#F0E8D4"))
        page.circle(card_x + 37, y, 11, fill=1, stroke=0)
        page.setFillColor(GREEN if index < 3 else colors.HexColor("#9A7741"))
        page.setFont("Segoe-Bold", 6.5)
        page.drawCentredString(card_x + 37, y - 2.4, number)
        page.setFillColor(INK)
        page.setFont("Segoe-Bold", 11)
        page.drawString(card_x + 58, y - 4, label)
        page.setFillColor(MUTED)
        page.setFont("Segoe", 8)
        suffix = ["wydatki", "transakcje", "powtarzalne koszty", "kolejny miesiąc"][index]
        page.drawString(card_x + 112, y - 4, suffix)

    # 30-day focal point and a quiet orbit motif.
    cx, cy = card_x + card_w - 94, card_y + 138
    page.setStrokeColor(colors.HexColor("#D5E0D6"))
    page.setLineWidth(8)
    page.circle(cx, cy, 46, fill=0, stroke=1)
    page.setStrokeColor(GOLD)
    page.setLineWidth(8)
    page.arc(cx - 46, cy - 46, cx + 46, cy + 46, 45, 205)
    page.setFillColor(INK)
    page.setFont("Segoe-Bold", 24)
    page.drawCentredString(cx, cy + 1, "30")
    page.setFont("Segoe-Bold", 8)
    page.setFillColor(GREEN)
    page.drawCentredString(cx, cy - 14, "DNI")
    page.setFillColor(MUTED)
    page.setFont("Segoe", 7.5)
    page.drawCentredString(cx, card_y + 54, "własne tempo")

    # Factual deliverables and edition footer.
    page.setFillColor(colors.HexColor("#D8E2DB"))
    page.setFont("Segoe-Bold", 8)
    page.drawString(62, 128, "17 TEMATÓW")
    page.setFillColor(GOLD)
    page.circle(133, 131, 1.6, fill=1, stroke=0)
    page.setFillColor(colors.HexColor("#D8E2DB"))
    page.drawString(146, 128, "6 ARKUSZY DO WYPEŁNIENIA")
    page.setFillColor(colors.HexColor("#AFC2B8"))
    page.setFont("Segoe", 8)
    page.drawString(62, 79, "Proste kroki  ·  przykłady  ·  arkusze do pracy")
    page.setFillColor(colors.HexColor("#AFC2B8"))
    page.drawRightString(width - 48, 79, "WYDANIE 1.0")

    page.showPage()
    page.save()


def build_finished_ebook() -> None:
    original = PdfReader(str(SOURCE))
    if len(original.pages) < 2:
        raise ValueError("Source e-book must contain the cover and at least one content page.")
    writer = PdfWriter()
    writer.add_page(PdfReader(str(COVER_PDF)).pages[0])
    writer.append(original, pages=(1, len(original.pages)))
    metadata = dict(original.metadata or {})
    metadata.update(
        {
            "/Title": "Gdzie znikają Twoje pieniądze? - 30-dniowy system kontroli wydatków",
            "/Author": "Budżet na Spokojnie",
            "/Subject": "Praktyczny poradnik budżetu domowego dla polskich gospodarstw domowych",
        }
    )
    writer.add_metadata(metadata)
    with FINISHED_PDF.open("wb") as stream:
        writer.write(stream)


def main() -> None:
    if not SOURCE.is_file():
        raise FileNotFoundError(f"Source e-book was not found: {SOURCE}")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    build_cover()
    build_finished_ebook()
    result = PdfReader(str(FINISHED_PDF))
    if len(result.pages) != len(PdfReader(str(SOURCE)).pages):
        raise ValueError("The finished e-book page count differs from the original.")
    print(f"Cover PDF: {COVER_PDF}")
    print(f"Finished e-book: {FINISHED_PDF} ({len(result.pages)} pages)")


if __name__ == "__main__":
    main()
