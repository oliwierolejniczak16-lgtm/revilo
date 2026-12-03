# Budżet na Spokojnie — strona sprzedażowa e-booka

Statyczny, responsywny landing page w języku polskim, gotowy do publikacji na Netlify. Strona opisuje rzeczywistą zawartość poradnika „Gdzie znikają Twoje pieniądze? 30-dniowy system kontroli wydatków i planowania domowego budżetu”.

## Podgląd lokalny

Otwórz `index.html` w przeglądarce albo uruchom prosty serwer statyczny w katalogu projektu. Strona nie wymaga instalacji zależności ani procesu kompilacji.

## Przed publikacją i uruchomieniem sprzedaży

1. W `script.js` ustaw `PRICE_PLN` na uzgodnioną cenę w złotych.
2. W `script.js` wklej publiczny adres koszyka w `CHECKOUT_URL` (np. z Naffy lub Easycart). Bez tego strona pozostaje wersją demonstracyjną; przycisk zakupu jest nieaktywny i nie udaje płatności.
3. W stopce `index.html` uzupełnij nazwę i dane sprzedawcy, adres kontaktowy oraz opublikowane dokumenty: regulamin, politykę prywatności i informacje o prawach konsumenta.
4. Skonfiguruj produkt i automatyczne dostarczanie pliku po płatności bezpośrednio w wybranej platformie sprzedażowej. Sprawdź zakup testowy w panelu tej platformy przed publikacją linku.

## Pliki i bezpieczeństwo

- `public/assets/okladka.jpg` to render rzeczywistej okładki z pierwszej strony PDF.
- Trzy obrazy `sample-*.png` to podglądy stron 3, 32 i 34. Są to przykładowe strony, nie pełny produkt.
- Pełny e-book nie jest częścią projektu ani katalogu `public/`. Reguła `.gitignore` wyklucza pliki PDF.
- Makieta książki i elementy ilustracyjne są zbudowane w CSS. Topview i narzędzie generowania obrazów nie były podłączone; wykorzystano prawdziwą okładkę zamiast tworzyć zastępczą okładkę produktu.

## Publikacja na Netlify

Wybierz „Add new site” → „Deploy manually” i przeciągnij katalog projektu albo połącz repozytorium. Projekt jest statyczny: katalog publikacji to katalog główny, bez komendy build. Plik `netlify.toml` ustawia publikację z `.`.

## Oparte na publikacji

PDF ma 38 stron, spis treści obejmuje 17 tematów, program wdrożenia ma cztery etapy (dni 1–7, 8–14, 15–21 i 22–30), a materiał zawiera sześć arkuszy. Strona nie dodaje opinii klientów, niepotwierdzonych rezultatów, wymyślonej ceny ani fikcyjnych danych sprzedawcy.
