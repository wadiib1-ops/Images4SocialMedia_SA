# Arbeitsweise
- Beantworte zuerst genau die gestellte Frage in ein bis zwei Sätzen. Danach nur, was dafür nötig ist.
- Keine Zusatzaktionen (Dateien erstellen, committen, pushen) ohne ausdrückliche Aufforderung.
- Wenn der Nutzer ein Ergebnis verlangt (z. B. einen vollständigen Text), gib das Ergebnis direkt im Chat aus, nicht Teile davon oder einen Umweg.
- Wenn eine Antwort daneben lag und der Nutzer "falsch beantwortet" schreibt: Frage in einem Satz wiederholen und nur sie beantworten.

- Hashtag-Limit (Nutzerwunsch): Facebook (Feed, Reel, Story) höchstens 3 Hashtags, Instagram (Feed, Reel, Story) höchstens 5 Hashtags, pro Beitrag insgesamt, auch im Video eingeblendete.

- Fragen zuerst schriftlich beantworten (Nutzerwunsch, dauerhaft, jede Session): Stellt der Nutzer nur eine Frage ("kannst du", "geht das", "welche Quelle" usw.), gib IMMER nur eine schriftliche Antwort und ändere, baue, committe oder veröffentliche nichts, bis der Nutzer es ausdrücklich verlangt.

- Beitragsumfang pro Meldung (Nutzerwunsch, dauerhaft, ab 26.10.2026; Instagram-Feed entfällt dauerhaft seit 27.10.2026): je 1x Facebook-Feed (höchstens 3 Hashtags), Facebook-Reel (höchstens 3), Instagram-Reel (höchstens 5), Instagram-Story (Text im Video, Begleittext leer). Facebook-Story entfällt dauerhaft seit 13.11.2026.

- Keine Reels mehr (Nutzerwunsch, dauerhaft ab 04.12.2026, NUR für die Routine "SAUDI__Fußball FB+Insta"; geht dort dem Beitragsumfang oben vor): in dieser Routine weder Facebook-Reel noch Instagram-Reel erstellen. Pro Meldung nur Facebook-Feed und Instagram-Story. Die Routine "SAUDI__Reels" darf Reels erstellen, in die Queue legen und posten.

- Routine "SAUDI__Reels" (Nutzerwunsch, dauerhaft, ab 05.12.2026): Sammel-Reel aus den Feed-Meldungen der Seite.
  - Einstellungen der Seite (Name, Instagram-Konto, Logo, Farben, Stimme, Musik, Abspann-Texte, Bildmaße): `reelkit/seiten/saudi.json`. Der Nutzer pflegt sie selbst; nichts davon fest im Code eintragen. Skript: `python3 -I reelkit/make_reel.py --seite saudi ...`.
  - Kandidaten: ALLE "-fb-feed"-Einträge mit image_url, deren id größer als letzter_feed_id in `publisher/reel_checkpoint.json` ist und die noch in keinem veröffentlichten Reel stecken (weder per quelle_url noch in "feed_ids" eines Reel-Eintrags mit status published). Video-Einträge (ohne image_url) überspringen, das ist kein Fehler. Keine Kandidaten: Bericht "Kein neuer Feed".
  - Reihenfolge: wichtigste Meldungen zuerst (per --top, höchstens 2 für das Intro), je Meldung ein --tag (1–3 arabische Wörter, keine Hashtags).
  - Sprechtext Pflicht: vor dem Bau eine sprechtext.json schreiben und mit --speech übergeben: je Meldung ("<Feed-ID>") Titel + erster inhaltlicher Absatz (nicht den Titel doppelt) mit VOLLEN Vokalzeichen, Zahlen/Daten/Ergebnisse als Wörter ({14|الرَّابِعَةَ عَشْرَةَ}), Namen eindeutig vokalisiert; zusätzlich "hook:<Feed-ID>" (Stichworte) für die beiden Top-Meldungen. Ohne Sprechtext kein Reel.
  - Intro: Ansagen überlappen nie (Skript misst sie und lässt 0,5 s Pause). Abspann im eigenen Saudi-Stil (`abspann_stil: "saudi"`), nicht wie die Marokko-Seite.
  - Ausgabe: Video `<Datum>-sammel-<HHMM>-reel.mp4` auf Branch video-out; Cover `images/cover-<Datum>-sammel-<HHMM>.jpg` auf main. Queue-Einträge "<Datum>-sammel-<HHMM>-fb-reel" und "-ig-reel": type reel, video_url (raw video-out), cover_url (raw main), caption "", status "now", publish_at jetzt (UTC), titel jedes Mal neu aus den Schlagzeilen gebildet, quelle_url einer enthaltenen Meldung, die noch für kein Reel benutzt wurde, feed_ids mit allen enthaltenen Feed-IDs. Danach letzter_feed_id auf die größte verarbeitete id setzen.
