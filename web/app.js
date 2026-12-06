
/* ==================================================
   AlpineService Portal
   Modul 169 - LB3
   JavaScript und API-Kommunikation

   Aufgaben:
   - Tickets von der API abrufen
   - Neue Tickets an die API senden
   - Tickets in der Tabelle anzeigen
   - Eingaben überprüfen
   - Fehler und Erfolgsmeldungen anzeigen
   ================================================== */


/* ==================================================
   1. API-Adresse und HTML-Elemente
   ================================================== */

// Relativer API-Pfad.
// NGINX leitet Anfragen intern an api:5000 weiter.
// Dadurch benötigt der Browser keine interne Container-IP.
const API_URL = "/api/tickets";

// Zugriff auf die benötigten HTML-Elemente.
const form = document.getElementById("ticket-form");
const titleInput = document.getElementById("title");
const descriptionInput = document.getElementById("description");
const ticketList = document.getElementById("ticket-list");
const message = document.getElementById("message");
const submitButton = form.querySelector("button[type='submit']");


/* ==================================================
   2. Erfolgs- und Fehlermeldungen
   ================================================== */

// Zeigt eine Meldung an.
// Fehler werden rot, Erfolgsmeldungen grün dargestellt.
function showMessage(text, isError = false) {
  message.textContent = text;
  message.style.color = isError ? "#b91c1c" : "#15803d";
}

// Wandelt HTTP-Fehlercodes in verständliche Meldungen um.
function getErrorMessage(status) {
  switch (status) {
    case 400:
      return "Ungültige Eingabe. Bitte kontrollieren Sie die Ticketdaten.";

    case 404:
      return "Die API-Schnittstelle wurde nicht gefunden.";

    case 405:
      return "Diese HTTP-Methode ist nicht erlaubt.";

    case 413:
      return "Die übermittelten Daten sind zu gross.";

    case 502:
    case 504:
      return "Der API-Service ist momentan nicht erreichbar.";

    case 503:
      return "Die Datenbank ist momentan nicht verfügbar.";

    default:
      return "Ein Serverfehler ist aufgetreten.";
  }
}


/* ==================================================
   3. HTTP-Anfragen an die API
   ================================================== */

// Sendet eine Anfrage an die API und verarbeitet
// HTTP-Fehler sowie ungültige JSON-Antworten.
async function apiRequest(options = {}) {
  let response;

  try {
    response = await fetch(API_URL, options);
  } catch {
    throw new Error("Keine Verbindung zum API-Service möglich.");
  }

  // Nicht erfolgreiche HTTP-Antworten abfangen.
  // Funktioniert auch bei HTML-Fehlerseiten von NGINX.
  if (!response.ok) {
    throw new Error(getErrorMessage(response.status));
  }

  // Erfolgreiche Antworten müssen gültiges JSON enthalten.
  try {
    const data = await response.json();

    return {
      status: response.status,
      data: data
    };
  } catch {
    throw new Error("Die API hat keine gültige JSON-Antwort geliefert.");
  }
}


/* ==================================================
   4. Datum und Uhrzeit formatieren
   ================================================== */

// Wandelt den UTC-Zeitstempel der API in die
// Schweizer Datums- und Uhrzeitdarstellung um.
function formatDate(value) {
  const date = new Date(value);

  // Ungültige Zeitstempel abfangen.
  if (Number.isNaN(date.getTime())) {
    return "-";
  }

  return date.toLocaleString("de-CH", {
    timeZone: "Europe/Zurich"
  });
}


/* ==================================================
   5. Tickets in der HTML-Tabelle anzeigen
   ================================================== */

// Erstellt eine Tabellenzelle.
// textContent verhindert, dass Benutzereingaben
// als HTML oder JavaScript ausgeführt werden (XSS-Schutz).
function createCell(value) {
  const cell = document.createElement("td");
  cell.textContent = value;
  return cell;
}

// Erstellt für jedes Ticket eine neue Tabellenzeile.
function displayTickets(tickets) {

  // Vorhandene Tabellenzeilen entfernen.
  ticketList.replaceChildren();

  // Hinweis anzeigen, falls noch keine Tickets existieren.
  if (tickets.length === 0) {
    const row = document.createElement("tr");
    const cell = createCell("Noch keine Tickets vorhanden.");

    cell.colSpan = 5;

    row.appendChild(cell);
    ticketList.appendChild(row);

    return;
  }

  // Alle von der API gelieferten Tickets durchlaufen.
  tickets.forEach(function (ticket) {
    const row = document.createElement("tr");

    // Tabellenzellen gemäss API-Vertrag erstellen.
    row.appendChild(createCell(ticket.id));
    row.appendChild(createCell(ticket.title));
    row.appendChild(createCell(ticket.description));
    row.appendChild(createCell(ticket.status));
    row.appendChild(createCell(formatDate(ticket.created_at)));

    // Fertige Zeile zur Tickettabelle hinzufügen.
    ticketList.appendChild(row);
  });
}


/* ==================================================
   6. Bestehende Tickets abrufen (HTTP GET)
   ================================================== */

// Ruft alle gespeicherten Tickets von der API ab.
async function loadTickets() {

  // Ohne zusätzliche Optionen verwendet fetch HTTP GET.
  const result = await apiRequest();

  // Gemäss API-Vertrag muss GET ein JSON-Array liefern.
  if (result.status !== 200 || !Array.isArray(result.data)) {
    throw new Error("Die Ticketliste hat ein ungültiges Format.");
  }

  // Empfangene Tickets in der Tabelle darstellen.
  displayTickets(result.data);
}


/* ==================================================
   7. Neues Ticket erstellen (HTTP POST)
   ================================================== */

// Wird ausgeführt, wenn das Formular abgesendet wird.
form.addEventListener("submit", async function (event) {

  // Verhindert das normale Neuladen der Webseite.
  event.preventDefault();

  // Eingaben auslesen und Leerzeichen am Anfang
  // und am Ende entfernen.
  const title = titleInput.value.trim();
  const description = descriptionInput.value.trim();

  // Titel gemäss API-Vertrag überprüfen.
  if (title.length < 1 || title.length > 150) {
    showMessage("Der Titel muss 1 bis 150 Zeichen enthalten.", true);
    return;
  }

  // Beschreibung gemäss API-Vertrag überprüfen.
  if (description.length < 1 || description.length > 2000) {
    showMessage("Die Beschreibung muss 1 bis 2000 Zeichen enthalten.", true);
    return;
  }

  // Nur Titel und Beschreibung werden an die API gesendet.
  // ID, Status und Zeitstempel generiert das Backend.
  const ticket = {
    title: title,
    description: description
  };

  // Mehrfaches Absenden während der Anfrage verhindern.
  submitButton.disabled = true;

  try {

    // Ticket als JSON mittels HTTP POST übermitteln.
    const result = await apiRequest({
      method: "POST",

      headers: {
        "Content-Type": "application/json"
      },

      body: JSON.stringify(ticket)
    });

    // Gemäss API-Vertrag bedeutet HTTP 201:
    // Das Ticket wurde erfolgreich erstellt.
    if (result.status !== 201) {
      throw new Error("Unerwartete Antwort beim Erstellen des Tickets.");
    }

    // Formular nach erfolgreicher Erstellung leeren.
    form.reset();

    // Erfolgsmeldung anzeigen.
    showMessage("Ticket wurde erfolgreich erstellt.");

    // Ticketliste nach dem Speichern aktualisieren.
    // Separater Fehlerblock, da das Ticket bereits
    // erfolgreich erstellt wurde.
    try {
      await loadTickets();
    } catch {
      showMessage(
        "Ticket erstellt, aber die Liste konnte nicht aktualisiert werden.",
        true
      );
    }

  } catch (error) {

    // Fehler bei der Kommunikation oder Speicherung anzeigen.
    showMessage(error.message, true);

  } finally {

    // Schaltfläche unabhängig vom Ergebnis wieder freigeben.
    submitButton.disabled = false;
  }
});


/* ==================================================
   8. Initialisierung der Webseite
   ================================================== */

// Beim Öffnen der Webseite automatisch
// die bestehenden Tickets von der API abrufen.
loadTickets().catch(function (error) {
  showMessage(error.message, true);
});
