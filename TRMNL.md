# Abwassermonitoring einrichten

## GitHub

Die Polling-Adresse setzt voraus, dass die Dateien im öffentlichen Repository nikokoren/abwasser auf main liegen. Der Workflow in .github/workflows/update.yml benötigt Schreibzugriff auf den Repository-Inhalt. Er ersetzt bei jedem Lauf das Verzeichnis data und aktualisiert custom_fields.txt. Nach der Veröffentlichung den Workflow in GitHub Actions manuell starten, die Änderungen bei neuen Daten prüfen und die folgende Adresse ohne Anmeldung testen.

https://raw.githubusercontent.com/nikokoren/abwasser/main/data/muenchen.json

## TRMNL

1. Einen privaten Plugin-Eintrag mit dem Namen Abwassermonitor anlegen. Das Symbol und den Beschreibungstext mit Quellenangabe aus settings übernehmen.
2. Als Strategie Polling und als Methode GET wählen. Die folgende URL als einzelne Zeile einfügen. Header und Body leer lassen. Ohne Standortwahl wird München geladen.

```text
https://cdn.jsdelivr.net/gh/nikokoren/abwasser@main/data/{{ station | default: 'muenchen' }}.json
```

3. Den Inhalt von custom_fields.txt in Form Fields einfügen. München ist voreingestellt. Wenn sich die Standortliste ändert, das Feld erneut kopieren.
4. Unter Markup für Full, Half Horizontal, Half Vertical und Quadrant jeweils die gleichnamige Datei aus templates einfügen. Shared bleibt leer.
5. In der Vorschau auf OG und X im Hochformat und Querformat alle vier Layouts prüfen. Auf lange Ortsnamen, abgeschnittene Linien und Umbrüche bei „zur Vorwoche“ achten. Quadrant zeigt nur Text.
6. Bei ausbleibenden Aktualisierungen GitHub Actions prüfen. GitHub kann geplante Läufe nach 60 Tagen ohne Aktivität deaktivieren.
