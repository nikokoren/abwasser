# Abwassermonitoring einrichten

## GitHub

Die Polling-Adresse setzt voraus, dass die Dateien im öffentlichen Repository nikokoren/abwasser auf main liegen. Der Workflow in .github/workflows/update.yml benötigt Schreibzugriff auf den Repository-Inhalt. Er ersetzt bei jedem Lauf das Verzeichnis data und aktualisiert custom_fields.txt. Nach der Veröffentlichung den Workflow in GitHub Actions manuell starten, die Änderungen bei neuen Daten prüfen und die folgende Adresse ohne Anmeldung testen.

https://raw.githubusercontent.com/nikokoren/abwasser/main/data/muenchen.json

## TRMNL

1. Einen privaten Plugin-Eintrag mit dem Namen Abwassermonitoring anlegen. Das Symbol und den Beschreibungstext mit Quellenangabe aus settings übernehmen.
2. Als Strategie Polling wählen und diese URL eintragen.

```text
https://raw.githubusercontent.com/nikokoren/abwasser/main/data/{{ station }}.json
```

3. Den Inhalt von custom_fields.txt in Form Fields einfügen. München ist voreingestellt. Wenn sich die Standortliste ändert, das Feld erneut kopieren.
4. Unter Markup für Full, Half Horizontal, Half Vertical und Quadrant jeweils die gleichnamige Datei aus templates einfügen. Shared bleibt leer.
5. In der Vorschau auf OG und X im Hochformat und Querformat alle vier Layouts prüfen. Auf lange Ortsnamen, abgeschnittene Linien und Umbrüche bei „zur Vorwoche“ achten. Quadrant zeigt nur Text.
6. Bei ausbleibenden Aktualisierungen GitHub Actions prüfen. GitHub kann geplante Läufe nach 60 Tagen ohne Aktivität deaktivieren.
