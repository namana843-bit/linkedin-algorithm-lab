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
