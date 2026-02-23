import numpy as np

# EXACT feature order used during training
FEATURE_ORDER = [
    'profile_pic',
    'external_link',
    'comments_zero_ratio',
    'name_identity_similarity',
    'engagement_rate_likes',
    'engagement_rate_comments',
    'like_time_ratio',
    'hashtag_count',
    'profile_ratio',
    'follow_ratio',
    'comment_similarity',
    'post_interval',

    # add extra ones your model likely expects
    'followers',
    'following',
    'posts',
    'is_private'
]

def prepare_features(scraped):
    features = {}

    # Direct fields
    features['profile_pic'] = scraped.get("has_profile_pic", 0)
    features['external_link'] = scraped.get("external_link", 0)

    followers = scraped.get("followers", 1)
    following = scraped.get("following", 1)
    posts = scraped.get("posts", 1)

    # Ratios
    features['follow_ratio'] = followers / (following + 1)
    features['profile_ratio'] = posts / (followers + 1)

    # Advanced (default until scraped)
    features['comments_zero_ratio'] = 0.5
    features['name_identity_similarity'] = 0.5
    features['engagement_rate_likes'] = 0.01
    features['engagement_rate_comments'] = 0.005
    features['like_time_ratio'] = 1
    features['hashtag_count'] = 0
    features['comment_similarity'] = 0.5
    features['post_interval'] = 10

    # Raw metrics
    features['followers'] = followers
    features['following'] = following
    features['posts'] = posts
    features['is_private'] = scraped.get("is_private", 0)

    # Build array in correct order
    X = np.array([[features[f] for f in FEATURE_ORDER]])

    return X
