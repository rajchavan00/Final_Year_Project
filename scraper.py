import instaloader
import re
from datetime import datetime


def extract_username_from_url(input_value):
    if "instagram.com" in input_value:
        return input_value.rstrip("/").split("/")[-1]
    return input_value


def fetch_social_media_data(input_value):
    username = extract_username_from_url(input_value)

    try:
        L = instaloader.Instaloader(
            download_pictures=False,
            download_videos=False,
            download_video_thumbnails=False,
            download_comments=False,
            save_metadata=False,
        )

        profile = instaloader.Profile.from_username(L.context, username)

        scraped = {
            "username": profile.username,
            "followers": profile.followers,
            "following": profile.followees,
            "posts": profile.mediacount,
            "has_profile_pic": int(profile.profile_pic_url is not None),
            "bio_length": len(profile.biography or ""),
            "external_link": int(bool(profile.external_url)),
            "is_private": int(profile.is_private),
            "is_verified": int(profile.is_verified),
        }

        # -------- Post-level feature extraction --------
        total_likes = 0
        total_comments = 0
        zero_comment_posts = 0
        hashtag_total = 0
        post_dates = []
        count = 0

        for post in profile.get_posts():
            total_likes += post.likes
            total_comments += post.comments

            if post.comments == 0:
                zero_comment_posts += 1

            caption = post.caption or ""
            hashtag_total += len(re.findall(r"#\w+", caption))

            post_dates.append(post.date_utc)

            count += 1
            if count >= 10:
                break

        if count > 0:
            followers = profile.followers + 1

            scraped["engagement_rate_likes"] = total_likes / (count * followers)
            scraped["engagement_rate_comments"] = total_comments / (count * followers)
            scraped["comments_zero_ratio"] = zero_comment_posts / count
            scraped["hashtag_count"] = hashtag_total / count
        else:
            scraped["engagement_rate_likes"] = 0
            scraped["engagement_rate_comments"] = 0
            scraped["comments_zero_ratio"] = 0
            scraped["hashtag_count"] = 0

        # -------- Post interval calculation --------
        if len(post_dates) > 1:
            post_dates.sort(reverse=True)
            intervals = [
                (post_dates[i] - post_dates[i+1]).days
                for i in range(len(post_dates)-1)
            ]
            scraped["post_interval"] = sum(intervals) / len(intervals)
        else:
            scraped["post_interval"] = 0

        # -------- Username similarity (simple heuristic) --------
        name = profile.full_name or ""
        username_clean = username.lower()
        name_clean = name.lower()

        scraped["name_identity_similarity"] = int(username_clean in name_clean or name_clean in username_clean)

        return scraped

    except instaloader.exceptions.ProfileNotExistsException:
        return {"error": "Profile not found"}

    except Exception as e:
        return {"error": str(e)}