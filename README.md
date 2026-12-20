# Campus Lost & Found Portal - AI-Based Item Matching System

A university semester project. Students report lost and found items; the portal uses Machine Learning
to suggest which reports may describe the same item.

| Part | What it does | Technology |
|---|---|---|
| Web application | Accounts, reports, search, claims, notifications, admin dashboard | Flask, SQLAlchemy, SQLite, Bootstrap 5, Chart.js |
| **ML model 1 - text matching** (main) | Compares a lost and a found description | TF-IDF + cosine similarity (scikit-learn) |
| **ML model 2 - category classifier** | Suggests a category from the text | TF-IDF + Logistic Regression (scikit-learn) |
| Matching engine | Combines text 50%, category 20%, location 15%, date 15% | Python, Pandas, NumPy |
| Image similarity (optional) | "Looks similar" suggestions for pictures | MobileNetV2 (TensorFlow), or colour-histogram fallback (OpenCV) |

> Match scores are **heuristic ranking scores, not probabilities**. An admin reviews every ownership claim.

---

## 1. Install, train, run and test (Windows)

Open **Command Prompt** in the folder that contains `Campus-Lost-Found` (Python 3.10 - 3.12 recommended).

```bat
cd Campus-Lost-Found

:: 1. Create and activate a virtual environment
py -3 -m venv venv
venv\Scripts\activate

:: 2. Install the packages
python -m pip install --upgrade pip
pip install -r requirements.txt

:: 3. Create your settings file, then open .env and change SECRET_KEY and ADMIN_PASSWORD
copy .env.example .env

:: 4. Train the category model (the dataset is already included)
python scripts\preprocess_data.py
python scripts\train_model.py
python scripts\evaluate_model.py

:: 5. (Optional) add sample students and reports for a demo
python scripts\seed_demo_data.py

:: 6. Run the website, then open http://127.0.0.1:5000
python run.py

:: 7. Run the automated tests (open a second Command Prompt, activate venv again)
pytest
```

*PowerShell users:* activate with `venv\Scripts\Activate.ps1`. If Windows blocks it, run
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once.

**Always run step 4 on your own computer.** The saved `trained_models/category_model.joblib` was created with a
different scikit-learn version and may not load on yours; training takes a few seconds.
The website still works without the model (you just pick the category by hand).

### Log in
* **Admin:** the `ADMIN_EMAIL` / `ADMIN_PASSWORD` you wrote in `.env` (created automatically on first start).
  You can also run: `flask --app run.py create-admin you@example.com YourPassword1`
* **Students:** register on the website, or use the demo accounts from step 5
  (`ayesha@demo.local`, `bilal@demo.local`, `hina@demo.local` - password `Demo12345`).

### Optional: image similarity
```bat
pip install -r requirements-optional.txt
```
then set `ENABLE_IMAGE_MATCHING=true` in `.env`. The first run downloads MobileNetV2 weights (needs internet).
Without TensorFlow, a weaker colour-only fallback is used. With the setting off, the feature is simply hidden.

---

## 2. Project structure
```
Campus-Lost-Found/
  app/
    models/      database tables (User, Item, Match, Claim, Notification, Category, ActivityLog)
    routes/      pages: auth, items, matches, claims, notifications, dashboard, admin
    services/    text_preprocessing, text_matcher (TF-IDF), matching_engine, category_service,
                 image_service (optional), notification_service
    templates/   HTML pages (Bootstrap 5)     static/  css, js (Chart.js charts)
  dataset/       items_dataset.csv, holdout_handwritten.csv, stress_unseen_words.csv
  scripts/       generate_dataset, preprocess_data, train_model, evaluate_model, predict_category, seed_demo_data
  trained_models/ saved model, evaluation_report.json, confusion matrices
  tests/         129 automated tests        docs/   report and guides
  config.py  run.py  requirements.txt  .env.example
```

## 3. Settings you can change (`.env`)
| Setting | Default | Meaning |
|---|---|---|
| `MATCH_THRESHOLD` | 0.40 | Minimum combined score for a suggestion |
| `MATCH_MIN_TEXT_SIMILARITY` | 0.10 | Descriptions must share at least some words |
| `MATCH_WEIGHT_TEXT / CATEGORY / LOCATION / DATE` | 0.50 / 0.20 / 0.15 / 0.15 | Signal weights (re-scaled to add up to 1) |
| `MATCH_DATE_WINDOW_DAYS` | 14 | Date score falls to 0 after this many days |
| `CATEGORY_MIN_CONFIDENCE` | 0.50 | Below this, an automatic category becomes "Other" |
| `ALLOWED_EMAIL_DOMAIN` | empty | Restrict registration to one email domain |

## 4. Honest limitations (read before your viva)
* The category model is trained on a **synthetic, template-generated dataset**. It scores 100% on test data that looks
  like its training data, but only **19% (4 of 21)** on a small test with item words it never saw. It is a helper, not an oracle.
* Text matching is word-based. It handles synonyms/plurals from a small hand-made list and spelling slips, but it does
  not truly understand meaning.
* Image similarity compares how pictures look; it cannot prove two photos show the same object. The MobileNetV2 path
  could **not be run** in the environment where this project was built (no TensorFlow/weights access), so only the
  colour fallback was tested.
* Pages were tested through Flask's test client and real HTTP requests; the visual layout was not checked in a browser here
  *(later checked in a real browser: layout is fine)*. Bootstrap, icons, fonts and Chart.js are bundled locally under
  `app/static/vendor/`, so the pages work without internet.
* Built for a university demo: it uses Flask's development server and has no login rate-limiting or email verification.

More detail: see `docs/`.
