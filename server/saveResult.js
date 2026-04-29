const express = require('express');
const fs = require('fs');
const path = require('path');
const cors = require('cors');

const app = express();
app.use(cors());
app.use(express.json());

const DATA_DIR = path.join(__dirname, '..', 'data');
const RESULTS_FILE = path.join(DATA_DIR, 'results.json');

if (!fs.existsSync(DATA_DIR)) fs.mkdirSync(DATA_DIR, { recursive: true });
if (!fs.existsSync(RESULTS_FILE)) fs.writeFileSync(RESULTS_FILE, '[]');

app.post('/save-result', (req, res) => {
  try {
    const payload = req.body;
    const raw = fs.readFileSync(RESULTS_FILE, 'utf8');
    const arr = JSON.parse(raw || '[]');
    arr.push(payload);
    fs.writeFileSync(RESULTS_FILE, JSON.stringify(arr, null, 2));
    res.json({ ok: true });
  } catch (err) {
    console.error('save-result error', err);
    res.status(500).json({ ok: false, error: err.message });
  }
});

const port = process.env.PORT || 4000;
app.listen(port, () => console.log(`Save-result API listening on http://localhost:${port}`));
