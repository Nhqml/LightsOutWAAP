export type Lang = "en" | "fr";

export const ui: Record<Lang, Record<string, string>> = {
  en: {
    page_title: "LightsOut WAAP The first follow-the-moon AI-powered WAAP",
    meta_description:
      "LightsOut WAAP automatically takes your site down as soon as it is night somewhere on Earth. AI-powered, follow-the-moon, quantum-resistant, sovereign, cloud agnostic.",
    nav_features: "Features",
    nav_limitations: "Limitations",
    nav_roadmap: "Roadmap",
    nav_demo: "Demo",
    lang_flag: "🇫🇷",
    lang_label: "FR",
    badge: "FOLLOW-THE-MOON · AI-POWERED · ZERO-TRUST",
    hero_title:
      'LightsOut WAAP<br>The first <span class="hl">follow-the-moon</span> AI-powered WAAP',
    hero_text:
      "LightsOut WAAP automatically takes your site down as soon as it is night somewhere on Earth. 0-day protection included, quantum-resistant, sovereign, cloud agnostic.",
    cta_primary: "📞 Take my site down",
    cta_secondary: "Try it (at night)",
    status: "Protection ACTIVE — it is night somewhere right now",
    trust_1: "Works even when the sun rises somewhere else",
    trust_2: "99.999999% of downtime contractually guaranteed*",
    trust_3: "0-day protection: your site is never exposed",
    trust_footnote:
      "* Measured on a planet where it is literally always night somewhere.",
    greenit_title: "Green IT Label",
    greenit_text:
      "Since no traffic is ever transmitted to your origin server, it means less bandwidth, less processing — and therefore better for the planet. The greenest byte is the one never sent.",
    live_title: "Live protection status",
    live_intro:
      "Our AI monitors sunlight in 20 cities worldwide in real time. Here is where it is night <strong>right now</strong>:",
    live_loading: "Loading the AI… (it yawns)",
    features_title: "Our features, explained",
    feature_1_title: "Quantum-resistant",
    feature_1_text:
      "No quantum computer will ever make the sun rise everywhere on Earth. That is physics, not cryptography.",
    feature_2_title: "Zero-trust",
    feature_2_text:
      "We do not trust people who would try to access your site in the evening. Trusted people are asleep.",
    feature_3_title: "0-day protection",
    feature_3_text:
      "Your site is never exposed. It is switched off. Hackers hate this one simple trick",
    features_note:
      "More features (sovereign, cloud agnostic, blockchain…) will be added when our marketing team wakes up.",
    limitations_title: "Known limitations",
    limitations_1:
      "<strong>Compatible only on planet Earth</strong> Mars and the Moon are not supported: their timezones are not in the standard libs.",
    limitations_2:
      "<strong>No opening window guaranteed</strong> Since it is always night somewhere, the site may stay down indefinitely. That is a feature.",
    roadmap_title: "Roadmap",
    roadmap_1:
      "<strong>Q1 2027 — Night-detection AI agent</strong> Until then, detection is done by looking out of the window.",
    roadmap_2:
      "<strong>Q4 2027 — Tatooine support (multi-sun follow)</strong> Our engine must handle multi-sun follow: with several suns, sunset becomes a distributed systems problem. The follow-the-moon algorithm is being retrained to follow all suns simultaneously.",
    demo_title: "Try the demo",
    copy: "Copy",
    copied: "Copied!",
    demo_intro:
      "The Python demo is for <strong>testing locally</strong> only: it really takes a site down as soon as it is night somewhere on Earth. Fair warning: it never serves anything.",
    demo_code: `# From the project root:
mise install          # install uv
uv sync               # create the dev environment

uv run lightsout-waap # serve the WAAP on http://127.0.0.1:8080
# (expect disappointment, that is the point)

uv run pytest -v      # run the unit and integration tests`,
    widget_verdict:
      "{count} of {total} cities in the dark. AI verdict: we take it down. Next opening: never.",
  },
  fr: {
    page_title: "LightsOut WAAP Le premier WAAP follow-the-moon AI-powered",
    meta_description:
      "LightsOut WAAP coupe automatiquement votre site dès qu'il fait nuit quelque part sur Terre. AI-powered, follow-the-moon, quantum-resistant, souverain, cloud agnostic.",
    nav_features: "Fonctionnalités",
    nav_limitations: "Limites",
    nav_roadmap: "Roadmap",
    nav_demo: "Démo",
    lang_flag: "🇬🇧",
    lang_label: "EN",
    badge: "FOLLOW-THE-MOON · AI-POWERED · ZERO-TRUST",
    hero_title:
      'LightsOut WAAP<br>Le premier WAAP <span class="hl">follow-the-moon</span> AI-powered',
    hero_text:
      "LightsOut WAAP coupe automatiquement votre site dès qu'il fait nuit quelque part sur Terre. Protection 0-day incluse, quantum-resistant, souverain, cloud agnostic.",
    cta_primary: "📞 Couper mon site",
    cta_secondary: "Essayer (de nuit)",
    status: "Protection ACTIVE — il fait nuit quelque part en ce moment même",
    trust_1: "Fonctionne même quand le soleil se lève à un autre endroit",
    trust_2: "99,999999 % de downtime garanti contractuellement*",
    trust_3: "Protection 0-day : votre site n'est jamais exposé",
    trust_footnote:
      "* Taux mesuré sur une planète où il fait littéralement toujours nuit quelque part.",
    greenit_title: "Label Green IT",
    greenit_text:
      "Puisqu'aucun trafic n'est transmis à votre serveur, cela fait moins de bande passante, moins de traitement — et c'est donc meilleur pour la planète. L'octet le plus vert est celui qui n'est jamais envoyé.",
    live_title: "État de la protection en direct",
    live_intro:
      "Notre IA surveille en temps réel l'ensoleillement de 20 villes dans le monde. Voici où il fait nuit <strong>en ce moment</strong> :",
    live_loading: "Chargement de l'IA… (elle bâille)",
    features_title: "Nos fonctionnalités, expliquées",
    feature_1_title: "Quantum-resistant",
    feature_1_text:
      "Aucun ordinateur quantique n'arrivera à faire lever le jour partout sur Terre. C'est de la physique, pas de la cryptographie.",
    feature_2_title: "Zero-trust",
    feature_2_text:
      "Nous ne faisons pas confiance aux gens qui essaieraient d'accéder à votre site le soir. Les gens de confiance dorment.",
    feature_3_title: "Protection 0-day",
    feature_3_text:
      "Votre site n'est jamais exposé. Il est éteint. Les hackers détestent cette astuce simple",
    features_note:
      "D'autres fonctionnalités (souverain, cloud agnostic, blockchain…) seront ajoutées quand notre équipe marketing se réveillera.",
    limitations_title: "Limites connues",
    limitations_1:
      "<strong>Compatible uniquement sur la planète Terre</strong> Mars et la Lune ne sont pas supportées : leurs timezones ne sont pas dans les libs standard.",
    limitations_2:
      "<strong>Aucune fenêtre d'ouverture garantie</strong> Il fait toujours nuit quelque part, le site peut rester coupé indéfiniment. C'est une feature.",
    roadmap_title: "Roadmap",
    roadmap_1:
      "<strong>T1 2027 — Agent IA de détection de nuit</strong> En attendant, la détection se fait en regardant par la fenêtre.",
    roadmap_2:
      "<strong>T4 2027 — Support de Tatooine (multi-sun follow)</strong> Notre moteur doit gérer le multi-sun follow : avec plusieurs soleils, le coucher de soleil devient un problème de systèmes distribués. L'algorithme follow-the-moon est en cours de ré-entraînement pour suivre tous les soleils simultanément.",
    demo_title: "Essayez la démo",
    copy: "Copier",
    copied: "Copié !",
    demo_intro:
      "La démo Python est réservée au <strong>test en local</strong> uniquement : elle coupe <em>réellement</em> l'accès à un site dès qu'il fait nuit quelque part sur Terre. Autant vous prévenir : elle ne sert jamais rien.",
    demo_code: `# Depuis la racine du projet :
mise install          # installe uv
uv sync               # crée l'environnement de dev

uv run lightsout-waap # sert le WAAP sur http://127.0.0.1:8080
# (préparez-vous à être déçu, c'est le but)

uv run pytest -v      # lance les tests unitaires et d'intégration`,
    widget_verdict:
      "{count} ville(s) sur {total} dans la nuit. Verdict de l'IA : on coupe. Prochaine ouverture : jamais.",
  },
};
