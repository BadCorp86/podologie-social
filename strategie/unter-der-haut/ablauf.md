# Ablauf: Beitrag der Serie „Unter der Haut“ veröffentlichen

<NR> und <VIDEO> stehen im Auftrag der geplanten Aufgabe. BASIS = https://raw.githubusercontent.com/BadCorp86/podologie-social/main

1. Repo BadCorp86/podologie-social mit add_repo (access push) anhängen und klonen. Texte immer aus der Datei lesen, nie aus dem Gedächtnis: strategie/unter-der-haut/caption_<NR>.txt (Instagram), youtube_<NR>.txt (erste Zeile = Titel, Rest ab Zeile 3 = Beschreibung).
2. Doppelpost-Schutz: INSTAGRAM_GET_IG_USER_MEDIA (limit 10) und die Tabelle „Veröffentlichungen“ in lernprotokoll.md prüfen. Was schon online ist, nicht noch einmal posten.
3. Instagram-Reel: INSTAGRAM_POST_IG_USER_MEDIA (media_type REELS, video_url = BASIS/media/2027-01_unter-der-haut/<VIDEO>, share_to_feed true, caption wortgleich mit Zeilenumbrüchen, # nicht als %23), dann INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH (max_wait_seconds 300). Mit INSTAGRAM_GET_IG_MEDIA (id, permalink, caption) prüfen. Fehlt die Hashtag-Zeile, sie als ersten Kommentar posten.
4. YouTube-Short (Standard ab 17.12.2026, siehe Projektordner videos/_kit/YOUTUBE_STANDARD.md; Grund: 9 Shorts dieser Reihe endeten mit „Verarbeitung abgebrochen“, weil der Upload unvollständig ankam):
   a) Video in der Composio-Remote-Workbench von BASIS/media/2027-01_unter-der-haut/<VIDEO> laden. Größe mit der Datei im Repo vergleichen (GitHub-API size). Weicht sie ab: neu laden.
   b) upload_local_file, dann in EIGENER Workbench-Zelle (nichts anderes darin, kein Instagram parallel) run_composio_tool('YOUTUBE_MULTIPART_UPLOAD_VIDEO', …, account='podologie') mit privacyStatus private, categoryId 27, genau einmal. Immer account='podologie' angeben: das Standardkonto ist seit 17.12. Sabrinas Kanal.
   c) Video-ID sofort notieren. Kommt keine ID oder bricht der Aufruf ab: nicht neu hochladen, erst YOUTUBE_LIST_CHANNEL_VIDEOS (mine, account='podologie') prüfen.
   d) Nach 2–10 Minuten YOUTUBE_GET_VIDEO_DETAILS_BATCH (parts status, processingDetails, fileDetails, account='podologie'): uploadStatus=processed, processingStatus=succeeded und fileDetails.fileSize = Größe der hochgeladenen Datei. Erst dann YOUTUBE_UPDATE_VIDEO privacy_status=public.
   e) Video nicht abrufbar, Fehlerstatus oder Größe ungleich: genau einmal neu hochladen (neuer s3key) und Sergej melden. Das kaputte Video nicht löschen.
5. Instagram-Fehler: genau einmal mit einem neuen Container wiederholen. Ist eine Verbindung nicht aktiv, nicht neu verbinden, sondern Sergej darum bitten.
6. Protokoll: in lernprotokoll.md, Tabelle „Veröffentlichungen“, je Plattform eine Zeile: Datum/Uhrzeit, „Unter der Haut <NR>“, Media-ID bzw. YouTube-ID, Link. Committen und pushen (bei Konflikt vorher rebase).
7. Sergej kurz auf Deutsch mit beiden Links Bescheid geben. Nichts anderes posten, ändern oder löschen.
