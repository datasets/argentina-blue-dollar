# Provenance

`evolution.csv.gz` (sha256 1f13cc3c57c0e2137c1006e079ae0f987ad5c837de4347d92b9623673bedd8e9): https://api.bluelytics.com.ar/v2/evolution.csv, the full daily history offered on https://bluelytics.com.ar/api, retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. It is a snapshot; the scheduled job updates `data/` only.

Licence, from https://bluelytics.com.ar/acerca: "Los datos se publican bajo CC BY 4.0: podés usarlos citando a Bluelytics."

How Bluelytics makes it (same page): every five minutes on weekdays from 7:00 to 20:00 it reads several Argentine sites (Ámbito, DolarHoy, El Cronista or Infobae, Infodolar) and publishes the median buying and selling price, rounded to the peso. The official rate is Banco Nación's counter rate, or Ámbito's when that is not available. That describes how it works now; official rates for older days can differ from Banco Nación's by a few pesos. Each day's figure is the last one published that day.

Changes made: one row per day instead of two; gap added. No price altered. In 97 cases, all before March 2014, the buying price is above the selling price in the source; we left them. 5 April 2013 has no official rate, 16 November to 7 December 2017 has no rows, and about 95 other weekdays are missing, nearly all from 2011 to 2013. Weekends appear only from 2014 to May 2020.
