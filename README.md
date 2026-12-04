# Budżet na Spokojnie — strona sprzedażowa e-booka

Statyczny, responsywny landing page w języku polskim, gotowy do publikacji na Netlify. Strona opisuje rzeczywistą zawartość poradnika „Gdzie znikają Twoje pieniądze? 30-dniowy system kontroli wydatków i planowania domowego budżetu”.

## Podgląd lokalny

Otwórz `site/index.html` w przeglądarce albo uruchom prosty serwer statyczny z katalogu `site/`. Strona nie wymaga instalacji zależności ani procesu kompilacji.

## Przed publikacją i uruchomieniem sprzedaży

1. W `site/script.js` ustaw `PRICE_PLN` na uzgodnioną cenę w złotych.
2. W `site/script.js` wklej publiczny adres koszyka w `CHECKOUT_URL` (np. z Naffy lub Easycart). Bez tego strona pozostaje wersją demonstracyjną; przycisk zakupu jest nieaktywny i nie udaje płatności.
3. W stopce `site/index.html` uzupełnij nazwę i dane sprzedawcy, adres kontaktowy oraz opublikowane dokumenty: regulamin, politykę prywatności i informacje o prawach konsumenta.
4. Skonfiguruj produkt i automatyczne dostarczanie pliku po płatności bezpośrednio w wybranej platformie sprzedażowej. Sprawdź zakup testowy w panelu tej platformy przed publikacją linku.

## Pliki i bezpieczeństwo

- `site/public/assets/okladka.jpg` to wizualizacja nowej, wektorowo zaprojektowanej okładki.
- Trzy obrazy `site/public/assets/sample-*.png` to podglądy stron 3, 32 i 34. Są to przykładowe strony, nie pełny produkt.
- Gotowy e-book znajduje się lokalnie w `private-product/`. Nie umieszczaj tego folderu w katalogu publikacji. Reguła `.gitignore` wyklucza go i wszystkie pliki PDF.
- Makieta książki i elementy ilustracyjne strony są zbudowane w CSS. Okładka używa własnej grafiki wektorowej, spójnej z paletą witryny.
- Skrypt `tools/create_ebook.py` odtwarza okładkę i tworzy nową kopię PDF-a z zachowaniem stron i odnośników.

## Publikacja na Netlify

Wybierz „Add new site” → „Deploy manually” i przeciągnij wyłącznie katalog `site/`, albo połącz repozytorium. Projekt jest statyczny, bez komendy build. Plik `netlify.toml` ustawia katalog publikacji na `site`, dzięki czemu `private-product/` nie trafia do wdrożenia.

## Oparte na publikacji

PDF ma 38 stron, spis treści obejmuje 17 tematów, program wdrożenia ma cztery etapy (dni 1–7, 8–14, 15–21 i 22–30), a materiał zawiera sześć arkuszy. Strona nie dodaje opinii klientów, niepotwierdzonych rezultatów, wymyślonej ceny ani fikcyjnych danych sprzedawcy.
