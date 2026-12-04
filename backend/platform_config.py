"""Platform settings. Edit here to change what the simulator and features assume.

COEF values are ASSUMPTIONS taken from the public ranking descriptions (see README),
not measured LinkedIn numbers. LinkedIn does not publish its real weights.
"""
NAME = 'LinkedIn'
METRICS = ['reactions', 'comments', 'reposts', 'saves']
UNIT = 'impressions'
HOOK_MAX = 140          # target length of the first line (characters)
WORDS_CENTER, WORDS_WIDTH = (120, 70)   # words count where simulated engagement peaks
HASHTAG_MAX = 3
CTA_PATTERN = '\\b(thoughts|agree|experience|lesson|what would you)\\b'
BASE_RATE = 4.0         # simulated weighted engagement per 1k impressions for a plain post
COEF = {'hook': 0.3, 'question': 0.35, 'media': 0.2, 'link': -0.35, 'words': 0.5, 'hashtags': -0.2, 'caps': -0.3, 'cta': 0.2, 'lines': 0.25, 'media_q': 0.1}
SOURCES = ['https://www.linkedin.com/blog/engineering/feed/engineering-the-next-generation-of-linkedins-feed', 'https://www.linkedin.com/blog/engineering/feed/homepage-feed-multi-task-learning-using-tensorflow']
