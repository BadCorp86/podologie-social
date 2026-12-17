# Ablauf: Beitrag der Serie „Unter der Haut“ veröffentlichen

<NR> und <VIDEO> stehen im Auftrag der geplanten Aufgabe. BASIS = https://raw.githubusercontent.com/BadCorp86/podologie-social/main

1. Repo BadCorp86/podologie-social mit add_repo (access push) anhängen und klonen. Texte immer aus der Datei lesen, nie aus dem Gedächtnis: strategie/unter-der-haut/caption_<NR>.txt (Instagram), youtube_<NR>.txt (erste Zeile = Titel, Rest ab Zeile 3 = Beschreibung).
2. Doppelpost-Schutz: INSTAGRAM_GET_IG_USER_MEDIA (limit 10) und die Tabelle „Veröffentlichungen“ in lernprotokoll.md prüfen. Was schon online ist, nicht noch einmal posten.
3. Instagram-Reel: INSTAGRAM_POST_IG_USER_MEDIA (media_type REELS, video_url = BASIS/media/2027-01_unter-der-haut/<VIDEO>, share_to_feed true, caption wortgleich mit Zeilenumbrüchen, # nicht als %23), dann INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH (max_wait_seconds 300). Mit INSTAGRAM_GET_IG_MEDIA (id, permalink, caption) prüfen. Fehlt die Hashtag-Zeile, sie als ersten Kommentar posten.
4. YouTube-Short: Video in der Composio-Remote-Workbench von derselben URL laden, mit upload_local_file bereitstellen, YOUTUBE_MULTIPART_UPLOAD_VIDEO (privacyStatus public, categoryId 27) genau einmal. Video-ID sofort notieren. Bei unklarem Ergebnis zuerst prüfen, ob das Video schon da ist, nicht blind wiederholen.
5. Instagram-Fehler: genau einmal mit einem neuen Container wiederholen. Ist eine Verbindung nicht aktiv, nicht neu verbinden, sondern Sergej darum bitten.
6. Protokoll: in lernprotokoll.md, Tabelle „Veröffentlichungen“, je Plattform eine Zeile: Datum/Uhrzeit, „Unter der Haut <NR>“, Media-ID bzw. YouTube-ID, Link. Committen und pushen (bei Konflikt vorher rebase).
7. Sergej kurz auf Deutsch mit beiden Links Bescheid geben. Nichts anderes posten, ändern oder löschen.
