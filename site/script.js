// Wklej tutaj publiczny link do koszyka, np. z Naffy lub Easycart.
// Pozostaw pusty, dopóki płatność i dostarczenie pliku nie są skonfigurowane.
const CHECKOUT_URL = "";

// Wpisz cenę w złotych po jej ustaleniu, np. "49". Pusta wartość pokazuje pole do uzupełnienia.
const PRICE_PLN = "";

const menuButton = document.querySelector(".menu-toggle");
const nav = document.querySelector(".main-nav");

menuButton?.addEventListener("click", () => {
  const isOpen = menuButton.getAttribute("aria-expanded") === "true";
  menuButton.setAttribute("aria-expanded", String(!isOpen));
  nav?.classList.toggle("open", !isOpen);
  document.body.classList.toggle("menu-open", !isOpen);
});

nav?.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    nav.classList.remove("open");
    document.body.classList.remove("menu-open");
    menuButton?.setAttribute("aria-expanded", "false");
  });
});

const purchaseButton = document.querySelector(".purchase-button");
const purchaseState = document.querySelector(".checkout-state");
if (purchaseButton && CHECKOUT_URL.trim()) {
  purchaseButton.href = CHECKOUT_URL.trim();
  purchaseButton.target = "_blank";
  purchaseButton.rel = "noopener noreferrer";
  purchaseButton.removeAttribute("aria-disabled");
  purchaseState.textContent = "Płatność i dostarczenie pliku obsługuje podłączona platforma sprzedażowa.";
} else if (purchaseButton) {
  purchaseButton.addEventListener("click", (event) => event.preventDefault());
}

const price = document.querySelector(".price-placeholder");
if (price && PRICE_PLN.trim()) price.textContent = `${PRICE_PLN.trim()} zł`;

const year = document.querySelector("#year");
if (year) year.textContent = new Date().getFullYear();

const revealElements = document.querySelectorAll(".reveal");
if ("IntersectionObserver" in window && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const observer = new IntersectionObserver((entries, currentObserver) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-visible");
        currentObserver.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12, rootMargin: "0px 0px -24px 0px" });
  revealElements.forEach((element) => observer.observe(element));
} else {
  revealElements.forEach((element) => element.classList.add("is-visible"));
}
