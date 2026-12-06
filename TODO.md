# À faire

- [ ] Déterminer la version minimale de Python requise par Yikiforma et ses dépendances. La documenter dans le README et la vérifier dans `install.py` avec `sys.version_info` avant de créer le venv. Afficher un message clair si la version est trop ancienne. Prévoir aussi le cas où un `.venv` existant utilise une autre version de Python.
- [ ] Surveiller l’emploi du temps et envoyer une notification dès qu’un ajout, une modification ou une suppression est détecté.
- [ ] Permettre l’abonnement à l’emploi du temps dans Google Agenda et dans Calendrier iCloud via une URL iCalendar (`.ics`). Mettre à jour le calendrier dès qu’un changement est détecté et vérifier que les deux services récupèrent les ajouts, modifications et suppressions lors de leur prochaine synchronisation.
