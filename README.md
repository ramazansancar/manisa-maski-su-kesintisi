# Manisa MASKI Water Outage Scraper

Automated scraper for water outage information from Manisa Water and Sewerage Administration (MASKI).

## Data Source

**Official Website:** [https://www.manisasu.gov.tr/su-kesintileri](https://www.manisasu.gov.tr/su-kesintileri)

**API Endpoint:** `https://service.manisasu.gov.tr/api/web/water-interruptions`

Data is fetched directly from the official MASKI JSON API and stored in a structured format.

## Data File

The fetched data is stored in **`data.json`** file with the following structure:

```json
{
  "count": 2,
  "data": [
    {
      "city": "Manisa",
      "district": "TURGUTLU",
      "neighborhoods": ["ATATÜRK", "CUMHURİYET"],
      "description": "Arıza Giderme Çalışması",
      "start": "10.01.2026 10:10",
      "end": "10.01.2026 12:34",
      "indefinite": false
    },
    {
      "city": "Manisa",
      "district": "AKHİSAR",
      "neighborhoods": ["EFENDİ"],
      "description": "ANA ŞEBEKE ARIZASI",
      "start": "28.07.2026 15:31",
      "end": null,
      "indefinite": true
    }
  ]
}
```

### Data Fields

- **city**: City name (always "Manisa")
- **district**: District name
- **neighborhoods**: Array of affected neighborhood names
- **description**: Reason for the outage
- **start**: Start date and time (DD.MM.YYYY HH:MM format)
- **end**: End date and time (DD.MM.YYYY HH:MM format), `null` if indefinite
- **indefinite**: `true` if no end time is scheduled

## Update Frequency

The scraper runs automatically **every hour** via GitHub Actions workflow.

- **Schedule**: Every hour at minute 0 (cron: `0 * * * *`)
- **Method**: GitHub Actions automated workflow
- **Manual Trigger**: Can also be triggered manually via workflow_dispatch

## Installation

### Requirements

- Python 3.10+

### Setup

1. Clone the repository:

```bash
git clone https://github.com/ramazansancar/manisa-maski-su-kesintisi.git
cd manisa-maski-su-kesintisi
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

### Dependencies

- `requests==2.32.3` - HTTP client for API calls

## Usage

### Run Manually

```bash
python scraper.py
```

This will:

1. Scrape the MASKI website
2. Parse the water outage information
3. Save the data to `data.json`
4. Display the number of records parsed

### Automated Updates

The repository is configured with GitHub Actions to automatically:

- Run the scraper every hour
- Update `data.json` if changes are detected
- Commit and push the changes

## Technical Details

### How It Works

The scraper calls the official MASKI REST API directly and maps the response fields to the output schema:

| API Field | Output Field | Notes |
|---|---|---|
| `ILCE` | `district` | District name |
| `MAHALLE_ADI` | `neighborhoods` | Split by comma into array |
| `MESAJ` | `description` | Reason for outage |
| `BASLANGIC` | `start` | Start datetime |
| `BITIS` | `end` | End datetime, `null` if "BELİRSİZ" |
| `SURESIZ` | `indefinite` | `true` when value is `"1"` |

### Functions

- **`get_outages()`**: Fetches the API and returns parsed outage list

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Disclaimer

This is an unofficial scraper. All data belongs to Manisa Water and Sewerage Administration (MASKI). This tool is provided for informational purposes only.
