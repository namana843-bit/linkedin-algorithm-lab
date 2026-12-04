# LinkedIn Algorithm Lab

Compare post drafts against what LinkedIn says its Feed ranking looks at, log your real posts, and train a tiny neural net on your own results.

Open `index.html` in a browser. No install, no server, nothing leaves your device (data is saved in your browser only). It never posts to LinkedIn.

## What is inside
1. **Draft score (0-100).** A rule-of-thumb checklist from the signals in the public sources below. It is a heuristic, not LinkedIn's real score.
2. **How ranking works.** A short summary of the official or public description.
3. **Editable weights** for the engagement numbers you log.
4. **Post log + tiny neural net.** Log your real posts. After 8 posts, a small 7-input neural network (one hidden layer, trained in your browser) learns which draft traits go with higher weighted engagement per 1k impressions for *your* account and estimates new drafts. With few posts it will be noisy.

## Honest limits
- LinkedIn describes its systems in engineering blogs, not exact weights. The weights below are illustrative and editable.
- No virality guarantee. No live trend data.
- The neural net learns only from your own logged posts, not from LinkedIn data.

## Sources
- [Engineering the next generation of LinkedIn Feed (2026)](https://www.linkedin.com/blog/engineering/feed/engineering-the-next-generation-of-linkedins-feed)
- [Homepage feed multi-task learning (TensorFlow)](https://www.linkedin.com/blog/engineering/feed/homepage-feed-multi-task-learning-using-tensorflow)
- [Profile Relevance: boosting Feed relevance with LLMs](https://www.linkedin.com/blog/engineering/feed/profile-relevance-boosting-feed-relevance-with-llms-at-linkedin)


## Python backend and trained model (added Dec 2026)

The browser app above is the explainer. This folder now also has a real Python backend with a trained model.

```
pip install -r requirements.txt
python -m backend.train          # retrains and writes models/model.json + reports/training_report.json
python -m backend.predict "Your draft here?" --media
python -m backend.server         # local API on 127.0.0.1:8000, POST /predict
python -m pytest -q              # tests
```

- `backend/features.py`: draft text to 11 numeric features (hook length, question, media, link, length fit, hashtags, caps, call to action, line breaks).
- `backend/model.py`: a small neural network (11 inputs, 16 and 8 tanh units, 1 output) written in plain numpy, trained with Adam, plus a linear baseline.
- `backend/simulate.py`: the training data generator.
- `models/model.json`: the trained model that ships with the repo. `reports/training_report.json`: its test scores.

### Where the training data comes from (read this)

**The training data is simulated.** LinkedIn does not publish per-post engagement data or its ranking weights, and this repo does not scrape LinkedIn. `backend/simulate.py` generates 4,000 made-up drafts and gives each an engagement rate using rules set in `backend/platform_config.py`. Those rules are assumptions drawn from the public descriptions listed under Sources.

What that means:
- The model learns those assumptions. A good test score means it learned the simulator, **not** that it predicts real LinkedIn reach.
- Use it to compare drafts against each other, not to forecast real numbers. No virality guarantee.
- To make it reflect your account, log your real posts in a CSV (`text,media,link,rate`) and run `python -m backend.train --log my_posts.csv`. With only a few dozen posts the result will still be noisy.
