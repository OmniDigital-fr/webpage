(() => {
  const language = document.documentElement.lang;
  const explicitPortuguese = new URLSearchParams(location.search).get("lang") === "pt";

  if (language === "fr-FR" || explicitPortuguese) {
    try {
      localStorage.setItem("pcosta-language", language === "fr-FR" ? "fr" : "pt");
    } catch {
      // Language links remain usable when browser storage is unavailable.
    }
    return;
  }

  let savedLanguage;
  try {
    savedLanguage = localStorage.getItem("pcosta-language");
  } catch {
    // Use the browser language when storage is unavailable.
  }

  const browserLanguage = navigator.language.toLowerCase().split("-")[0];
  if ((savedLanguage || browserLanguage) === "fr") {
    const destination = new URL("fr.html", location.href);
    destination.hash = location.hash;
    location.replace(destination);
  }
})();
