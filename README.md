# 🤖 Social Media Fake Account Detector

A machine learning system that detects fake profiles and bot accounts on social media by analyzing profile metadata and behavioral patterns. Given a username or profile URL, it scrapes live account data, extracts behavioral features, and returns a real-time prediction of whether the account is genuine or fake.

## Overview

The exponential rise of social media has brought a parallel rise in fake accounts and automated bots — used to spread misinformation, inflate engagement, run scams, and manipulate public opinion. This project delivers an end-to-end pipeline that:

1. Scrapes a target Instagram profile in real time
2. Extracts behavioral and metadata features (follower ratios, engagement rates, posting patterns, etc.)
3. Feeds those features into a trained ML classifier
4. Returns a prediction — **Real Account** or **Fake Account** — along with a confidence score

## Why This Matters

- **Mitigating misinformation** — curbs the spread of false information amplified by bot networks
- **Enhancing online security** — reduces phishing, impersonation, and identity theft
- **Improving trust & quality** — helps maintain authenticity of online interactions
- **Protecting users** — helps people and platforms tell genuine engagement from manufactured engagement

## Use Cases

- **Social media moderation** — automated flagging of fraudulent accounts for platform admins
- **Marketing analytics** — filtering out fake followers/engagement for accurate campaign metrics
- **Political integrity** — surfacing coordinated bot activity used to influence public opinion
- **Cybercrime prevention** — detecting bots involved in spam and malware distribution

## How It Works

```
Username / Profile URL
        │
        ▼
 scraper.py  (instaloader)
   → followers, following, posts, bio, profile pic,
     external link, verified/private status
   → post-level metrics: likes, comments, hashtags, posting interval
        │
        ▼
 preprocess.py
   → builds the 16-feature vector in the exact order
     the model was trained on (follow ratio, profile ratio,
     engagement rates, name/username similarity, etc.)
        │
        ▼
 model_loader.py  →  final_model.pkl
   → loads the trained classifier
        │
        ▼
 app.py  (Flask API)
   → POST /predict → { prediction, probability, scraped_data }
   → results logged to fake_account.db (SQLite)
        │
        ▼
 index.html  (served at /app)
   → simple web frontend for submitting a profile and viewing the result
```

## Key Features Used by the Model

| Feature | Description |
|---|---|
| `profile_pic` | Whether the account has a profile picture |
| `external_link` | Whether the bio contains an external link |
| `follow_ratio` | Followers ÷ following |
| `profile_ratio` | Posts ÷ followers |
| `engagement_rate_likes` / `engagement_rate_comments` | Average likes/comments per post, normalized by followers |
| `comments_zero_ratio` | Share of recent posts with zero comments |
| `hashtag_count` | Average hashtags used per post |
| `post_interval` | Average days between posts |
| `name_identity_similarity` | Similarity between username and full name |
| `followers`, `following`, `posts`, `is_private` | Raw profile metadata |

Features are extracted from the most recent posts on a profile (sampled live via `instaloader`) and assembled in a fixed order so they match what the model was trained on.

## Project Structure

```
.
├── analysis.ipynb                       # EDA + model training/comparison notebook
├── app.py                               # Flask API (scrape → predict → store → serve)
├── scraper.py                           # Live Instagram scraping (instaloader)
├── preprocess.py                        # Feature engineering / vector assembly
├── model_loader.py                      # Loads the trained model (pickle)
├── final_model.pkl                      # Serialized trained classifier
├── fake_account.db                      # SQLite DB storing prediction requests
├── index.html                           # Frontend template
├── Instagram_fake_profile_dataset.csv   # Training dataset
├── user_fake_authentic_2class.csv       # Training dataset
├── requirement.txt                      # Python dependencies
└── README.md
```

## Tech Stack

- **Language:** Python
- **Backend:** Flask
- **Scraping:** instaloader
- **ML/Data:** pandas, NumPy, scikit-learn, matplotlib, seaborn
- **Storage:** SQLite
- **Frontend:** HTML (served via Flask templates)

## Getting Started

### Prerequisites

```bash
pip install -r requirement.txt
```

### Running the app

```bash
python app.py
```

The API runs on `http://localhost:5001`. The web frontend is available at `http://localhost:5001/app`.

### Using the API directly

```bash
curl -X POST http://localhost:5001/predict \
  -H "Content-Type: application/json" \
  -d '{"username": "some_instagram_username"}'
```

Response:

```json
{
  "username": "some_instagram_username",
  "prediction": "Real Account",
  "probability": 0.87,
  "scraped_data": { "...": "..." }
}
```

> Note: since scraping is done live via `instaloader`, results depend on Instagram's rate limiting and the account being public.

## Model Training

Model experimentation and comparison live in `analysis.ipynb`, which covers exploratory data analysis on the two training datasets and evaluation of classification algorithms before settling on the model serialized in `final_model.pkl`.

## Acknowledgments

Final year project developed at Parvatibai Genba Moze College of Engineering, Pune, under the guidance of **Prof. Indu Jadhav**, in collaboration with Chaudhari Durgesh Rajesh, Gadewar Vedant Prasad, and Kispotta Aman Victor. The underlying research was published in IRJMETS.

## License

This project is for academic and educational purposes.
