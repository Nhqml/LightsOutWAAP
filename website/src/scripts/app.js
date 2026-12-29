/*
 * LightsOut WAAP live protection widget.
 * Localized strings and city names come from window.LIGHTSOUT_I18N,
 * defined inline by each localized page (index.html, fr.html).
 * This file contains no localized text.
 */
(function () {
  "use strict";

  const NIGHT_START = 22;
  const NIGHT_END = 6;
  const REFRESH_MS = 30000;

  function locale() {
    return document.documentElement.lang || "en";
  }

  function hourIn(timeZone) {
    return parseInt(
      new Intl.DateTimeFormat(locale(), {
        timeZone: timeZone,
        hour: "2-digit",
        hourCycle: "h23",
      }).format(new Date()),
      10
    );
  }

  function timeIn(timeZone) {
    return new Intl.DateTimeFormat(locale(), {
      timeZone: timeZone,
      hour: "2-digit",
      minute: "2-digit",
      hourCycle: "h23",
    }).format(new Date());
  }

  function isNight(hour) {
    return hour >= NIGHT_START || hour < NIGHT_END;
  }

  function render() {
    const i18n = window.LIGHTSOUT_I18N;
    const list = document.getElementById("night-list");
    const verdict = document.getElementById("verdict");
    if (!i18n || !list || !verdict) {
      return;
    }
    list.innerHTML = "";
    let count = 0;
    for (const [timeZone, name] of i18n.cities) {
      if (!isNight(hourIn(timeZone))) {
        continue;
      }
      count += 1;
      const item = document.createElement("li");
      const city = document.createElement("span");
      city.className = "city";
      city.textContent = name;
      item.appendChild(document.createTextNode("🌙 "));
      item.appendChild(city);
      item.appendChild(document.createTextNode(" — " + timeIn(timeZone)));
      list.appendChild(item);
    }
    verdict.textContent = i18n.verdict
      .replace("{count}", String(count))
      .replace("{total}", String(i18n.cities.length));
  }

  render();
  setInterval(render, REFRESH_MS);
})();
