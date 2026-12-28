(() => {
  const dictionaries = {
    en: {
      brand: "Gobez",
      login: "Log in",
      signup: "Sign up",
      about: "About",
      faq: "FAQ",
      contact: "Contact",
      terms: "Terms",
      privacy: "Privacy",
      footerCopy: "Gobez Tutoring Job Board · Addis Ababa, Ethiopia",
      support: "Support",
    },
    am: {
      brand: "ጎበዝ",
      login: "ግባ",
      signup: "ተመዝገብ",
      about: "ስለ እኛ",
      faq: "ተደጋጋሚ ጥያቄዎች",
      contact: "ያግኙን",
      terms: "ውሎች",
      privacy: "ግላዊነት",
      footerCopy: "ጎበዝ የአስጠኚ ሥራ ማስታወቂያ · አዲስ አበባ፣ ኢትዮጵያ",
      support: "ድጋፍ",
    },
  };
  const buttons = document.querySelectorAll("[data-language]");

  if (!buttons.length) return;

  const setLanguage = (language) => {
    const dictionary = dictionaries[language];
    document.documentElement.lang = language;
    localStorage.setItem("gobez-language", language);
    document.querySelectorAll("[data-i18n]").forEach((element) => {
      const value = dictionary[element.dataset.i18n];
      if (value) element.textContent = value;
    });
    buttons.forEach((button) => {
      const isActive = button.dataset.language === language;
      button.classList.toggle("language-button--active", isActive);
      button.setAttribute("aria-pressed", String(isActive));
    });
  };

  buttons.forEach((button) => button.addEventListener("click", () => setLanguage(button.dataset.language)));
  setLanguage(localStorage.getItem("gobez-language") || "en");
})();
