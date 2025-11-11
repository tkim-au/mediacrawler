# -*- coding: utf-8 -*-
# Disclaimer: This code is for learning and research purposes only. Users must comply with the following principles:
# 1. Not for any commercial use.
# 2. Must comply with the target platform's terms of use and robots.txt rules when using.
# 3. Must not perform large-scale crawling or cause operational disruption to the platform.
# 4. Must reasonably control request frequency to avoid unnecessary burden on the target platform.
# 5. Must not be used for any illegal or improper purposes.
#
# For detailed license terms, please refer to the LICENSE file in the project root directory.
# Using this code indicates that you agree to comply with the above principles and all terms in the LICENSE.
# Bilibili platform configuration

# Control the number of videos/posts to crawl per day
MAX_NOTES_PER_DAY = 1

# Specify Bilibili video URL list (supports full URL or BV number)
# Examples:
# - Full URL: "https://www.bilibili.com/video/BV1dwuKzmE26/?spm_id_from=333.1387.homepage.video_card.click"
# - BV number: "BV1d54y1g7db"
BILI_SPECIFIED_ID_LIST = [
    "https://www.bilibili.com/video/BV1dwuKzmE26/?spm_id_from=333.1387.homepage.video_card.click",
    "BV1Sz4y1U77N",
    "BV14Q4y1n7jz",
    # ........................
]

# Specify Bilibili creator URL list (supports full URL or UID)
# Examples:
# - Full URL: "https://space.bilibili.com/434377496?spm_id_from=333.1007.0.0"
# - UID: "20813884"
BILI_CREATOR_ID_LIST = [
    "https://space.bilibili.com/434377496?spm_id_from=333.1007.0.0",
    "20813884",
    # ........................
]

# Specify time range
START_DAY = "2024-01-01"
END_DAY = "2024-01-01"

# Search mode
BILI_SEARCH_MODE = "normal"

# Video quality (qn) configuration, common values:
# 16=360p, 32=480p, 64=720p, 80=1080p, 112=1080p high bitrate, 116=1080p60, 120=4K
# Note: Higher quality requires account/video support
BILI_QN = 80

# Whether to crawl user information
CREATOR_MODE = True

# Starting page number for crawling user information
START_CONTACTS_PAGE = 1

# Maximum number of comments to crawl per video/post
CRAWLER_MAX_CONTACTS_COUNT_SINGLENOTES = 100

# Maximum number of dynamics to crawl per video/post
CRAWLER_MAX_DYNAMICS_COUNT_SINGLENOTES = 50
